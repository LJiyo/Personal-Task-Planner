# This setup will allow for the database to be on one file saved locally.

import sqlite3
from planner.inbox import clean_text

def connect(path):
    conn = sqlite3.connect(path)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, notes_item TEXT NOT NULL, date TEXT NOT NULL)"
    ) # Crate the "notes" table which will have the number of notes and notes itself.
    return conn

def add_item(conn, text, date):
    cleaned_text = clean_text(text)
    cursor = conn.execute("INSERT INTO notes (notes_item, date) VALUES (?, ?)", (text, date,))
    conn.commit() # Save this change so it doesn't disappear upon reopening.
    
    return cursor.lastrowid

def list_items(conn): # Fetch list of notes stored
    return conn.execute("SELECT id, notes_item, date FROM notes ORDER BY id").fetchall()

