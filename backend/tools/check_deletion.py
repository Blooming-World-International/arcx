"""Check one former public learner UUID in the live database and migration backups.

Prompt privately so learner identifiers don't enter shell history or process lists.
No database is modified. A match or an unreadable/legacy backup requires review.
"""

import sqlite3
from contextlib import closing
from getpass import getpass
from pathlib import Path
from uuid import UUID

from config import settings


def check(path: Path, learner: UUID) -> dict[str, str]:
    files = [path, *(p for p in path.parent.glob(f"{path.name}.bak-*") if p.suffix[5:].isdigit())]
    results = {}
    for file in files:
        try:
            with closing(sqlite3.connect(file.resolve().as_uri() + "?mode=ro", uri=True)) as conn:
                found = conn.execute(
                    "SELECT 1 FROM learners WHERE public_id = ?", (str(learner),)
                ).fetchone()
                results[file.name] = "present" if found else "absent"
        except sqlite3.Error:
            results[file.name] = "manual review"
    return results


def main() -> int:
    try:
        learner = UUID(getpass("Former public learner UUID: "))
    except ValueError:
        print("Expected a UUID.")
        return 2
    results = check(settings.DATABASE_PATH, learner)
    for file, result in results.items():
        print(file, result)
    return int(any(r != "absent" for r in results.values()))


if __name__ == "__main__":
    raise SystemExit(main())
