import sqlite3
conn=sqlite3.connect("tasks.db")
cursor=conn.cursor()


cursor.execute("""CREATE TABLE IF NOT EXISTS tasks(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               title TEXT,
               completed INTEGER,
               owner TEXT)""")
cursor.execute("""CREATE TABLE IF NOT EXISTS users(
               name TEXT,
               age INTEGER,
               password TEXT)""")
conn.commit()
conn.close()


print("Table Created")

