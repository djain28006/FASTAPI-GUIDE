from fastapi import FastAPI,Body
from pydantic import BaseModel

app=FastAPI()

class Book(BaseModel) :
    id: int 
    title: str
    author: str
    description:str
    rating:int

    def __init__(self,id,title,author,description,rating):
        self.id=id
        self.title=title
        self.author=author
        self.description=description
        self.rating=rating


BOOKS = [
    Book(1, 'cs & ds', 'danish', 'a very nice book', 5),
    Book(2, 'Python Basics', 'John Smith', 'Introduction to Python programming', 4),
    Book(3, 'FastAPI Guide', 'Sarah Johnson', 'Learn FastAPI from scratch', 5),
    Book(4, 'Machine Learning', 'Andrew Brown', 'Fundamentals of machine learning', 5),
    Book(5, 'Data Structures', 'Michael Lee', 'Understanding common data structures', 4),
    Book(6, 'Algorithms Made Easy', 'Robert Davis', 'Algorithm concepts with examples', 5),
    Book(7, 'Deep Learning', 'Emily Wilson', 'Neural networks and deep learning concepts', 4)
]

@app.get("/books")
async def read_all_books():
    return BOOKS

# without data validation 
@app.post("/create-book")
async def create_book(book_request = Body()):
    BOOKS.append(book_request)
    return BOOKS
