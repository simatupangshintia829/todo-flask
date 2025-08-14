# init_db.py
import sqlite3

conn = sqlite3.connect('todo.db')
with open('schema.sql', 'r') as f:
    conn.executescript(f.read())
conn.commit()
conn.close()
print("Database 'todo.db' dibuat dengan tabel todos.")

