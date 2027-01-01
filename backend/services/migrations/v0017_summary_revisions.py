"""Version every class-week independently, including withdrawn weeks."""

import sqlite3


def migrate(conn: sqlite3.Connection) -> None:
    conn.execute("ALTER TABLE outbox ADD COLUMN revision INTEGER NOT NULL DEFAULT 1")
    conn.execute("ALTER TABLE outbox ADD COLUMN archived INTEGER NOT NULL DEFAULT 0")
