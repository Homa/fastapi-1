"""
Book API models (request/response schemas).

These Pydantic models define the API contract — what clients send and receive.
They are separate from DB schemas to allow the API shape to evolve independently.

- Book: request body for creating a book (POST /books)
- BookResponse: response shape for book data (GET endpoints)
- MessageResponse: generic success message response
"""

from pydantic import BaseModel, Field


class Book(BaseModel):
    """
    Request model for creating a new book.

    Field(...) means the field is required (no default value).
    'description' and 'examples' appear in the OpenAPI/Swagger docs.
    """

    title: str = Field(..., description="The title of the book", examples=["The Great Gatsby"])
    author: str = Field(..., description="The author of the book", examples=["F. Scott Fitzgerald"])
    category: str = Field(..., description="The category of the book", examples=["Classic"])


class BookResponse(BaseModel):
    """Response model for book data returned to the client."""

    title: str
    author: str
    category: str


class MessageResponse(BaseModel):
    """Generic response containing a success/info message."""

    message: str
