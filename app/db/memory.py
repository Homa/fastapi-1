"""
In-memory book store implementation.

This is a mock/development implementation of BookStoreProtocol.
Data lives in a Python list and is lost when the server restarts.

To replace with a real database:
1. Create app/db/postgres.py with a class implementing the same methods
2. Change the import in app/api/dependencies.py
3. Everything else (routers, tests) stays the same — that's the power of protocols!
"""

from app.api.books.models import Book

# Seed data — pre-populated books for development/testing
SEED_DATA: list[dict[str, str]] = [
    {"title": "test", "author": "Author_one", "category": "category one"},
    {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "category": "Classic"},
    {"title": "To Kill a Mockingbird", "author": "Harper Lee", "category": "Fiction"},
    {"title": "1984", "author": "George Orwell", "category": "Dystopian"},
    {"title": "The Hobbit", "author": "J.R.R. Tolkien", "category": "Fantasy"},
    {"title": "Pride and Prejudice", "author": "Jane Austen", "category": "Romance"},
    {"title": "Sapiens", "author": "Yuval Noah Harari", "category": "History"},
    {"title": "The Silent Patient", "author": "Alex Michaelides", "category": "Thriller"},
    {"title": "Atomic Habits", "author": "James Clear", "category": "Self-Help"},
    {"title": "Dune", "author": "Frank Herbert", "category": "Sci-Fi"},
    {"title": "Thinking, Fast and Slow", "author": "Daniel Kahneman", "category": "Psychology"},
]


class InMemoryBookStore:
    """
    Mock book store that keeps data in a Python list.

    Implements BookStoreProtocol implicitly (structural typing).
    Swap with PostgresBookStore for production use.
    """

    def __init__(self) -> None:
        # Copy seed data so each instance starts fresh
        self._books: list[dict[str, str]] = list(SEED_DATA)

    def get_all(self) -> list[dict[str, str]]:
        """Return all books."""
        return self._books

    def get_by_title(self, title: str) -> dict[str, str] | None:
        """Find a book by title (case-insensitive comparison)."""
        return next((b for b in self._books if b["title"].lower() == title.lower()), None)

    def get_by_author(self, author: str) -> dict[str, str] | None:
        """Find a book by author name (case-insensitive comparison)."""
        return next((b for b in self._books if b["author"].lower() == author.lower()), None)

    def add(self, book: Book) -> None:
        """Add a book by converting the Pydantic model to a dict."""
        self._books.append(book.model_dump())
