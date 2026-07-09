import sqlite3
import os

# ✅ Global DB path
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(ROOT_DIR, "database", "sign.db")

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

signs = [
    # Words
    ("awesome", "beautifulfin.glb", "awesome"),
    ("deaf", "beautifulfin.glb", "deaf"),
    ("don't like", "beautifulfin.glb", "don't like"),
    ("happy", "beautifulfin.glb", "happy"),
    ("hello", "beautifulfin.glb", "hello"),
    ("help", "beautifulfin.glb", "help"),
    ("I", "beautifulfin.glb", "I"),
    ("idle", "beautifulfin.glb", "idle"),
    ("like", "beautifulfin.glb", "like"),
    ("no", "beautifulfin.glb", "no"),
    ("sad", "beautifulfin.glb", "sad"),
    ("smart", "beautifulfin.glb", "smart"),
    ("sorry", "beautifulfin.glb", "sorry"),
    ("system", "beautifulfin.glb", "system"),
    ("this", "beautifulfin.glb", "this"),
    ("yes", "beautifulfin.glb", "yes"),
    ("you", "beautifulfin.glb", "you"),

    # Letters
    ("a", "beautifulfin.glb", "a"),
    ("d", "beautifulfin.glb", "d"),
    ("i", "beautifulfin.glb", "i"),
    ("k", "beautifulfin.glb", "k"),
    ("m", "beautifulfin.glb", "m"),
    ("r", "beautifulfin.glb", "r"),
    ("u", "beautifulfin.glb", "u"),
    ("y", "beautifulfin.glb", "y"),
]

cursor.executemany("""
    INSERT OR IGNORE INTO signs (word, blend_file, action_name)
    VALUES (?, ?, ?)
""", signs)

conn.commit()
conn.close()

print("✅ All signs inserted correctly")
print("Using DB:", DB_PATH)