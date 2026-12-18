import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)")
cur.executemany("INSERT INTO users (name) VALUES (?)", [("Анна",), ("Борис",)])

def find_user(username: str):
    cur.execute("SELECT name FROM users WHERE name = ?", (username,))
    return cur.fetchall()

for test in ["Анна", "Мария", "' OR '1'='1"]:
    print(f"Поиск {test!r} -> {find_user(test)}")
