# Day 1 — Lesson 1: Python Basics

> Tip: press `Ctrl+Shift+V` in VS Code to view this file as a formatted page.
> Try every example yourself in the REPL (`python` in the terminal → `>>>` prompt).

---

## 1. Why Python

Python is an **interpreted, dynamically typed, general-purpose language** designed so code reads almost like English. No braces, no semicolons — **indentation is part of the syntax**.

Used for: backend APIs (FastAPI, Django), automation, data engineering, and **AI/ML** — the OpenAI and Anthropic SDKs, PyTorch and Hugging Face are all Python-first. That is why it matters for your AI-engineer goal.

---

## 2. Python vs JavaScript — what changes

| Concept | JavaScript / TypeScript | Python |
|---|---|---|
| Blocks | `{ }` | **Indentation** (4 spaces) — wrong indentation is an error |
| Variables | `let` / `const` / `var` | just `name = value` — no keyword |
| Constants | `const MAX = 3` | `MAX = 3` (UPPER_CASE is only a convention) |
| Naming | `camelCase` | `snake_case` (variables, functions), `PascalCase` (classes) |
| "No value" | `null` **and** `undefined` | only **`None`** |
| Booleans | `true` / `false` | **`True` / `False`** (capital letter) |
| Typing | dynamic + **weak**: `"5" + 3 → "53"` | dynamic + **strong**: `"5" + 3 → TypeError` |
| Numbers | one `number` type (+ `BigInt`) | separate `int` (unlimited size) and `float` |
| Comments | `//` | `#` |
| Output | `console.log()` | `print()` |
| Template strings | `` `Hi ${name}` `` | `f"Hi {name}"` |
| Run a file | `node app.js` | `python app.py` |
| Increment | `count++` | `count += 1` (there is **no** `++`) |

**The biggest mindset shift is strong typing:** Python never silently converts types for you.

---

## 3. Variables

A variable is a **name attached to a value**. No declaration keyword.

```python
# Python                          // JavaScript
service_name = "orders-api"       // let serviceName = "orders-api";
MAX_RETRIES = 3                   // const MAX_RETRIES = 3;
host, port = "localhost", 8000    // const [host, port] = ["localhost", 8000];
retries = attempts = 0            // let retries = 0, attempts = 0;
```

Rules:
- `snake_case`, case-sensitive (`name` and `Name` are different), cannot start with a digit.
- A name *can* be re-pointed to a value of another type — allowed, but bad practice.
- Using a name that was never assigned → `NameError` (Python has no `undefined`).

---

## 4. The five core data types

| Type | Examples | JS equivalent | Note |
|---|---|---|---|
| `int` | `42`, `-7`, `1_000_000` | `number` | **Unlimited size** — `2 ** 100` is exact. (`**` means "to the power of".) |
| `float` | `3.14`, `2.5e3` | `number` | Same 64-bit float as JS, same rounding quirks |
| `str` | `"hi"`, `'hi'`, `"""multi-line"""` | `string` | Single or double quotes — both fine |
| `bool` | `True`, `False` | `boolean` | Capitalised |
| `NoneType` | `None` | `null` / `undefined` | The one and only "no value" |

Check a type with `type()` — similar to JS `typeof`:

```python
>>> type(42)
<class 'int'>
>>> type("42")
<class 'str'>
>>> "Age: " + 30
TypeError: can only concatenate str (not "int") to str
```

JavaScript would happily give `"Age: 30"`. Python refuses — **explicit is better than implicit**.

---

## 5. `print()` and f-strings

f-strings are Python's template literals: put `f` before the quote and use `{ }`.

```python
name = "Asha"
years = 12

print(f"{name} has {years} years of experience")   # JS: `${name} has ${years} ...`
print(f"That is {years * 12} months")              # any expression works inside { }
print(f"{years=}")                                 # debug shortcut → years=12
print("Name:", name, "| Years:", years)            # print() puts spaces between arguments
print("=" * 30)                                    # repeats the string 30 times
```

### Real-world example — a service start-up log

```python
SERVICE_NAME = "orders-api"
port = 8000
debug = True
timeout_seconds = 2.5
db_url = None                       # not configured yet

print(f"Starting {SERVICE_NAME} on port {port}")
print(f"debug={debug}, timeout={timeout_seconds}s")
print(f"Database configured: {db_url is not None}")   # compare with None using `is`, not ==
```

---

## 6. Exercises

Create each file in `days/day01/`, write the code **yourself**, then run it from bash (`$` prompt):

```bash
python days/day01/ex1_hello.py
```

Stuck? Ask your mentor for a **hint**, not the answer.

### Ex 1 — `ex1_hello.py` (setup check)
1. Print `Hello, Python!`
2. Print the Python version your script runs on. Find how in the docs for the `sys` module (one `import` line + one `print`). Expected: 3.13.x.

### Ex 2 — `ex2_types.py`
Create one variable of **each** of the 5 core types with realistic names (e.g., fields of a user profile). Print each on its own line with an f-string in this format:

```
is_active = True -> <class 'bool'>
```

### Ex 3 — `ex3_predict.py` (predict, then run)
Copy these lines. **Before running**, write your prediction as a comment next to each line. Then run it, mark each ✔ or ✘, and for every ✘ add a one-line comment explaining why.

```python
print(10 / 2)
print(type(10 / 2))
print(2 ** 64)
print(0.1 + 0.2)
print("5" * 3)
print(type("True"))
print(type(None))
```

### Ex 4 — `ex4_debug.py` (read the error messages)
This code has **3 bugs**. Python stops at the first error, so fix them one at a time.
- Above each fix, write a comment: the error type you got (`NameError`, `TypeError`, ...) and what it means in your own words.
- Fix the string-joining bug in **two different ways** (keep one, leave the other as a comment).

```python
role = "Senior Frontend Developer"
years = 12
is_learning = true
print("Role: " + role + ", Experience: " + years + " years")
print(f"Currently learning Python: {is_Learning}")
```

### Ex 5 — `ex5_swap.py`
Start with:

```python
a = "frontend"
b = "backend"
```

Swap their values **in one line, without a third variable**. Print both values before and after the swap using f-strings. Add a comment showing the JavaScript equivalent.

---

When all five are done, tell your mentor: **"Lesson 1 done"**.
