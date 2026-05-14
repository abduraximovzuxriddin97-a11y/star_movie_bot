import sqlite3
from config import DB_NAME


def create_tables():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tg_id INTEGER,
                name TEXT,
                username TEXT,
                language TEXT,
                is_admin BOOLEAN DEFAULT 0,
                joined_at DATETIME DEFAULT CURRENT_TIMESTAMP
                )
    """)


    cur.execute("""
    CREATE TABLE IF NOT EXISTS movies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                description TEXT,
                country TEXT,
                language TEXT,
                year TEXT,
                movie_code TEXT,
                poster_img TEXT,
                video_id TEXT,
                joined_at_kino DATETIME DEFAULT CURRENT_TIMESTAMP
                )
    """)


    cur.execute("""
    CREATE TABLE IF NOT EXISTS channels (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                url TEXT,
                channel_id TEXT,
                joined_at_channel DATETIME DEFAULT CURRENT_TIMESTAMP
                )
    """)


    conn.commit()
    conn.close()


# def add_channel_first():
#     conn = sqlite3.connect("bot.db")
#     cur = conn.cursor()

#     cur.execute("""
#     INSERT INTO channels (name, url, channel_id)
#                 VALUES (?, ?, ?)
#     """, ("🐍Python Developers", "https://t.me/abduraximov_python_dev", "-1003774978362",))

#     conn.commit()
#     conn.close()
#     print("Kanal qo'shildi")

# add_channel_first()


# def add_admin_with_code(tg_id):
#     conn = sqlite3.connect("bot.db")
#     cur = conn.cursor()

#     cur.execute("""
#     UPDATE users SET is_admin = 1 WHERE tg_id = ?
#     """, (tg_id,))

#     conn.commit()
#     conn.close()
#     print("+")

# add_admin_with_code(2049409953)
