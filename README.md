# Notes-App
Совместный проект на фреймфорке FastApi

1. Импорт библиотек
 
 • uvicorn — запускает сервер FastAPI
 • FastAPI — создаёт API
 • HTTPException — позволяет возвращать ошибки (например 404)
 • FileResponse — отправляет HTML файл пользователю
 • BaseModel — используется для проверки данных
 • sqlite3 — библиотека для работы с базой данных SQLite

2. Название базы данных:
   DB_NAME = "prosto.db"

3. Cоздание приложения fastapi:
app = FastAPI()

4. код который выполняеться при запуске сервера.

@app.on_event("startup")
def startup():
    create_table()
    print("Database created")

когда сервер запускаеться выполняеться функция create_table()

5. Созлдание таблицы:
   
   def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
   
   connect() — подключение к базе данных
   cursor() — объект для выполнения SQL команд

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
AUTOINCREMENT — id увеличивается автоматически.
commit() — сохранить изменения
close() — закрыть соединение

6.HTML страницы:

@app.get("/")
async def main():
    return FileResponse("public/index.html")

код позваляет открывать http://127.0.0.1:8000 и ему отправляеться файл "public/index.html"
другие страницы по примеру выше
/find
/add
/result

7. модель данных
   pydantic
   FastAPI

   class Newnote(BaseModel):
    title: str
    content: str
   модель данных
   fastapi ожидает json в таком виде
   {
"title": "Заголовок",
"content": "Текст"
}

8. Получить все заметки
@app.get("/notes")
Этот маршрут возвращает все заметки из базы данных.

SQL запрос:

SELECT * FROM items
Получение данных
rows = cursor.fetchall()
fetchall() получает все строки из таблицы.

Пример результата:

[(1, "title1", "text1"),
 (2, "title2", "text2")]
Преобразование в JSON
notes = []

for row in rows:
    notes.append({
        "id": row[0],
        "title": row[1],
        "content": row[2]
    })
Создаётся список словарей:

[
 {
  "id":1,
  "title":"hello",
  "content":"text"
 }
]

9. Получить одну заметку
@app.get("/notes/{id}")
Пример запроса:

/notes/1
SQL запрос:

SELECT * FROM items WHERE id=?
? — это безопасная подстановка значения.

Если заметка найдена:

return {
"id": row[0],
"title": row[1],
"content": row[2]
}
Если нет:

raise HTTPException(status_code=404)

10. Создать заметку
@app.post("/notes")
SQL запрос:

INSERT INTO items (title, content) VALUES (?, ?)
Это добавляет новую строку в таблицу.


11. Изменить заметку
@app.put("/notes/{id}")
SQL запрос:

UPDATE items SET title=?, content=? WHERE id=?
Он изменяет заметку по id.

12. Удалить заметку
@app.delete("/notes/{id}")
SQL запрос:

DELETE FROM items WHERE id=?
Он удаляет заметку.


Как работает весь проект
запускается сервер

создаётся база prosto.db
создаётся таблица items
сайт отправляет запросы
FastAPI работает с SQLite

  

   

   
