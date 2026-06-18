import sqlite3

conn = sqlite3.connect("music.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS search_history(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    song_name TEXT,
    artist TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS favorites(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    song_name TEXT,
    artist TEXT
)
""")

conn.commit()
conn.close()

print("Database Created Successfully")