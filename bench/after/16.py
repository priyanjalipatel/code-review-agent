def find_user(cursor, name):
    cursor.execute("SELECT id, name FROM users WHERE name = ?", (name,))
    return cursor.fetchone()


def search_users(cursor, text):
    query = "SELECT id, name FROM users WHERE name LIKE ?"
    cursor.execute(query, (f"%{text}%",))
    return cursor.fetchall()
