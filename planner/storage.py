# This setup will allow for the database to be on one file saved locally.

import sqlite3
from planner.inbox import clean_text

def connect(path):
    conn = sqlite3.connect(path)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS inbox (id INTEGER PRIMARY KEY, text TEXT NOT NULL, saved_on TEXT NOT NULL)"
    ) # Crate the "inbox" table which will have the number of notes and text itself.
    return conn

def add_item(conn, text, date):
    cleaned_text = clean_text(text)
    cursor = conn.execute("INSERT INTO inbox (text, saved_on) VALUES (?, ?)", (cleaned_text, date,))
    conn.commit() # Save this change so it doesn't disappear upon reopening.
    
    return cursor.lastrowid

def list_items(conn): # Fetch list of items stored in inbox
    return conn.execute("SELECT id, text, saved_on FROM inbox ORDER BY id").fetchall()

