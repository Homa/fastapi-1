"""
Tests for the /books endpoints.

Covers:
- GET /api/v1/books — list all books
- GET /api/v1/books/{title} — find by title (success + 404)
- GET /api/v1/books/search/by-author — find by author (success + 404)
- POST /api/v1/books — add a book (success + validation error)
"""

import pytest


@pytest.mark.asyncio
async def test_get_all_books(client):
    """GET /books should return a non-empty list with correct structure."""
    response = await client.get("/api/v1/books")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    # Verify each book has the expected fields
    assert "title" in data[0]
    assert "author" in data[0]
    assert "category" in data[0]


@pytest.mark.asyncio
async def test_get_book_by_title(client):
    """GET /books/{title} with a valid title should return the book."""
    response = await client.get("/api/v1/books/1984")
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "1984"
    assert data["author"] == "George Orwell"


@pytest.mark.asyncio
async def test_get_book_not_found(client):
    """GET /books/{title} with a non-existent title should return 404."""
    response = await client.get("/api/v1/books/NonExistentBook")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_get_books_by_author(client):
    """GET /books/search/by-author with a valid author should return their book."""
    response = await client.get(
        "/api/v1/books/search/by-author", params={"author": "Frank Herbert"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["author"] == "Frank Herbert"
    assert data["title"] == "Dune"


@pytest.mark.asyncio
async def test_get_books_by_author_not_found(client):
    """GET /books/search/by-author with unknown author should return 404."""
    response = await client.get("/api/v1/books/search/by-author", params={"author": "Unknown"})
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_add_book(client):
    """POST /books with valid data should return 201 and a success message."""
    new_book = {"title": "Clean Code", "author": "Robert C. Martin", "category": "Programming"}
    response = await client.post("/api/v1/books", json=new_book)
    assert response.status_code == 201
    data = response.json()
    assert data["message"] == "Book 'Clean Code' added successfully"


@pytest.mark.asyncio
async def test_add_book_missing_fields(client):
    """POST /books with missing required fields should return 422 validation error."""
    response = await client.post("/api/v1/books", json={"title": "Incomplete"})
    assert response.status_code == 422
