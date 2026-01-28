"""
Library API - In-Memory Book Inventory Management System
A REST API built with FastAPI for managing a library's book inventory.
All data is stored in-memory (no external database).
"""

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from typing import List, Optional, Dict
import uvicorn

app = FastAPI(
    title="Library API",
    description="An in-memory library book inventory management system",
    version="1.0.0"
)


class Book(BaseModel):
    id: int = Field(..., description="Unique identifier for the book")
    title: str = Field(..., description="Title of the book")
    author: str = Field(..., description="Author of the book")
    year: int = Field(..., description="Publication year")

    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "title": "The Great Gatsby",
                "author": "F. Scott Fitzgerald",
                "year": 1925
            }
        }

books_db: Dict[int, Book] = {}

@app.get("/", tags=["Root"])
async def root():
    """
    Root endpoint - Welcome message
    """
    return {
        "message": "Welcome to Library API",
        "endpoints": {
            "POST /books": "Add a new book",
            "GET /books/{id}": "Get a book by ID",
            "GET /books/search?year=XXXX": "Search books by year",
            "DELETE /books/{id}": "Delete a book by ID",
            "GET /books": "Get all books"
        }
    }

@app.post("/books", response_model=Book, status_code=201, tags=["Books"])
async def add_book(book: Book):
    """
    Add a new book to the library inventory.
    
    Args:
        book: Book object with id, title, author, and year
        
    Returns:
        The newly added book
        
    Raises:
        HTTPException: If book with the same ID already exists
    """
    if book.id in books_db:
        raise HTTPException(
            status_code=400,
            detail=f"Book with ID {book.id} already exists"
        )
    
    books_db[book.id] = book
    return book

@app.get("/books/search", response_model=List[Book], tags=["Books"])

async def search_books(year: Optional[int] = Query(None, description="Filter books by publication year")):
    """
    Search and filter books by year.
    
    Args:
        year: Publication year to filter by (optional)
        
    Returns:
        List of books matching the filter criteria
    """
    if year is None:

        return list(books_db.values())
    
    filtered_books = [book for book in books_db.values() if book.year == year]
    return filtered_books

@app.get("/books", response_model=List[Book], tags=["Books"])
async def get_all_books():
    """
    Get all books in the library.
    
    Returns:
        List of all books
    """
    return list(books_db.values())

@app.get("/books/{id}", response_model=Book, tags=["Books"])
async def get_book(id: int):
    """
    Retrieve a book by its ID.
    
    Args:
        id: The unique identifier of the book
        
    Returns:
        Book details
        
    Raises:
        HTTPException: If book is not found
    """
    if id not in books_db:
        raise HTTPException(
            status_code=404,
            detail=f"Book with ID {id} not found"
        )
    
    return books_db[id]

@app.delete("/books/{id}", status_code=200, tags=["Books"])
async def delete_book(id: int):
    """
    Delete a book from the library by its ID.
    
    Args:
        id: The unique identifier of the book to delete
        
    Returns:
        Success message with deleted book details
        
    Raises:
        HTTPException: If book is not found
    """
    if id not in books_db:
        raise HTTPException(
            status_code=404,
            detail=f"Book with ID {id} not found"
        )
    
    deleted_book = books_db.pop(id)
    return {
        "message": f"Book with ID {id} deleted successfully",
        "deleted_book": deleted_book
    }


