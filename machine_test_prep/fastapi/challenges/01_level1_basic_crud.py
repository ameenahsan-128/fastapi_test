"""
🟢 LEVEL 1: FastAPI Basic CRUD (15 minutes)

CHALLENGE: Create a FastAPI application for managing books

REQUIREMENTS:
1. Create Book model using Pydantic: id, title, author, year
2. In-memory storage (list)
3. Implement endpoints:
   - GET /books - Get all books
   - GET /books/{id} - Get book by ID
   - POST /books - Create book
   - PUT /books/{id} - Update book
   - DELETE /books/{id} - Delete book

4. Use proper Pydantic models for request/response
5. Return appropriate HTTP status codes

EXAMPLE:
POST /books with {"title": "1984", "author": "George Orwell", "year": 1949}
GET /books -> [{"id": 1, "title": "1984", "author": "George Orwell", "year": 1949}]

⏱️ START YOUR TIMER NOW!
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

# Pydantic Models
class BookBase(BaseModel):
    """Base model for Book"""
    pass  # TODO: Define fields


class BookCreate(BookBase):
    """Model for creating a book"""
    pass


class Book(BookBase):
    """Model for Book with ID"""
    pass  # TODO: Add id field


# In-memory storage
books = []
next_id = 1


@app.get("/books", response_model=List[Book])
def get_books():
    """Get all books"""
    pass  # TODO: Implement this


@app.get("/books/{book_id}", response_model=Book)
def get_book(book_id: int):
    """Get a specific book"""
    pass  # TODO: Implement this


@app.post("/books", response_model=Book, status_code=201)
def create_book(book: BookCreate):
    """Create a new book"""
    pass  # TODO: Implement this


@app.put("/books/{book_id}", response_model=Book)
def update_book(book_id: int, book: BookCreate):
    """Update a book"""
    pass  # TODO: Implement this


@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    """Delete a book"""
    pass  # TODO: Implement this


# Run with: uvicorn 01_level1_basic_crud:app --reload

# TESTING COMMANDS:
"""
# Create book
curl -X POST http://localhost:8000/books -H "Content-Type: application/json" -d '{"title": "1984", "author": "George Orwell", "year": 1949}'

# Get all books
curl http://localhost:8000/books

# Get specific book
curl http://localhost:8000/books/1

# Update book
curl -X PUT http://localhost:8000/books/1 -H "Content-Type: application/json" -d '{"title": "1984", "author": "G. Orwell", "year": 1949}'

# Delete book
curl -X DELETE http://localhost:8000/books/1

# Interactive docs
Open http://localhost:8000/docs in browser
"""
