import sqlite3
from config import DB_NAME


def check_admin(tg_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    SELECT is_admin FROM users WHERE tg_id = ?
    """, (tg_id,))

    data = cur.fetchone()

    cur.close()
    return bool(data[0])


def get_admins():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    SELECT * FROM users WHERE is_admin = 1
    """)

    data = cur.fetchall()
    return data


def get_admin_info(tg_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    SELECT * FROM users WHERE tg_id = ?
    """, (tg_id,))

    data = cur.fetchone()
    return data


def make_user_admin(tg_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    SELECT * FROM users WHERE tg_id = ?
    """, (tg_id,))

    data = cur.fetchone()

    if not data:
        return "NO USER"

    id, user_tg_id, name, username, lang, is_admin, time = data

    if is_admin == 1:
        return "HE IS ADMIN"

    cur.execute("""
    UPDATE users SET is_admin = 1 WHERE tg_id = ?    
    """, (tg_id,))

    conn.commit()
    conn.close()


def make_admin_user(tg_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    UPDATE users SET is_admin = 0 WHERE tg_id = ?
    """, (tg_id,))

    conn.commit()
    conn.close()


def see_all_users():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    SELECT COUNT(*) FROM users
    """)

    data = cur.fetchone()[0]

    conn.close()
    return data
