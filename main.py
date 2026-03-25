from fastapi import FastAPI

app = FastAPI()

# Data contoh
books = [
    {"id": 1, "title": "Belajar Docker", "author": "Budi"},
    {"id": 2, "title": "Tutorial Git", "author": "Andi"},
    {"id": 3, "title": "Python untuk Pemula", "author": "Citra"},
    {"id": 4, "title": "Web Development dengan FastAPI", "author": "Doni"},
    {"id": 5, "title": "Database Design", "author": "Eka"}
]

@app.get("/")
def home():
    return {"message": "Selamat datang di API Perpustakaan"}

@app.get("/books")
def get_books():
    return {"data": books}