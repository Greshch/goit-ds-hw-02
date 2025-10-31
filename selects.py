import sqlite3
from config import DB_NAME

def execute_query(sql: str) -> list:
    with sqlite3.connect(DB_NAME) as con:
        cur = con.cursor()
        cur.execute(sql)
        return cur.fetchall()
