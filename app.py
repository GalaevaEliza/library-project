from fastapi import FastAPI
from pydantic import BaseModel
import psycopg2
import os
import time

app = FastAPI()

def get_db():
    return psycopg2.connect(
        dbname=os.getenv("POSTGRES_DB", "library"),
        user=os.getenv("POSTGRES_USER", "admin"),
        password=os.getenv("POSTGRES_PASSWORD", "secret"),
        host="postgres",
        port="5432"
    )

def wait_for_db():
    while True:
        try:
            conn = get_db()
            conn.close()
            break
        except:
            time.sleep(2)

wait_for_db()

conn = get_db()
cur = conn.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS books (id SERIAL PRIMARY KEY, title VARCHAR(100), author VARCHAR(100))")
conn.commit()
cur.execute("SELECT COUNT(*) FROM books")
if cur.fetchone()[0] == 0:
    cur.execute("INSERT INTO books (title, author) VALUES ('Война и мир', 'Толстой'), ('Преступление и наказание', 'Достоевский')")
    conn.commit()
cur.close()
conn.close()

class Book(BaseModel):
    title: str
    author: str

@app.get("/")
def read_root():
    return {"message": "Библиотека книг работает! Версия 2.0"}

@app.get("/books")
def get_books():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, title, author FROM books")
    books = [{"id": r[0], "title": r[1], "author": r[2]} for r in cur.fetchall()]
    cur.close()
    conn.close()
    return books

@app.post("/books")
def add_book(book: Book):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("INSERT INTO books (title, author) VALUES (%s, %s) RETURNING id", (book.title, book.author))
    book_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    return {"id": book_id, "title": book.title, "author": book.author}

