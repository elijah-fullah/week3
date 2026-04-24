from fastapi import FastAPI
import asyncio
from typing import List, Dict

app = FastAPI()

books: List[Dict] = [
    {"id": 1, "title": "Python Basics", "available": True},
    {"id": 2, "title": "Data Science", "available": True},
]

borrowed_books: List[Dict] = []

# ✅ Async borrow
async def borrow_book(user_id: int, book_id: int) -> str:
    await asyncio.sleep(2)  # simulate delay

    for book in books:
        if book["id"] == book_id and book["available"]:
            book["available"] = False
            borrowed_books.append({
                "user_id": user_id,
                "book_id": book_id
            })
            return f"User {user_id} borrowed book {book_id}"

    return "Book not available"

# ✅ Async return
async def return_book(user_id: int, book_id: int) -> str:
    await asyncio.sleep(2)

    for record in borrowed_books:
        if record["user_id"] == user_id and record["book_id"] == book_id:
            borrowed_books.remove(record)

            for book in books:
                if book["id"] == book_id:
                    book["available"] = True

            return f"User {user_id} returned book {book_id}"

    return "Record not found"

# 🌐 Endpoint to borrow
@app.get("/borrow")
async def borrow(user_id: int, book_id: int):
    result = await borrow_book(user_id, book_id)
    return {"message": result}

# 🌐 Endpoint to return
@app.get("/return")
async def return_book_api(user_id: int, book_id: int):
    result = await return_book(user_id, book_id)
    return {"message": result}

# 🌐 Test concurrency
@app.get("/simulate")
async def simulate():
    results = await asyncio.gather(
        borrow_book(1, 1),
        borrow_book(2, 2),
        return_book(1, 1)
    )
    return {"results": results}