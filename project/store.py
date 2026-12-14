import json
import os


def load_books(path):
    """Return the list of book dicts stored in the JSON file at path.

    Returns an empty list if the file does not exist.
    """
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_books(path, books):
    """Write the list of book dicts to the JSON file at path."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(books, f, indent=2)


def add_book(path, title, author):
    """Add a new unread book and return it.

    Raises ValueError if the title or author is empty after stripping whitespace.
    """
    title = (title or "").strip()
    author = (author or "").strip()
    if not title or not author:
        raise ValueError("Title and author must not be empty.")

    books = load_books(path)
    next_id = max((book["id"] for book in books), default=0) + 1
    book = {
        "id": next_id,
        "title": title,
        "author": author,
        "read": False,
    }
    books.append(book)
    save_books(path, books)
    return book


def mark_read(path, book_id):
    """Mark the book with book_id as read.

    Returns the updated book dict, or None if no book has that id.
    """
    books = load_books(path)
    for book in books:
        if book["id"] == book_id:
            book["read"] = True
            save_books(path, books)
            return book
    return None
