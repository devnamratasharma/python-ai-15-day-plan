chat = [
    {"role": "user", "content": "Hi, what is Python?"},
    {"role": "assistant", "content": "Python is a programming language."},
    {"role": "user", "content": "Is it good for AI?"},
    {"role": "assistant", "content": "Yes, most AI tools use Python."},
]

for msg in chat:
    print(f"{msg['role'].upper()}: {msg['content']}")
   