import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", ".."))
DB_PATH = os.path.join(ROOT_DIR, "database", "sign.db")


def get_animation_paths(gloss_tokens):
    if not gloss_tokens:
        return {}

    merged_tokens = []
    i = 0

    while i < len(gloss_tokens):
        if i + 1 < len(gloss_tokens) and gloss_tokens[i] == "don't" and gloss_tokens[i+1] == "like":
            merged_tokens.append("don't like")
            i += 2
        else:
            merged_tokens.append(gloss_tokens[i])
            i += 1

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    results = {}

    for word in merged_tokens:
        normalized_word = word.strip()

        print(f"🔍 Checking DB for: '{normalized_word}'")
        print("USING DB PATH:", DB_PATH)
        cursor.execute("""
            SELECT action_name
            FROM signs
            WHERE TRIM(word) = TRIM(?)
            COLLATE NOCASE
        """, (normalized_word,))

        row = cursor.fetchone()
        print("DB ROW:", row)
        if row:
            results[word] = row[0]
        else:
            if normalized_word not in {"am", "is", "are", "a", "the"}:
                print(f"⚠ No DB match for word: {word}")

    conn.close()
    return results