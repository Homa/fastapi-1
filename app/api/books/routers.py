"""
Book router — defines all HTTP endpoints for the /books resource.

Each route:
- Uses Depends() to inject the book store (no hardcoded data here)
- Has an operation_id for stable OpenAPI client generation
- Returns typed Pydantic response models
- Raises HTTPException for error cases (404, etc.)
"""

from urllib.parse import unquote

from fastapi import APIRouter, Body, Depends, HTTPException, Path, Query

from app.api.books.models import Book, BookResponse, MessageResponse
from app.api.dependencies import get_book_store
from app.db.protocol import BookStoreProtocol

# Create a router for book endpoints
# - prefix: all routes in this router start with /books
# - tags: groups endpoints in Swagger UI under "books"
books_router = APIRouter(prefix="/books", tags=["books"])


@books_router.get(
    "",  # Route: GET /books (prefix already adds /books)
    name="Get All Books",
    summary="Fetch all books",
    description="Returns the full list of books",
    operation_id="getAllBooks",
    response_model=list[BookResponse],  # Tells FastAPI to validate/serialize response
)
async def get_all_books(store: BookStoreProtocol = Depends(get_book_store)):
    """Retrieve all books from the store."""
    return store.get_all()


@books_router.get(
    "/{book}",  # Route: GET /books/{book} — {book} is a path parameter
    name="Get Book by Title",
    summary="Fetch a book by title",
    description="Look up a single book by its title",
    operation_id="getBookByTitle",
    response_model=BookResponse,
)
async def get_book_by_title(
    # Path(...) marks this as required and adds OpenAPI docs
    book: str = Path(..., description="The title of the book (URL-encoded)"),
    # Injected book store — FastAPI calls get_book_store() automatically
    store: BookStoreProtocol = Depends(get_book_store),
):
    """Look up a book by its title (case-insensitive, URL-decoded)."""
    # unquote handles URL-encoded characters (e.g. %20 → space)
    title = unquote(book)
    match = store.get_by_title(title)

    if match is None:
        # FastAPI converts HTTPException to a JSON error response
        raise HTTPException(status_code=404, detail="Book not found")

    return match


@books_router.get(
    "/search/by-author",  # Route: GET /books/search/by-author?author=...
    name="Get Books by Author",
    summary="Search books by author name",
    description="Find a book by its author",
    operation_id="getBooksByAuthor",
)
async def get_books_by_author(
    # Query(...) means this is a required query parameter (?author=value)
    author: str = Query(..., description="The author name to search for"),
    store: BookStoreProtocol = Depends(get_book_store),
) -> BookResponse:
    """Find a book by author name (case-insensitive)."""
    author_name = unquote(author)
    match = store.get_by_author(author_name)

    if match is None:
        raise HTTPException(status_code=404, detail="Author not found")

    return match


@books_router.post(
    "",  # Route: POST /books
    name="Add Book",
    summary="Add a new book",
    description="Add a book to the collection",
    operation_id="addBook",
    status_code=201,  # Return 201 Created instead of default 200
)
async def add_book(
    # Body(...) marks the request body as required
    # FastAPI automatically validates the JSON body against the Book model
    book: Book = Body(..., description="The book to add"),
    store: BookStoreProtocol = Depends(get_book_store),
) -> MessageResponse:
    """Add a new book to the collection."""
    store.add(book)
    return MessageResponse(message=f"Book '{book.title}' added successfully")
