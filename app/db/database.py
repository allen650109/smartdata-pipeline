import sqlite3
from pathlib import Path

DB_PATH = Path('smartdata.db')

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute('CREATE TABLE IF NOT EXISTS processed_tickets (id INTEGER PRIMARY KEY AUTOINCREMENT, masked_name TEXT, masked_note TEXT, category TEXT, urgency TEXT, sentiment TEXT, summary TEXT, engine_mode TEXT, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)')

def save_ticket(record: dict):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute('INSERT INTO processed_tickets (masked_name, masked_note, category, urgency, sentiment, summary, engine_mode) VALUES (?, ?, ?, ?, ?, ?, ?)', (record['masked_name'], record['masked_note'], record['category'], record['urgency'], record['sentiment'], record['summary'], record['engine_mode']))

def get_all_tickets() -> list[dict]:
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute('SELECT * FROM processed_tickets ORDER BY id DESC').fetchall()
        return [dict(row) for row in rows]
