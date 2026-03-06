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


  

   

   
