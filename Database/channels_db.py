import sqlite3
from config import DB_NAME


def get_id_channels():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    SELECT channel_id FROM channels
    """)

    data = cur.fetchall()

    conn.close()
    return data


def get_url_channels():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    SELECT url FROM channels
    """)

    data = cur.fetchall()

    cur.close()
    return data


def get_all_channel():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    SELECT * FROM channels
    """)

    data = cur.fetchall()
    conn.close()
    return data


def add_channel(name, url, channel_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO channels (name, url, channel_id)
                VALUES (?, ?, ?)
    """, (name, url, channel_id,))

    conn.commit()
    conn.close()


def get_channel(channel_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    SELECT * FROM channels WHERE channel_id = ?
    """, (channel_id,))

    data = cur.fetchone()

    conn.close()
    return data


def delete_channel(channel_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    DELETE FROM channels WHERE channel_id = ?
    """, (channel_id,))

    conn.commit()
    conn.close()