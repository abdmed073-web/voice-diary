import sqlite3
from datetime import datetime

DB_NAME = "diary.db"

def init_db():
    """Crea la tabla si no existe."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            transcript TEXT,
            sentiment TEXT,
            summary TEXT
        )
    ''')
    conn.commit()
    conn.close()

def save_entry(transcript, sentiment, summary):
    """Guarda una nueva entrada en el diario."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    date_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    cursor.execute('''
        INSERT INTO entries (date, transcript, sentiment, summary)
        VALUES (?, ?, ?, ?)
    ''', (date_str, transcript, sentiment, summary))
    conn.commit()
    conn.close()

def get_all_entries():
    """Recupera todas las entradas ordenadas por fecha."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT date, transcript, sentiment, summary FROM entries ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows