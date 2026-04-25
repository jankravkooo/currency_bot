import os
import sqlite3

def init_db():
    os.makedirs('database', exist_ok = True)

    DB_PATH = os.path.join('database', 'database.db')

    with sqlite3.connect(DB_PATH) as db:
        cursor = db.cursor()
        cursor.execute("""CREATE TABLE IF NOT EXISTS users(
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       user_id INTEGER,
                       region TEXT,
                       subscribe_type TEXT)""")
        db.commit()