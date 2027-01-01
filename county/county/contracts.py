"""Validate both generations of county messages against the published offline schemas."""

import json
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parents[2] / "specs/class-summary"
SCHEMAS = {v: json.loads((ROOT / f"v{v}.schema.json").read_text()) for v in (1, 2)}
REGISTRY = Registry().with_resources(
    (s["$id"], Resource.from_contents(s)) for s in SCHEMAS.values()
)


class BadExport(Exception):
    """Safe for display without exposing a rejected payload."""


def validate(data, version, part):
    if type(version) is not int or version not in SCHEMAS:
        raise BadExport("Unsupported export format.")
    schema = {"$ref": SCHEMAS[version]["$id"] + "#/$defs/" + part}
    error = next(Draft202012Validator(schema, registry=REGISTRY).iter_errors(data), None)
    if error:
        index = error.path[1] if len(error.path) > 1 and error.path[0] == "items" else None
        path = f"items[{index}]" if index is not None else part
        raise BadExport(f"Invalid export schema at {path}.")


def check_body(body, version):
    validate(body, version, "body")
    seen = set()
    try:
        created = datetime.fromisoformat(body["created_at"])
        # v1 carries no time zone. Even in UTC+14 the week must have ended.
        latest = created.astimezone(timezone(timedelta(hours=14))).date()
        for idx, item in enumerate(body["items"]):
            ref = item["ref"]
            cid, day = ref.split("/")
            week = date.fromisoformat(day)
            if (
                ref in seen
                or week.weekday()
                or (latest - week).days < 7
                or not cid.isascii()
                or cid.startswith("0")
                or type(item.get("revision", 1)) is not int
            ):
                raise BadExport(f"Invalid reference or revision at items[{idx}].")
            seen.add(ref)
            p = item["payload"]
            if p is None:
                continue
            active = p["active_learners"]
            if (
                ref != f"{p['class_id']}/{p['week']}"
                or any(n > p["learners"] for n in p["mastered"].values())
                or (
                    active is None
                    and (p["minutes"] is not None or p["sessions"] is not None or p["top_mistakes"])
                )
                or (
                    active is not None
                    and (active > p["learners"] or p["minutes"] is None or p["sessions"] is None)
                )
            ):
                raise BadExport(f"Inconsistent counts or reference at items[{idx}].")
    except (ValueError, OverflowError):
        raise BadExport("Invalid export date.") from None
