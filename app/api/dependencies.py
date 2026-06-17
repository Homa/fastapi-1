"""
Dependency injection module.

This is where all injectable dependencies (singletons, per-request objects) live.
FastAPI's Depends() system calls these functions to provide dependencies to routes.

Pattern:
1. Define a module-level variable (initially None) for singletons
2. Create a getter function that lazily initializes the singleton
3. Use Depends(getter) in route function signatures

To swap implementations (e.g. InMemoryBookStore → PostgresBookStore),
change only this file — routers stay untouched.
"""

from app.db.memory import InMemoryBookStore
from app.db.protocol import BookStoreProtocol

# Singleton book store instance — initialized on first request
_book_store: BookStoreProtocol | None = None


def get_book_store() -> BookStoreProtocol:
    """
    Provide the book store singleton.

    Uses lazy initialization — the store is created on first call
    and reused for all subsequent requests.

    To switch to a real database, replace InMemoryBookStore with
    your PostgresBookStore (or any class implementing BookStoreProtocol).
    """
    global _book_store
    if _book_store is None:
        _book_store = InMemoryBookStore()
    return _book_store
