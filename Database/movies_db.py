import sqlite3
from config import DB_NAME


def get_all_film():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    SELECT * FROM movies
    """)

    data = cur.fetchall()

    conn.close()
    return data


def add_movie(title, description, country, language, year, movie_code, poster_img, video_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO movies (title, description, country, language, year, movie_code, poster_img, video_id)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (title, description, country, language, year, movie_code, poster_img, video_id,))

    conn.commit()
    conn.close()


def get_movie_bycode(movie_code):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    SELECT * FROM movies WHERE movie_code = ?
    """, (movie_code,))

    data = cur.fetchone()

    conn.close()
    return data


def number_of_movies():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    SELECT COUNT(*) FROM movies
    """)

    data = cur.fetchone()[0]

    conn.close()
    return data


def delete_movie(code):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    DELETE FROM movies WHERE movie_code = ?
    """, (code,))

    conn.commit()
    conn.close()
