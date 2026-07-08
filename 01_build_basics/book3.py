from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()


# Model stored in the database/list
class Book(BaseModel):
    id: int
    title: str
    author: str
    description: str
    rating: int
    published_date: int


# Model used for request validation
class BookRequest(BaseModel):
    id: Optional[int] = None
    title: str = Field(min_length=3)
    author: str = Field(min_length=3)
    description: str = Field(min_length=1, max_length=100)
    rating: int = Field(gt=0, lt=6)
    published_date: int = Field(gt=1900, le=2026)

    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "FastAPI Guide",
                "author": "Danish",
                "description": "Learn FastAPI step by step",
                "rating": 5,
                "published_date": 2012
            }
        }
    }


BOOKS = [
    Book(id=1, title="cs & ds", author="danish", description="a very nice book", rating=5, published_date=2011),
    Book(id=2, title="Python Basics", author="John Smith", description="Introduction to Python programming", rating=4, published_date=2010),
    Book(id=3, title="FastAPI Guide", author="Sarah Johnson", description="Learn FastAPI from scratch", rating=5, published_date=2007),
    Book(id=4, title="Machine Learning", author="Andrew Brown", description="Fundamentals of machine learning", rating=5, published_date=2020),
    Book(id=5, title="Data Structures", author="Michael Lee", description="Understanding common data structures", rating=4, published_date=2021),
    Book(id=6, title="Algorithms Made Easy", author="Robert Davis", description="Algorithm concepts with examples", rating=5, published_date=2024),
    Book(id=7, title="Deep Learning", author="Emily Wilson", description="Neural networks and deep learning concepts", rating=4, published_date=2022)
]


@app.get("/books", status_code=status.HTTP_200_OK)
async def read_all_books():
    return BOOKS


@app.get("/books/{book_id}", status_code=status.HTTP_200_OK)
async def read_book(book_id: int):
    for book in BOOKS:
        if book.id == book_id:
            return book

    raise HTTPException(status_code=404, detail="Item not found")


@app.get("/fetch/{rating}", status_code=status.HTTP_200_OK)
async def fetch_book(rating: int):
    add_list = []

    for book in BOOKS:
        if book.rating == rating:
            add_list.append(book)

    return add_list


@app.post("/create-book", status_code=status.HTTP_201_CREATED)
async def create_book(book_request: BookRequest):

    new_book = Book(
        id=generate_book_id(),
        title=book_request.title,
        author=book_request.author,
        description=book_request.description,
        rating=book_request.rating,
        published_date=book_request.published_date
    )

    BOOKS.append(new_book)

    return {
        "message": "Book added successfully",
        "book": new_book
    }


def generate_book_id():
    if len(BOOKS) > 0:
        return BOOKS[-1].id + 1
    return 1


@app.put("/books/update_book", status_code=status.HTTP_200_OK)
async def update_book(book: BookRequest):

    for i in range(len(BOOKS)):
        if BOOKS[i].id == book.id:

            BOOKS[i] = Book(
                id=book.id,
                title=book.title,
                author=book.author,
                description=book.description,
                rating=book.rating,
                published_date=book.published_date
            )

            return {
                "message": "Book updated successfully",
                "book": BOOKS[i]
            }

    raise HTTPException(status_code=404, detail="Item not found")


@app.delete("/books/{book_id}", status_code=status.HTTP_200_OK)
async def delete_book(book_id: int):

    for i in range(len(BOOKS)):
        if BOOKS[i].id == book_id:
            deleted_book = BOOKS.pop(i)

            return {
                "message": "Book deleted successfully",
                "book": deleted_book
            }

    raise HTTPException(status_code=404, detail="Item not found")


@app.get("/fetch/year/{published_date}", status_code=status.HTTP_200_OK)
async def get_book(published_date: int):

    year = []

    for book in BOOKS:
        if book.published_date == published_date:
            year.append(book)

    return year