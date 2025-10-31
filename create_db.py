import sqlite3
from config import DB_NAME, FILE_CREATE_NAME
from config import FILE_CREATE_NAME

def create_db():
# читаємо файл зі скриптом для створення БД
    with open(FILE_CREATE_NAME, 'r') as f:
        sql = f.read()

# створюємо з'єднання з БД (якщо файлу з БД немає, він буде створений)
    with sqlite3.connect(DB_NAME) as con:
        cur = con.cursor()
# виконуємо скрипт із файлу, який створить таблиці в БД
        cur.executescript(sql)

if __name__ == "__main__":
    create_db()

