"""
SOLUTIONS: FastAPI Basic CRUD
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()


# Pydantic Models
class BookBase(BaseModel):
    """Base model for Book"""
    title: str
    author: str
    year: int


class BookCreate(BookBase):
    """Model for creating a book (same as base for this simple example)"""
    pass


class Book(BookBase):
    """Model for Book with ID"""
    id: int
    
    class Config:
        # This allows the model to work with ORM objects
        from_attributes = True


# In-memory storage
books: List[Book] = []
next_id = 1


@app.get("/books", response_model=List[Book])
def get_books():
    """Get all books"""
    return books


@app.get("/books/{book_id}", response_model=Book)
def get_book(book_id: int):
    """Get a specific book"""
    book = next((b for b in books if b.id == book_id), None)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@app.post("/books", response_model=Book, status_code=201)
def create_book(book: BookCreate):
    """Create a new book"""
    global next_id
    
    new_book = Book(
        id=next_id,
        title=book.title,
        author=book.author,
        year=book.year
    )
    books.append(new_book)
    next_id += 1
    
    return new_book


@app.put("/books/{book_id}", response_model=Book)
def update_book(book_id: int, book_update: BookCreate):
    """Update a book"""
    book = next((b for b in books if b.id == book_id), None)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    
    # Update fields
    book.title = book_update.title
    book.author = book_update.author
    book.year = book_update.year
    
    return book


@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    """Delete a book"""
    global books
    book = next((b for b in books if b.id == book_id), None)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    
    books = [b for b in books if b.id != book_id]
    return {"message": "Book deleted successfully"}


# KEY LEARNING POINTS:
# 1. Pydantic models for data validation
# 2. Type hints everywhere (List[Book], int, etc.)
# 3. response_model for automatic serialization
# 4. HTTPException for error responses
# 5. status_code parameter for custom status codes
# 6. Automatic API documentation at /docs
# 7. BaseModel inheritance for code reuse
# 8. Config class for model configuration
# 9. Path parameters: {book_id}
# 10. Request body: book: BookCreate

# FASTAPI vs FLASK:
# 1. FastAPI uses Pydantic for validation (Flask needs manual validation)
# 2. FastAPI has automatic docs (Flask needs extensions)
# 3. FastAPI uses type hints (Flask doesn't require them)
# 4. FastAPI raises HTTPException (Flask returns jsonify with status)
# 5. FastAPI has async support built-in

# COMMON MISTAKES:
# 1. Forgetting to raise HTTPException (returning None instead)
# 2. Not using response_model
# 3. Forgetting type hints
# 4. Not using Pydantic models for request validation
# 5. Confusing BookCreate and Book models
