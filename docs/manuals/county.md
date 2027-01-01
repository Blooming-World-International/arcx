# County dashboard setup and testing

Use the full repository checkout with Python 3.12 and [uv](../SETUP.md). The receiver loads both exchange schemas from the sibling `specs/class-summary/` directory at startup. The county service can run without the tutor, a frontend build or Ollama.

## Run the fictional demo

From the repository root in Bash or Zsh, paste the block below. It uses the project's test fixtures, creates a temporary database and keys, and prints a random browser password. It leaves the configured county database untouched. The first run may download dependencies.

```bash
cd county
uv run --locked --group dev python - <<'PY'
import os
import secrets
import tempfile
from pathlib import Path
import uvicorn

with tempfile.TemporaryDirectory(prefix="arcx-preview-") as folder:
    password = secrets.token_hex(12)
    key = Path(folder) / "demo.key"
    os.environ.update(
        COUNTY_DATABASE=str(Path(folder) / "demo.db"),
        COUNTY_KEY_FILE=str(key),
        COUNTY_DASHBOARD_PASSWORD=password,
        COUNTY_LOW_USE_SHARE="0.5",
    )
    from county.app import store, app
    from county.imports import import_export
    from tests.test_dashboard import week
    from tests.test_imports import HUB_KEY, COUNTY_KEY, export

    key.write_text(COUNTY_KEY)
    db = store()
    db.add_hub(HUB_KEY, "Demo Primary")
    rows = [
        week(1, "2026-12-21", 30, 24, minutes=410, sessions=52,
             pre_average=41, post_average=63),
        week(2, "2026-12-21", 28, None),
        week(3, "2026-12-21", 5, None),
    ]
    data = export([r | {"revision": 1} for r in rows],
                  "2026-12-28T08:00:00Z", version=2)
    import_export(db, data, COUNTY_KEY)
    print("Username demo, password", password, flush=True)
    uvicorn.run(app, host="127.0.0.1", port=8010)
PY
```

1. Open <http://127.0.0.1:8010/>. Enter `demo` and the password printed in your terminal.
2. Under **Low use**, expect only class 2. Under **Schools**, select **Demo Primary** to open [the demo school](http://127.0.0.1:8010/schools/1).
3. Check the three rows below. Select **All schools** to return.
4. Press Ctrl+C in the terminal to stop the preview and discard the temporary files. A new run creates a different password. If port 8010 is occupied, stop the previous preview or change the port in the final line and browser address.

| Class | What appears | Why |
| --- | --- | --- |
| 1 | 24 of 30 practised, no alert | 80% exceeds the 50% threshold. |
| 2 | Under 5 of 28, highlighted | Even four participants would be below 50%. |
| 3 | Under 5 of 5, insufficient information | Zero through four could fall on either side of the threshold. |

## Run a persistent county service

Start in a new terminal at the repository root. Create `county/.env` privately with the settings below. Choose a unique password. Never reuse demo credentials. Restart the service after changes.

| Variable | Default | Purpose |
| --- | --- | --- |
| `COUNTY_DASHBOARD_PASSWORD` | Empty | Required for browser access. Choose at least 16 characters. A shorter nonempty password prevents startup. |
| `COUNTY_DATABASE` | `county/data/county.db` | SQLite storage for registrations, imports and summaries. Use an absolute path for a custom location. |
| `COUNTY_KEY_FILE` | `county/data/county.key` | Private key required to decrypt imports. An empty dashboard can start without it. |
| `COUNTY_LOW_USE_SHARE` | `0.5` | Use a fraction from 0 to 1. For example, `0.6` flags confirmed participation below 60%. Equality does not trigger an alert. |

```bash
cd county
uv run --locked uvicorn county.app:app --host 127.0.0.1 --port 8010
```

Open <http://127.0.0.1:8010/> and use the configured password. The first run has no schools. <http://127.0.0.1:8010/health> should return `{"status":"ok","app":"arcx-county"}`. This checks the process only. Test a signed import separately.

For remote staff, place the loopback service behind an HTTPS reverse proxy with restricted access. Give staff the HTTPS home address. HTTP Basic uses a shared password and provides no per-user audit trail. Use an identity-aware gateway if individual access and revocation are needed. The upload endpoint uses signed files independently of the dashboard password.

## Connect a school

Complete the [pilot privacy review](../PILOT_PRIVACY.md) before enabling live school transfers. Upgrade the county receiver first. It accepts version 1 and [version 2](../specs/class-summary/v2.md) files. New hubs write version 2.

1. **County administrator.** For a new installation only, create the private key on the county computer. From the repository root run the following. If you already have a key, preserve it. Set the output location to match `COUNTY_KEY_FILE` if customised.

    ```bash
    mkdir -p county/data
    (cd backend && uv run python -m tools.export keygen --out ../county/data/county.key)
    ```

2. **School administrator.** Receive only the printed public key. For a source deployment put that line in `backend/exports/county_key.txt` on the hub. Set `ARCX_EXPORT=1` in `backend/.env`. For USB only, leave `COUNTY_URL` unset. For upload, set it to the full endpoint, for example `https://county.example.org/api/imports`. Restart the hub. Open **For teachers and parents → School usage → Send to the county** with the hub PIN. Give the displayed hub public key to the county administrator.
3. **County administrator.** Verify the school and public key. In a separate terminal from the repository root, register the hub. Replace the quoted example key with the real hub public key.

    ```bash
    cd county
    uv run python -m county add-hub 'PASTE_HUB_PUBLIC_KEY_HERE' --school 'Example Primary'
    uv run python -m county hubs
    ```

4. **School administrator.** Choose **Upload now** or **Save on a USB stick**. USB delivery still requires a county import. From `county/` on the receiving computer run `uv run python -m county import /media/usb/arcx-*.arcxexport` with the actual USB path.
5. **County staff.** Refresh **Schools**, check **Last import**, then open the school and verify the reported week. Only completed weeks and eligible classes appear. A withdrawal removes the week from reports. A delayed older file cannot bring it back after a version 2 withdrawal.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| Browser cannot connect | Confirm the terminal is running and the port matches. The school app and county service use different ports. |
| Login prompt repeats or HTTP 401 | Check the county password. Try a fresh private window to clear cached credentials. School PINs do not work here. |
| HTTP 503 after entering credentials | Set `COUNTY_DASHBOARD_PASSWORD` in the county process and restart it. |
| School missing or HTTP 404 | Run `uv run python -m county hubs` from `county/` with the same database settings. Follow the school link from the current overview. |
| Export panel off or upload unavailable | Check the approval status, export flag, public key and full upload endpoint. A USB-only setup has no upload URL. |
| HTTP 413 or 422 on import | The receiver limits uploads to 20 MiB. For 422 check the registration, keys, schema, dates and revision conflicts. An invalid batch is rolled back. |
| School registered but no figures | Check that a file was imported, the class has at least five learners and a week has ended. A USB save alone does not update the dashboard. |
