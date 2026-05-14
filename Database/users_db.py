import sqlite3
from config import DB_NAME


def check_user(tg_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    SELECT * FROM users WHERE tg_id = ?
    """, (tg_id,))

    data = cur.fetchone()

    conn.close()
    return data


def add_user(tg_id, name, username, language):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO users (tg_id, name, username, language)
                VALUES (?, ?, ?, ?)
    """, (tg_id, name, username, language,))

    conn.commit()
    conn.close()


def get_user_lang(tg_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    SELECT language FROM users WHERE tg_id = ?
    """, (tg_id,))

    data = cur.fetchone()

    conn.close()
    return data[0]


def update_user_lang(lang, tg_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    UPDATE users SET language = ? WHERE tg_id = ?
    """, (lang, tg_id))

    conn.commit()
    conn.close()
    

def get_users_id():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    SELECT tg_id FROM users
    """)

    data = cur.fetchall()
    
    conn.close()
    return data
