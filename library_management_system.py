import sqlite3

# Connect to database (creates one if not exists)
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# Create table if it doesn’t exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    year INTEGER NOT NULL
)
""")
conn.commit()


def add_book():
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")
    year = input("Enter Year Published: ")

    cursor.execute("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", (title, author, year))
    conn.commit()
    print("\n✅ Book added successfully!\n")


def view_books():
    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()
    if books:
        print("\n📚 Books in Library:")
        print("-" * 40)
        for book in books:
            print(f"ID: {book[0]} | Title: {book[1]} | Author: {book[2]} | Year: {book[3]}")
        print("-" * 40)
    else:
        print("\n⚠️ No books found.\n")


def search_book():
    keyword = input("Enter book title to search: ").lower()
    cursor.execute("SELECT * FROM books WHERE LOWER(title) LIKE ?", ('%' + keyword + '%',))
    results = cursor.fetchall()
    if results:
        print("\n🔍 Search Results:")
        print("-" * 40)
        for book in results:
            print(f"ID: {book[0]} | Title: {book[1]} | Author: {book[2]} | Year: {book[3]}")
        print("-" * 40)
    else:
        print("\n❌ No matching books found.\n")


def delete_book():
    view_books()
    book_id = input("Enter Book ID to delete: ")
    cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
    conn.commit()
    print("\n🗑️ Book deleted successfully!\n")


def main():
    while True:
        print("\n=== 📖 Library Management System ===")
        print("1. Add New Book")
        print("2. View All Books")
        print("3. Search Book by Title")
        print("4. Delete Book")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            search_book()
        elif choice == "4":
            delete_book()
        elif choice == "5":
            print("\n👋 Exiting Library System. Goodbye!\n")
            break
        else:
            print("\n⚠️ Invalid choice. Please try again.\n")


if __name__ == "__main__":
    main()
    conn.close()
