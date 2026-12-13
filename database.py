import sqlite3
from pathlib import Path 

DB = Path(__file__).with_name("items.db")


# Create database table
def create_table():
    with sqlite3.connect(DB) as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                location TEXT NOT NULL,
                photo BLOB,
                pickup TEXT
            )
        """)


# Insert lost item
def add_item(name, location, photo):
    with sqlite3.connect(DB) as con:
        con.execute(
            "INSERT INTO items (name, location, photo) VALUES (?, ?, ?)",
            (name, location, photo)
        )


# Display all items
def get_items():
    with sqlite3.connect(DB) as con:
        return con.execute(
            "SELECT * FROM items ORDER BY id DESC"
        ).fetchall()


# Update item as found
def mark_found(item_id, pickup):
    with sqlite3.connect(DB) as con:
        con.execute(
            "UPDATE items SET pickup = ? WHERE id = ? AND pickup IS NULL",
            (pickup, item_id)
        )