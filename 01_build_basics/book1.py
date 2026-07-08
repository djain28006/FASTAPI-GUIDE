from fastapi import Body,FastAPI

app=FastAPI()

Books = {
    "book1": {
        "title": "The Alchemist",
        "author": "Paulo Coelho",
        "category": "Fiction"
    },
    "book2": {
        "title": "Atomic Habits",
        "author": "James Clear",
        "category": "Self-Help"
    },
    "book3": {
        "title": "Clean Code",
        "author": "Robert C. Martin",
        "category": "Programming"
    },
    "book4": {
        "title": "The Hobbit",
        "author": "J.R.R. Tolkien",
        "category": "Fantasy"
    },
    "book5": {
        "title": "A Brief History of Time",
        "author": "Stephen Hawking",
        "category": "Science"
    }
}

@app.get("/read")
async def first_api():
    return Books

# path parameter 
@app.get("/read1/{dynamic_param}")
async def first_api(dynamic_param):
    return {'you asked for':Books[dynamic_param]}

#query parameter +path parameter
@app.get("/books/{book_id}") #this is path
async def get_book(book_id: str, category: str): #this is query
    book = Books[book_id]

    if book["category"].lower() == category.lower():
        return book

    return {"message": "Category does not match"}
@app.post("/books/create_book")
async def create_book(new_book=Body()):
    book_id = f"book{len(Books) + 1}"
    Books[book_id] = new_book
    return {
        "message": "Book added successfully",
        "book_id": book_id,
        "book": new_book
    }

@app.put("/books/{book_id}")
async def update_book(book_id: str, new_title: str):
    if book_id not in Books:
        return {"error": "Book not found"}

    Books[book_id]["title"] = new_title
    return {
        "message": "Title updated successfully",
        "book": Books[book_id]
    }

@app.delete("/books/{book_id}")
async def delete_book(book_id: str):
    if book_id not in Books:
        return {"error": "Book not found"}

    deleted_book = Books.pop(book_id)

    return {
        "message": "Book deleted successfully",
        "deleted_book": deleted_book
    }
@app.get("/fetch")
async def fetch_record(author_user: str):
    result = []

    for book in Books.values():
        if book["author"].lower() == author_user.lower():
            result.append(book)

    return result