# 15-Day Python Plan for AI, ML, GenAI & Agentic AI

Full plan (PDF): [docs/15-day-plan.pdf](docs/15-day-plan.pdf) · Detailed progress notes: [LEARNING_TRACKER.md](LEARNING_TRACKER.md)

**Daily routine (2 hrs):** 30 min learn → 60 min practice → 30 min mini-task + push to Git + 3 lines on what was hard.

**Rules:** type every example yourself · use AI to explain errors, not to write mini-tasks · commit every day · finish an overdue mini-task the next morning before starting a new day · 15-min show-and-tell at the end of each week.

## At a glance

| Day | Topic | Mini-task | Status |
|---|---|---|---|
| 1 | Setup, variables, types, I/O | Token-cost calculator | ✅ Done (3 Dec) |
| 2 | Conditions and loops | Number-guessing game | ✅ Done (3 Dec) |
| 3 | Lists, tuples, sets, dicts | Word-frequency counter | ✅ Done (3–4 Dec) |
| 4 | Strings and files (txt, CSV, JSON) | Chat-log parser | ✅ Done (4, 7 Dec) |
| 5 | Functions and type hints | Text-cleaning module | ✅ Done (7 Dec) |
| 6 | Modules, packages, errors, logging | Robust file loader | ✅ Done (7–9 Dec) |
| 7 | OOP and dataclasses | Message / Conversation classes | ✅ Done (9–11 Dec) |
| 8 | Generators, decorators, context managers | Retry decorator + streaming generator | ✅ Done (11–14 Dec) |
| 9 | Typing deep-dive + Pydantic | Validate LLM JSON output | ✅ Done (14–15 Dec) |
| 10 | HTTP APIs, env vars, first LLM call | CLI chatbot | 🟡 In progress (15–16 Dec), LLM call waiting on API key |
| 11 | Async Python | Parallel API calls | ✅ Done (16–17 Dec) |
| 12 | NumPy | Cosine similarity on embeddings | ✅ Done (18–22 Dec) |
| 13 | Pandas + Matplotlib | Analyse and chart a dataset | ✅ Done (22–24 Dec) |
| 14 | scikit-learn + tool-calling agent | Train a classifier; build a 1-tool agent | ⬜ |
| 15 | Testing, project structure, FastAPI | Capstone: agent behind an API | ⬜ |

Gaps left open in finished days: Jupyter notebooks (Day 1); `*args`/`**kwargs`, docstrings and the mutable-default trap only skimmed (Day 5).

---

## Week 1: Python foundations

### Day 1: Setup and first programs ✅
- [x] Python, VS Code, virtual environment (`uv venv`)
- [x] Variables, `int` `float` `str` `bool` `None`, `print()`, `input()`, f-strings, operators, `type()` and conversion
- [x] Mini-task: token-cost calculator → `days/day01/token_cost.py`
- [x] Git basics: init, add, commit, push, `.gitignore`
- [ ] Jupyter notebooks (running cells, restarting the kernel, when to move code into `.py` files)

### Day 2: Control flow ✅
- [x] `if`/`elif`/`else`, `for` + `range()`, `while`, `break`, `continue`, `match`/`case`, truthy/falsy
- [x] Mini-task: number-guessing game → `days/day02/guess_game.py`

### Day 3: Data structures ✅
- [x] Lists, tuples, sets, dicts, comprehensions, `enumerate()`, `zip()`
- [x] Mutability and copying (`copy()` vs `deepcopy()`)
- [x] `collections`: `Counter`, `defaultdict`, `deque`, `namedtuple`
- [x] Mini-task: word-frequency counter + chat list → `days/day03/`

### Day 4: Strings and files ✅
- [x] String methods, `with open(...)`, `pathlib`, `csv`, `json`
- [x] Mini-task: chat-log parser → `days/day04/chat_parser.py`
- [x] `re` (`search`, `findall`, `sub`, groups)
- [x] `datetime` (`strptime`, `strftime`, `timedelta`, `zoneinfo`)

### Day 5: Functions ✅
- [x] Functions, parameters, `return`, `lambda`, `map`/`filter`, `sorted(key=...)`, type hints
- [x] Recursion over nested data
- [x] Mini-task: text-cleaning module (`clean_text`, `remove_stopwords`, `chunk_text`) → `days/day05/text_utils.py`
- [ ] Revisit: `*args`/`**kwargs`, docstrings, mutable default argument trap (`def f(items=[])`)

### Day 6: Modules, packages and errors ✅
- [x] `import`, your own modules, `if __name__ == "__main__":` → `days/day06/utils.py`, `main.py`
- [x] `try`/`except`/`else`/`finally`, raising errors, custom exceptions
- [x] `logging` to a file instead of `print`
- [x] Mini-task: robust file loader (`.txt`/`.csv`/`.json`, clear errors, logging) → `days/day06/file_loader.py`
- [x] `argparse`: `--path` argument (required, `-h` help, `nargs="+"` for many files)
- [x] Finish the multi-file `--path` loop in `file_loader.py`
- [x] `sys.argv`
- [x] Debugging with VS Code breakpoints and `breakpoint()` / pdb
- [x] `os` and `subprocess`
- [x] `pip` / `uv`, `requirements.txt`
- [x] Handle `KeyError` (practice)

### Day 7: Object-oriented programming ✅
- [x] Classes, `__init__`, `self`, instance vs class attributes, methods
- [x] Inheritance and `super()`, `__str__`/`__repr__`, `@property`, `@dataclass`
- [ ] (skipped) Practice: `BankAccount`; `Shape` → `Circle`, `Rectangle`; convert one class to a dataclass
- [x] Mini-task: `Message(role, content)` + `Conversation` with `add()`, `last(n)`, `to_list()`, `save_json()` (reused on Days 10, 14, 15)
- [x] `Enum` (a `Role` enum), `abc` abstract base classes, `typing.Protocol`

## Week 2: Python for AI work

### Day 8: Generators, decorators, context managers ✅
- [x] `iter`/`next`, generators and `yield`, generator expressions
- [x] Decorators and `functools.wraps`; context managers and `contextlib.contextmanager`
- [x] Practice: timing context manager (REPL) · skipped: big-file reader, `@timer` decorator
- [x] Mini-task: `@retry(times=3, delay=1)` decorator + word-by-word "streaming" generator

### Day 9: Typing and Pydantic ✅
- [x] `list[str]`, `dict[str, int]`, `Optional`, `Union`/`|`, `Literal`, `TypedDict`, `mypy`
- [x] Pydantic `BaseModel`, validation errors, `model_dump()`, `model_validate_json()`
- [x] Practice: a `User` model fed bad data (type-hinting Days 5–7 code skipped)
- [x] Mini-task: validate LLM JSON output with a `TicketSummary` model

### Day 10: APIs and your first LLM call 🟡
- [x] HTTP basics, `requests`/`httpx`, API keys in `.env` with `python-dotenv`
- [ ] One LLM SDK: system prompt, messages, temperature, max tokens (⏳ waiting for an API key)
- [ ] Mini-task: CLI chatbot using `Conversation` (Day 7) + `@retry` (Day 8), exits on `quit` (built with a fake LLM; real call pending API key)
- [x] `sqlite3` (parameterised queries); save chats to SQLite (SQLAlchemy / `pd.read_sql` look not done yet)

### Day 11: Async Python ✅
- [x] `async def`, `await`, `asyncio.run()`, `asyncio.gather()`, `httpx.AsyncClient`, semaphores
- [x] Practice: sequential vs `gather` (fake calls), 5 URLs with `httpx.AsyncClient`
- [x] Mini-task: parallel summariser (5 texts at once, measure the speed-up) — fake LLM, real call pending API key
- [ ] Threads vs processes vs async, the GIL, `concurrent.futures` (not covered yet)

### Day 12: NumPy ✅
- [x] Arrays, `shape`, `dtype`, `reshape`, indexing, vectorised maths, broadcasting (self-studied; quick check passed)
- [x] `np.dot`, `np.linalg.norm`, `np.argsort` (`mean`, `std`, `argmax` not practised separately)
- [x] Mini-task: mini semantic search with `cosine_similarity()` → top-3 results (fake embeddings until an API key is available)

### Day 13: Pandas and Matplotlib ✅
- [x] `Series`, `DataFrame`, `read_csv`, `loc`/`iloc`, filtering, missing values, `groupby`, `merge`, `apply` (self-studied from ChatGPT; not practised hands-on here)
- [x] Line, bar and histogram charts (bar + histogram used in the report)
- [x] Mini-task: data report (clean, 3 insights, 2 charts, save cleaned CSV) — written by mentor on the learner's request

### Day 14: First ML model and first agent ⬜
- [ ] scikit-learn: `train_test_split`, `fit`, `predict`, accuracy, confusion matrix
- [ ] Tool calling: describe a function as a tool (JSON schema via Pydantic), the agent loop
- [ ] Mini-task: classifier on the Day 13 data + one-tool agent (loop capped at 5 steps)

### Day 15: Testing, structure and capstone ⬜
- [ ] `pytest` (tests, `assert`, fixtures); project layout (`src/`, `tests/`, `pyproject.toml`, `.env.example`, `README.md`)
- [ ] FastAPI basics (routes, Pydantic models, `uvicorn`, `/docs`)
- [ ] Capstone: Day 14 agent behind `POST /chat` with logging, retries, 3+ tests, README; demo to the team
