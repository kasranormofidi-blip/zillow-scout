"""SQLite database for tracking seen listings."""
import sqlite3
import os

DB_PATH = "zillow_scout.db"


def get_db():
    db = sqlite3.connect(DB_PATH)
    db.execute("""
        CREATE TABLE IF NOT EXISTS seen_listings (
            url TEXT PRIMARY KEY,
            first_seen TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    db.commit()
    return db


def filter_new(listings):
    """Return only listings we haven't seen before."""
    db = get_db()
    new = []
    for l in listings:
        url = l.get("url", "")
        row = db.execute("SELECT 1 FROM seen_listings WHERE url=?", (url,)).fetchone()
        if not row:
            db.execute("INSERT INTO seen_listings (url) VALUES (?)", (url,))
            new.append(l)
    db.commit()
    db.close()
    return new
