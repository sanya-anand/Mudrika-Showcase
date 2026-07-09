import sqlite3
import os

# ✅ global DB path
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(ROOT_DIR, "database", "sign.db")

def connect_db():
    return sqlite3.connect(DB_PATH)