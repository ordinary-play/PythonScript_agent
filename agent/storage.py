import sqlite3

DB_PATH = "data/scripts.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scripts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic TEXT,
            script TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_script(topic, script):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO scripts (topic, script) VALUES (?, ?)", (topic, script))
    conn.commit()
    conn.close()

def get_scripts():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT topic, script FROM scripts ORDER BY id DESC LIMIT 10")
    rows = cursor.fetchall()
    conn.close()
    return rows
