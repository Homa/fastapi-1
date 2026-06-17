"""
Book store protocol (interface).

Defines the contract that any book storage implementation must follow.
Uses typing.Protocol for structural subtyping (duck typing) — implementations
don't need to explicitly inherit from this class, they just need to have
the same methods with matching signatures.

This enables:
- Swapping InMemoryBookStore for PostgresBookStore without changing routers
- Easy mocking in tests
- Clear separation between "what" (protocol) and "how" (implementation)
"""

from typing import Protocol

from app.api.books.models import Book


class BookStoreProtocol(Protocol):
    """Interface for book persistence operations."""

    def get_all(self) -> list[dict[str, str]]:
        """Return all books in the store."""
        ...

    def get_by_title(self, title: str) -> dict[str, str] | None:
        """Find a book by title (case-insensitive). Returns None if not found."""
        ...

    def get_by_author(self, author: str) -> dict[str, str] | None:
        """Find a book by author (case-insensitive). Returns None if not found."""
        ...

    def add(self, book: Book) -> None:
        """Add a new book to the store."""
        ...
