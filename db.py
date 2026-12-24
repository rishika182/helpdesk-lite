"""HelpDesk Lite - step 1: the database."""
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS rules (          -- configurable business rules
    priority  TEXT PRIMARY KEY,
    sla_hours INTEGER NOT NULL CHECK (sla_hours > 0)
);
CREATE TABLE IF NOT EXISTS tickets (
    id          INTEGER PRIMARY KEY,
    title       TEXT NOT NULL CHECK (length(trim(title)) > 0),
    priority    TEXT NOT NULL REFERENCES rules(priority),
    status      TEXT NOT NULL DEFAULT 'Open'
                CHECK (status IN ('Open', 'In Progress', 'Resolved')),
    created_at  TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    resolved_at TEXT
);
INSERT OR IGNORE INTO rules VALUES ('High', 4), ('Medium', 24), ('Low', 72);
"""

def connect(path="helpdesk.db"):
    con = sqlite3.connect(path)
    con.execute("PRAGMA foreign_keys = ON")
    con.executescript(SCHEMA)
    return con

if __name__ == "__main__":
    con = connect()
    with con:
        con.execute("INSERT INTO tickets (title, priority) VALUES (?, ?)",
                    ("Cannot log in", "High"))
    query = """SELECT t.id, t.title, t.priority, t.status, r.sla_hours
               FROM tickets t JOIN rules r ON r.priority = t.priority"""
    for row in con.execute(query):
        print(row)
