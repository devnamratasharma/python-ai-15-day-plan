# Python Cheat Sheet (Days 1–11)

Core syntax with the JS/TS equivalent. Keep it open while coding.

---

## 1. Basics

```python
name = "Ravi"                 # let name = "Ravi"
age = 25
price = 9.99
active = True                 # true  (capital T)
nothing = None                # null

print(f"{name} is {age}")     # `${name} is ${age}`
print(f"{price:.2f}")         # price.toFixed(2)
text = input("Your name: ")   # always returns a str
age = int("25")               # Number("25")
type(age)                     # typeof age
```

Comments: `# like this` · No semicolons · **Indentation (4 spaces) replaces `{ }`**

---

## 2. If / loops

```python
if age >= 18:                 # no ( ) needed, ends with :
    print("adult")
elif age >= 13:               # else if
    print("teen")
else:
    print("child")

and / or / not                # && / || / !
x == y, x != y                # === / !==

for i in range(5):            # 0..4      for (let i=0;i<5;i++)
for i in range(1, 6):         # 1..5
for item in items:            # for (const item of items)
for i, item in enumerate(items, start=1):   # index + value

while True:
    if done:
        break                 # stop the loop
    continue                  # skip to next round
```

---

## 3. Strings

```python
s = "  Hello World  "
s.strip()          # trim()
s.lower()          # toLowerCase()
s.upper()
s.split()          # split by spaces → list
s.replace("a", "b")
" ".join(words)    # words.join(" ")
"lo" in s          # s.includes("lo")
s[0], s[-1]        # first, last char
s[:5]              # first 5 chars   (slice)
len(s)             # s.length
```

---

## 4. List (= JS array)

```python
nums = [3, 1, 2]
nums.append(4)          # push
nums.pop()              # pop (removes last)
nums[0], nums[-1]       # first, last
nums[-2:]               # last 2 items
len(nums)
sorted(nums)            # new sorted list
3 in nums               # includes

# list comprehension  =  map / filter
squares = [n * n for n in nums]              # nums.map(n => n*n)
evens   = [n for n in nums if n % 2 == 0]    # nums.filter(...)
```

**Tuple** = list that can't change: `point = (1, 2)` · one item needs a comma: `("user",)`
**Set** = unique values: `{1, 2, 3}`

---

## 5. Dict (= JS object)

```python
user = {"name": "Ravi", "age": 25}
user["name"]                  # brackets, NOT user.name
user.get("email", "none")     # safe read with default
user["email"] = "r@x.com"     # add / update
"name" in user                # key exists?

for key, value in user.items():
    print(key, value)

# dict comprehension
{k: v for k, v in user.items()}
[{"role": r, "content": c} for r, c in rows]   # list of dicts from tuples
```

---

## 6. Functions

```python
def add(a: int, b: int = 0) -> int:     # b has a default
    return a + b

add(2, 3)
add(a=2, b=3)                 # keyword arguments

def log(*args, **kwargs):     # any args  (...args)
    print(args, kwargs)

square = lambda x: x * x      # const square = x => x*x
```

---

## 7. Errors

```python
try:
    num = int(text)
except ValueError as e:              # catch (e)
    print(f"Bad number: {e}")
except (FileNotFoundError, KeyError):
    print("missing")
finally:
    print("always runs")

raise ValueError("message")          # throw new Error("message")
```

---

## 8. Files, JSON, CSV

```python
with open("notes.txt", "w") as f:    # "r" read, "w" write, "a" append
    f.write("hello")                 # file closes automatically

from pathlib import Path
Path("notes.txt").read_text()
Path("notes.txt").exists()

import json
data = json.loads(text)              # JSON.parse
text = json.dumps(data, indent=2)    # JSON.stringify
json.dump(data, f, indent=2)         # write to an open file

import csv
rows = list(csv.DictReader(f))       # list of dicts
```

---

## 9. Modules

```python
import os
from utils import clean_text         # import { cleanText } from "./utils"
from days.day10.chat_db import save_message

if __name__ == "__main__":           # runs only when this file is run directly
    main()
```

Run a file that imports from `days.`: `python -m days.day10.chatbot` (dots, no `.py`)

---

## 10. Classes

```python
class Message:
    def __init__(self, role, content):    # constructor
        self.role = role                  # this.role = role
        self.content = content

    def word_count(self):                 # every method takes self
        return len(self.content.split())

m = Message("user", "Hi")                 # no `new`

from dataclasses import dataclass, field

@dataclass                                # auto __init__ + nice print
class Conversation:
    messages: list = field(default_factory=list)   # new list per object

from enum import Enum
class Role(Enum):
    USER = "user"
Role.USER.value                            # "user"
```

---

## 11. Type hints (labels only, not checked at runtime)

```python
age: int = 25
names: list[str] = []
scores: dict[str, int] = {}
phone: str | None = None                  # string | null
from typing import Literal
status: Literal["open", "closed"]         # commas, not |
```

Check them before running: `mypy file.py`

---

## 12. Pydantic (= Zod: checks real data at runtime)

```python
from pydantic import BaseModel, Field, field_validator, ValidationError

class Ticket(BaseModel):
    title: str = Field(min_length=3)
    confidence: float = Field(ge=0, le=1)     # ge >=, le <=
    priority: str

    @field_validator("priority")
    @classmethod
    def check_priority(cls, value):
        value = value.lower()                 # 1. clean
        if value not in ["low", "medium", "high"]:
            raise ValueError("bad priority")  # 2. check
        return value                          # 3. return

t = Ticket.model_validate_json(llm_text)      # JSON text → checked model
t.model_dump()                                # → dict
t.model_dump_json()                           # → JSON text

try:
    Ticket.model_validate_json(bad_text)
except ValidationError as e:
    print(e)
```

---

## 13. Generators, decorators, context managers

```python
def stream(text):                 # generator: gives one item at a time
    for word in text.split():
        yield word
for w in stream("a b c"):
    print(w, end=" ", flush=True)

from functools import wraps
def retry(times=3):               # decorator with settings (3 layers)
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # before
            result = func(*args, **kwargs)
            # after
            return result
        return wrapper
    return decorator

@retry(times=5)                   # note the ()
def call_llm(prompt): ...

from contextlib import contextmanager
@contextmanager
def timer():
    start = time.time()
    try:
        yield                     # the with-block runs here
    finally:
        print(time.time() - start)
```

---

## 14. HTTP, .env, SQLite

```python
import httpx
res = httpx.get(url)              # fetch(url)
res.status_code                   # res.status
res.json()                        # → dict
res.raise_for_status()            # throw on 4xx / 5xx

from dotenv import load_dotenv
load_dotenv()                                 # reads .env
key = os.environ.get("API_KEY")               # process.env.API_KEY

import sqlite3
conn = sqlite3.connect("chat.db")
conn.execute("CREATE TABLE IF NOT EXISTS messages (role TEXT, content TEXT)")
conn.execute("INSERT INTO messages VALUES (?, ?)", (role, content))   # always ?
conn.commit()                                 # save!
rows = conn.execute("SELECT * FROM messages WHERE role = ?", ("user",)).fetchall()
conn.close()
```

---

## 15. Async (= JS async/await)

```python
import asyncio

async def fetch_one(client, n):               # async function
    res = await client.get(url)               # await
    return res.json()

async def main():
    sem = asyncio.Semaphore(2)                # max 2 at a time
    async with httpx.AsyncClient() as client:
        results = await asyncio.gather(*(fetch_one(client, n) for n in range(5)))
                                              # Promise.all([...])

asyncio.run(main())                           # start async code (once, at the top)
```

Inside a semaphore-limited task: `async with sem:`

---

## Terminal vs REPL

| Prompt | Type here |
|---|---|
| `$` | `python`, `git`, `uv pip install ...`, `mypy`, `mkdir` |
| `>>>` | Python code: `import`, `print(...)`, `def ...` |

Leave the REPL: `exit()` (everything typed there is forgotten).
