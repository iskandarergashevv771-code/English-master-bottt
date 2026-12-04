
import sqlite3

conn = sqlite3.connect(
    "english_master.db",
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY,
    username TEXT,
    words_learned INTEGER DEFAULT 0,
    correct_answers INTEGER DEFAULT 0,
    speaking_answers INTEGER DEFAULT 0
)
""")

conn.commit()


def add_user(user_id, username):
    cursor.execute(
        "INSERT OR IGNORE INTO users (user_id, username) VALUES (?, ?)",
        (user_id, username)
    )
    conn.commit()


def get_user(user_id):
    cursor.execute(
        "SELECT * FROM users WHERE user_id = ?",
        (user_id,)
    )
    return cursor.fetchone()


def add_word(user_id):
    cursor.execute(
        "UPDATE users SET words_learned = words_learned + 1 WHERE user_id = ?",
        (user_id,)
    )
    conn.commit()


def add_correct(user_id):
    cursor.execute(
        "UPDATE users SET correct_answers = correct_answers + 1 WHERE user_id = ?",
        (user_id,)
    )
    conn.commit()


def add_speaking(user_id):
    cursor.execute(
        "UPDATE users SET speaking_answers = speaking_answers + 1 WHERE user_id = ?",
        (user_id,)
    )
    conn.commit()


print("DATABASE SUCCESSFULLY CONNECTED!")
