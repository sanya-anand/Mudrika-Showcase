import sqlite3
import os

# Go to project root → database/sign.db
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(ROOT_DIR, "database", "sign.db")

# Ensure folder exists
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS signs")

cursor.execute("""
CREATE TABLE signs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    word TEXT UNIQUE NOT NULL,
    blend_file TEXT NOT NULL,
    action_name TEXT NOT NULL
)
""")

conn.commit()
conn.close()

print("✅ Database created correctly")
print("DB path:", DB_PATH)

