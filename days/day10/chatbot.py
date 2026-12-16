import sqlite3
from days.day10.chat_db import save_message, load_messages
from days.day07.conversation import Conversation, Role
from days.day08.retry import retry

@retry(times=3, delay=0.5)
def ask_llm(messages):
    return f"(fake) I have seen {len(messages)} messages so far"

if __name__ == "__main__":
    print("Chatbot ready. Type 'quit' to exit")
    conn=sqlite3.connect('days/day10/chat.db')
    conn.execute("CREATE TABLE IF NOT EXISTS messages(role TEXT, content TEXT)")
    conn.commit()
    conv = Conversation()
    while True:
        user_input=input("You:")
        if user_input.strip().lower() == "quit":
            print("Bye!")
            break
        save_message(conn, "user", user_input)
        conv.add(Role.USER, user_input)
        reply = ask_llm(conv.to_list())
        print(f"Bot: {reply}")
        save_message(conn, "assistant", reply)
        conv.add(Role.ASSISTANT, reply)
    print(f"Saved messages: {len(load_messages(conn))}")
    conn.close()

    
