from urllib.parse import unquote

import uvicorn
from fastapi import Body, FastAPI, HTTPException, Path, Query
from pydantic import BaseModel


class Book(BaseModel):
    title: str
    author: str
    category: str


app = FastAPI(
    title="test title",
    summary="test summary .............",
    description="""
    line 1
    line2
    """,
    version="0.0.0",
    tags=["awsemness", "cool"],
)

BOOKS: list[dict[str, str]] = [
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


@app.get("/", name="Home", summary="Home page", description="home page")
async def my_home():
    return "hello"


@app.get("/books", name="Get All Books", summary="Fetch all books", description="get all books")
async def my_books():
    return BOOKS


# async def my_new_path(book: str = Path(..., description="The title of the book")):
@app.get(
    "/books/{book}",
    name="Get Book Info",
    summary="Fetch author name",
    description="get book by title description",
)
async def my_new_path(book: str = Path(..., description="book param description")):
    title = unquote(book).lower()
    matches = [b for b in BOOKS if b["title"].lower() == title]

    if not matches:
        raise HTTPException(status_code=404, detail="Book not found")

    return f"Book found is {matches[0]}"


@app.get(
    "/a",
    name="Get Books by Author",
    summary="Fetch books by author",
    description="get books by author",
)
async def get_books_by_author(author: str = Query(..., description="author param description")):
    author_name = unquote(author).lower()
    author_info = next((b for b in BOOKS if b["author"].lower() == author_name), None)

    if author_info is None:
        raise HTTPException(status_code=404, detail="Authorr not found")

    return f"Author is {author_info}"


@app.post("/books", name="Add Book", summary="Add a book", description="add a book")
async def add_book(book: Book):
    BOOKS.append(book.model_dump())
    return f"Book {book.title} added successfully"


# (Ellipsis) marks the body as strictly required
@app.post("/books2")
async def add_book2(book: Book = Body(..., description="book body description")):
    BOOKS.append(book.model_dump())
    return f"Book {book.title} added successfully"


# Uvicorn is explicitly called to serve the framework app
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=3000)

# dev only - never use --reload in production it is like watch in node
# uv run uvicorn main:app --reload
# uv run uvicorn main:app --host 0.0.0.0 --port 8000
