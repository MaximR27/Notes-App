import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
import sqlite3

DB_NAME = "prosto.db"

app = FastAPI()


@app.on_event("startup")
def startup():
    create_table()
    print("Database created")

# создание таблицы
def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS items(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        content TEXT
    )
    """)

    conn.commit()
    conn.close()


create_table()


# страницы
@app.get("/")
async def main():
    return FileResponse("public/index.html")


@app.get("/find")
async def find():
    return FileResponse("public/find.html")


@app.get("/add")
async def add_page():
    return FileResponse("public/add.html")


@app.get("/result")
async def result_page():
    return FileResponse("public/result.html")


# модель заметки
class Newnote(BaseModel):
    title: str
    content: str


# получить все заметки
@app.get("/notes")
def read_notes():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM items")
    rows = cursor.fetchall()

    conn.close()

    notes = []
    for row in rows:
        notes.append({
            "id": row[0],
            "title": row[1],
            "content": row[2]
        })

    return notes


# получить одну заметку
@app.get("/notes/{id}")
def read_note(id: int):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM items WHERE id=?", (id,))
    row = cursor.fetchone()

    conn.close()

    if row:
        return {
            "id": row[0],
            "title": row[1],
            "content": row[2]
        }

    raise HTTPException(status_code=404, detail="note not found")


# создать заметку
@app.post("/notes")
def create_note(note: Newnote):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO items (title, content) VALUES (?, ?)",
        (note.title, note.content)
    )

    conn.commit()
    conn.close()

    return {"success": True}


# изменить заметку
@app.put("/notes/{id}")
def update_note(id: int, note: Newnote):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE items SET title=?, content=? WHERE id=?",
        (note.title, note.content, id)
    )

    conn.commit()
    conn.close()

    return {"success": True}


# удалить заметку
@app.delete("/notes/{id}")
def delete_note(id: int):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM items WHERE id=?", (id,))

    conn.commit()
    conn.close()

    return {"success": True}


if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)