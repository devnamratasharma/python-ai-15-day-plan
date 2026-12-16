import sqlite3

def save_message(conn,role,content):
    conn.execute("INSERT INTO messages VALUES (?,?)" , (role,content))
    conn.commit()

def load_messages(conn):
    rows=conn.execute("SELECT * FROM messages ").fetchall()
    return [{"role": r, "content": c} for r, c in rows]

if __name__ == "__main__":
    conn=sqlite3.connect('days/day10/chat.db')
    conn.execute("CREATE TABLE IF NOT EXISTS messages(role TEXT, content TEXT)")
    conn.commit()
    save_message(conn, "user", "Hello")
    save_message(conn, "assistant", "Hi! How can I help?")

    messages = load_messages(conn)
    print(messages)

    conn.close()
