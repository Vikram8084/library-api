"""
Test Script for Library API
This script demonstrates how to test the API using Python requests library.
Run this AFTER starting the main.py server.
"""

import requests
import json
import time


BASE_URL = "http://127.0.0.1:8000"

def print_section(title):
    """Helper function to print section headers"""
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)

def test_api():
    """Test all API endpoints"""
    
    print_section("Starting Library API Tests")
    
   
    time.sleep(1)
    
   
    print_section(" Test 1: Adding Books (POST /books)")
    
    books_to_add = [
        {"id": 14, "title": "Programming in ANSI C", "author": "E. Balagurusamy", "year": 2024},
        {"id": 15, "title": "India Tomorrow", "author": "Sanjeev Sanyal", "year": 2024},
        {"id": 13, "title": "Zero to Mastery in Python Programming", "author": "R.K Yadav, Srinivas Arukunda, Monu Singh", "year": 2024}
       
    ]
    
    for book in books_to_add:
        response = requests.post(f"{BASE_URL}/books", json=book)
        if response.status_code == 201:
            print(f"Added: {book['title']} (ID: {book['id']})")
        else:
            print(f"Failed to add: {book['title']}")
            print(f"   Error: {response.json()}")
    
    print_section("Test 2: Getting All Books (GET /books)")
    
    response = requests.get(f"{BASE_URL}/books")
    if response.status_code == 200:
        books = response.json()
        print(f"Total books in library: {len(books)}")
        for book in books:
            print(f"   - {book['title']} by {book['author']} ({book['year']})")
    else:
        print(f"Failed to get books")
    
   
    print_section("Test 3: Getting Book by ID (GET /books/1)")
    
    response = requests.get(f"{BASE_URL}/books/1")
    if response.status_code == 200:
        book = response.json()
        print(f"Retrieved book:")
        print(f"   ID: {book['id']}")
        print(f"   Title: {book['title']}")
        print(f"   Author: {book['author']}")
        print(f"   Year: {book['year']}")
    else:
        print(f"Failed to get book")

   
    print_section("Test 4: Searching Books by Year (GET /books/search?year=2024)")

    response = requests.get(f"{BASE_URL}/books/search", params={"year": 2024})

    if response.status_code == 200:
        books = response.json()
        print(f"Found {len(books)} book(s) published in 2024:")
        for book in books:
            print(f"   - {book['title']} by {book['author']}")
    else:
        print(f"Failed to search books")
    
    
    print_section("Test 5: Searching Books by Year (GET /books/search?year=1949)")
    
    response = requests.get(f"{BASE_URL}/books/search/", params={"year": 1949})
    if response.status_code == 200:
        books = response.json()
        print(f"Found {len(books)} book(s) published in 1949:")
        for book in books:
            print(f"   - {book['title']} by {book['author']}")
    else:
        print(f"Failed to search books")



    print_section("Test 6: Deleting a Book (DELETE /books/3)")
    
    response = requests.delete(f"{BASE_URL}/books/3")
    if response.status_code == 200:
        result = response.json()
        print(f" {result['message']}")
        print(f"   Deleted: {result['deleted_book']['title']}")
    else:
        print(f"Failed to delete book")
    
  
    print_section("Test 7: Verifying Deletion (GET /books/3)")
    
    response = requests.get(f"{BASE_URL}/books/3")
    if response.status_code == 404:
        print(f"Book successfully deleted (404 Not Found as expected)")
    else:
        print(f"Book still exists (unexpected)")
    
    print_section("Test 8: Final Book Count (GET /books)")

    response = requests.get(f"{BASE_URL}/books")
    if response.status_code == 200:
        books = response.json()
        print(f"Total books remaining: {len(books)}")
        for book in books:
            print(f"   - ID {book['id']}: {book['title']}")
    
    print_section(" All Tests Completed!")
    print("\n Tip: Visit http://127.0.0.1:8000/docs for interactive API documentation\n")

if __name__ == "__main__":
    try:
        test_api()
    except requests.exceptions.ConnectionError:
        print("\n Error: Could not connect to the API server.")
        print(" Make sure the server is running by executing: python main.py")
    except Exception as e:
        print(f"\n An error occurred: {e}")
