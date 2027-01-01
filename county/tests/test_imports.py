"""Importing hub exports: only registered hubs, only this county's files, and the same
file (or an older one) never changes what is stored."""

import base64
import json

import pytest
from fastapi.testclient import TestClient
from nacl.public import PrivateKey, SealedBox
from nacl.signing import SigningKey
from pydantic import ValidationError

from county import app as web
from county.__main__ import main
from county.config import Settings
from county.imports import BadExport, import_export

COUNTY = PrivateKey.generate()
COUNTY_KEY = base64.b64encode(bytes(COUNTY)).decode()
HUB = SigningKey.generate()
HUB_KEY = base64.b64encode(bytes(HUB.verify_key)).decode()


def summary(week, minutes):
    return {
        "kind": "class-week",
        "ref": f"3/{week}",
        "payload": dict(
            class_id=3,
            grade=1,
            week=week,
            learners=10,
            active_learners=5,
            minutes=minutes,
            sessions=5,
            mastered={},
            top_mistakes=[],
            pre_average=None,
            post_average=None,
        ),
    }


def export(items, created_at, hub=HUB, county=COUNTY, version=1):
    """A file as the hub makes it (backend/services/exports.py)."""
    key = base64.b64encode(bytes(hub.verify_key)).decode()
    body = {"hub": key, "created_at": created_at, "items": items}
    if version == 2:
        body["format"] = 2
    sealed = SealedBox(county.public_key).encrypt(json.dumps(body).encode())
    return json.dumps(
        {
            "format": version,
            "hub": key,
            "signature": base64.b64encode(hub.sign(sealed).signature).decode(),
            "data": base64.b64encode(sealed).decode(),
        }
    ).encode()


def stored(store):
    with store.connect() as conn:
        rows = conn.execute("SELECT ref, payload FROM summaries ORDER BY ref")
        return {r["ref"]: json.loads(r["payload"]) for r in rows}


def test_the_same_file_twice_stores_once(store):
    data = export(
        [summary("2027-01-11", 40), summary("2027-01-18", 55)], "2027-01-25T08:00:00+00:00"
    )
    first = import_export(store, data, COUNTY_KEY)
    assert (first.school, first.summaries, first.new) == ("Kilimani Primary", 2, True)
    assert import_export(store, data, COUNTY_KEY).new is False
    assert stored(store) == {
        "3/2027-01-11": summary("2027-01-11", 40)["payload"],
        "3/2027-01-18": summary("2027-01-18", 55)["payload"],
    }
    with store.connect() as conn:
        assert conn.execute("SELECT COUNT(*) FROM imports").fetchone()[0] == 1


def test_a_newer_file_replaces_a_summary_and_an_older_one_does_not(store):
    import_export(
        store, export([summary("2027-01-11", 40)], "2027-01-18T08:00:00+00:00"), COUNTY_KEY
    )
    import_export(
        store, export([summary("2027-01-11", 35)], "2027-01-25T08:00:00+00:00"), COUNTY_KEY
    )
    assert stored(store)["3/2027-01-11"]["minutes"] == 35
    # a stick found in a drawer, made before the last one
    import_export(
        store, export([summary("2027-01-11", 99)], "2027-01-20T08:00:00+00:00"), COUNTY_KEY
    )
    assert stored(store)["3/2027-01-11"]["minutes"] == 35


@pytest.mark.parametrize(
    "make, reason",
    [
        (
            lambda: export([], "2027-01-25T08:00:00+00:00", hub=SigningKey.generate()),
            "isn't registered",
        ),
        (
            lambda: export([], "2027-01-25T08:00:00+00:00", county=PrivateKey.generate()),
            "wasn't made for this county",
        ),
        (lambda: b"not json", "Not an ARCx export"),
    ],
)
def test_files_that_are_not_imported(store, make, reason):
    with pytest.raises(BadExport, match=reason):
        import_export(store, make(), COUNTY_KEY)
    assert stored(store) == {}


def test_a_changed_file_is_refused(store):
    file = json.loads(export([summary("2027-01-11", 40)], "2027-01-25T08:00:00+00:00"))
    sealed = bytearray(base64.b64decode(file["data"]))
    sealed[-1] ^= 1
    file["data"] = base64.b64encode(bytes(sealed)).decode()
    with pytest.raises(BadExport, match="changed"):
        import_export(store, json.dumps(file).encode(), COUNTY_KEY)


def test_hubs_upload_to_the_service(store):
    client = TestClient(web.app)
    data = export([summary("2027-01-11", 40)], "2027-01-18T08:00:00+00:00")
    assert client.post("/api/imports", content=data).json() == {"summaries": 1, "new": True}
    assert client.post("/api/imports", content=data).json()["new"] is False
    res = client.post(
        "/api/imports", content=export([], "2027-01-25T08:00:00+00:00", hub=SigningKey.generate())
    )
    assert res.status_code == 422 and "isn't registered" in res.json()["detail"]


def test_the_command_line_registers_hubs_and_imports_files(store, tmp_path, capsys):
    other = SigningKey.generate()
    other_key = base64.b64encode(bytes(other.verify_key)).decode()
    assert main(["add-hub", other_key, "--school", "Mathare North"]) == 0
    good = tmp_path / "a.arcxexport"
    good.write_bytes(export([summary("2027-01-11", 40)], "2027-01-25T08:00:00+00:00", hub=other))
    bad = tmp_path / "b.arcxexport"
    bad.write_bytes(b"junk")
    assert main(["import", str(good), str(bad)]) == 1  # one failed: the exit says so
    out = capsys.readouterr()
    assert "a.arcxexport: Mathare North, 1 summaries" in out.out
    assert "b.arcxexport: not imported" in out.err
    assert main(["import", str(good)]) == 0
    assert "already imported" in capsys.readouterr().out


def test_a_file_too_big_is_refused_without_reading_it_all(monkeypatch):
    monkeypatch.setattr(web, "MAX_FILE", 100)
    client = TestClient(web.app)
    assert client.post("/api/imports", content=b"x" * 101).status_code == 413

    def chunks():  # no Content-Length: the size is only known while reading
        for _ in range(5):
            yield b"x" * 40

    assert client.post("/api/imports", content=chunks()).status_code == 413


def test_a_short_dashboard_password_is_refused():
    with pytest.raises(ValidationError, match="16 characters"):
        Settings(DASHBOARD_PASSWORD="county-staff")
    assert Settings(DASHBOARD_PASSWORD="").DASHBOARD_PASSWORD == ""


@pytest.mark.parametrize(
    "change",
    [
        {"nickname": "private"},
        {"active_learners": 4},
        {"active_learners": 11},
        {"active_learners": None},
        {"class_id": 4},
        {"mastered": {"count": 11}},
        {"week": "2027-01-12"},
    ],
)
def test_invalid_batch_is_atomic(store, change):
    bad = summary("2027-01-11", 40)
    bad["payload"].update(change)
    with pytest.raises(BadExport, match="items"):
        import_export(
            store, export([summary("2027-01-18", 12), bad], "2027-01-25T08:00:00Z"), COUNTY_KEY
        )
    assert stored(store) == {}
    with store.connect() as conn:
        assert conn.execute("SELECT COUNT(*) FROM imports").fetchone()[0] == 0


def test_revision_beats_clock_and_withdrawal_blocks_old_files(store):
    from county.dashboard import schools

    row = summary("2027-01-11", 40)

    def send(item, day):
        import_export(store, export([item], f"2027-01-{day}T08:00:00Z", version=2), COUNTY_KEY)

    send(row | {"revision": 1}, 29)
    send(row | {"revision": 2, "payload": None}, 24)
    send(row | {"revision": 1}, 30)
    import_export(store, export([row], "2027-01-31T08:00:00Z"), COUNTY_KEY)
    assert not schools(store)[0].classes
    with pytest.raises(BadExport, match="Conflicting"):
        send(row | {"revision": 2}, 25)
    send(row | {"revision": 3}, 23)
    assert schools(store)[0].classes[3] == [row["payload"]]
