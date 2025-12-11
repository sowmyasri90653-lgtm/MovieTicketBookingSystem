"""
main.py
Run this file in IDLE to use Movie Ticket Booking System
"""

import db
import utils

def print_menu():
    print("\n--- Movie Ticket Booking System ---")
    print("1. Add Movie")
    print("2. List Movies")
    print("3. Book Tickets")
    print("4. List Bookings")
    print("0. Exit")

def add_movie_flow():
    title = input("Enter movie title: ").strip()
    seats = utils.input_int("Enter total seats: ")
    db.add_movie(title, seats)
    print("Movie added successfully!")

def list_movies_flow():
    movies = db.list_movies()
    if not movies:
        print("No movies available.")
        return
    print("\nID | Title | Total Seats | Available Seats")
    print("------------------------------------------")
    for m in movies:
        print(f"{m[0]} | {m[1]} | {m[2]} | {m[3]}")

def book_tickets_flow():
    list_movies_flow()
    movie_id = utils.input_int("Enter movie ID to book tickets: ")
    movie = db.get_movie(movie_id)
    if not movie:
        print("Movie not found.")
        return
    print(f"Available seats: {movie[3]}")
    seats = utils.input_int("Enter number of seats to book: ")
    customer_name = input("Enter your name: ").strip()
    success = db.book_ticket(movie_id, customer_name, seats)
    if success:
        print("Tickets booked successfully!")
    else:
        print("Booking failed. Not enough seats or invalid movie ID.")

def list_bookings_flow():
    bookings = db.list_bookings()
    if not bookings:
        print("No bookings yet.")
        return
    print("\nBookingID | Movie | Customer | Seats")
    print("------------------------------------")
    for b in bookings:
        print(f"{b[0]} | {b[1]} | {b[2]} | {b[3]}")

def main():
    db.init_db()
    while True:
        print_menu()
        choice = input("Choose: ").strip()
        if choice == "1":
            add_movie_flow()
        elif choice == "2":
            list_movies_flow()
        elif choice == "3":
            book_tickets_flow()
        elif choice == "4":
            list_bookings_flow()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
