import sqlite3
from contextlib import closing
from pathlib import Path

DB = Path(__file__).parent.parent / "data" / "agrisense.db"


def run(query, params=()):
    DB.parent.mkdir(exist_ok=True)
    with closing(sqlite3.connect(DB)) as con, con:
        con.execute(
            "CREATE TABLE IF NOT EXISTS reminders "
            "(id INTEGER PRIMARY KEY, task TEXT, crop TEXT, due TEXT, done INTEGER DEFAULT 0)"
        )
        con.execute(
            "CREATE TABLE IF NOT EXISTS history "
            "(id INTEGER PRIMARY KEY, seen TEXT, crop TEXT, note TEXT)"
        )
        return con.execute(query, params).fetchall()