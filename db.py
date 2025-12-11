"""
db.py
SQLite helper for Movie Ticket Booking System
"""

import sqlite3

DB_FILE = "movies.db"

def get_conn():
    return sqlite3.connect(DB_FILE)

def init_db():
    conn = get_conn()
    cur = conn.cursor()
    # Create tables
    cur.execute("""
        CREATE TABLE IF NOT EXISTS movies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            total_seats INTEGER NOT NULL,
            available_seats INTEGER NOT NULL
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            movie_id INTEGER NOT NULL,
            customer_name TEXT NOT NULL,
            seats_booked INTEGER NOT NULL,
            FOREIGN KEY (movie_id) REFERENCES movies(id)
        )
    """)
    conn.commit()
    conn.close()

def add_movie(title, total_seats):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO movies (title, total_seats, available_seats) VALUES (?, ?, ?)",
                (title, total_seats, total_seats))
    conn.commit()
    conn.close()

def list_movies():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, title, total_seats, available_seats FROM movies")
    rows = cur.fetchall()
    conn.close()
    return rows

def get_movie(movie_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, title, total_seats, available_seats FROM movies WHERE id = ?", (movie_id,))
    row = cur.fetchone()
    conn.close()
    return row

def update_seats(movie_id, new_available):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("UPDATE movies SET available_seats = ? WHERE id = ?", (new_available, movie_id))
    conn.commit()
    conn.close()

def book_ticket(movie_id, customer_name, seats):
    movie = get_movie(movie_id)
    if not movie:
        return False
    if seats > movie[3]:
        return False
    update_seats(movie_id, movie[3] - seats)
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO bookings (movie_id, customer_name, seats_booked) VALUES (?, ?, ?)",
                (movie_id, customer_name, seats))
    conn.commit()
    conn.close()
    return True

def list_bookings():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT b.id, m.title, b.customer_name, b.seats_booked
        FROM bookings b
        JOIN movies m ON b.movie_id = m.id
    """)
    rows = cur.fetchall()
    conn.close()
    return rows
