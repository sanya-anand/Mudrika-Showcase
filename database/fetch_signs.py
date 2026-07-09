import sqlite3
import os

# ✅ ALWAYS use global DB path
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(ROOT_DIR, "database", "sign.db")


def get_animation_paths(words):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    animation_map = {}

    for word in words:
        normalized_word = word.strip().lower()

        cursor.execute("""
            SELECT action_name
            FROM signs
            WHERE lower(word) = ?
        """, (normalized_word,))

        result = cursor.fetchone()

        if result:
            animation_map[normalized_word] = result[0]
        else:
            print(f"⚠ No DB match for word: {normalized_word}")

    conn.close()
    return animation_map

