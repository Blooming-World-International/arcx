# ARCx county service

A small, separate service the county runs: it receives class summaries exported by
school hubs and shows them on dashboards. Storage is one SQLite file.
It holds no names, nicknames or learner ids: hubs never export them (see
[CHILD_SAFETY.md](../docs/CHILD_SAFETY.md#data-and-privacy)).

## Start here

- [Try the fictional three-class preview](../docs/manuals/county.md#run-the-fictional-demo) with an isolated database and a fresh password.
- [Configure the persistent service](../docs/manuals/county.md#run-a-persistent-county-service) and [register a school](../docs/manuals/county.md#connect-a-school).
- [Read the dashboard](../docs/guides/county.md) and [check the service routes](../docs/API.md#county-reporting-service).

From the repository root, after setting a private dashboard password in `county/.env`, run the service locally.

```bash
cd county
uv run --locked uvicorn county.app:app --host 127.0.0.1 --port 8010
```

Open <http://127.0.0.1:8010/>. Any username works with the configured password. Use HTTPS for remote staff. Keep the private key on the county computer and back it up securely offline.

Upgrade this receiver before sending [version 2 files](../specs/class-summary/v2.md). Keep the sibling `specs/` directory in the deployment. A hidden count is flagged only when even four participants would be below the threshold. Otherwise the dashboard shows insufficient information.

## Settings

| Variable | Default | |
| --- | --- | --- |
| `COUNTY_DATABASE` | `county/data/county.db` | The SQLite file |
| `COUNTY_KEY_FILE` | `county/data/county.key` | The county's private key |
| `COUNTY_DASHBOARD_PASSWORD` | empty (dashboards closed) | The dashboards' password, at least 16 characters (the service won't start with a shorter one): it is on the internet |
| `COUNTY_LOW_USE_SHARE` | `0.5` | Below this share of learners practising, a week is low use |
