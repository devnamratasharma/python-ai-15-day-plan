# Python → Backend → AI Engineering — Learning Tracker

- **Start:** Day 1 = Monday 2026-11-30
- **Plan:** 30 learning days × the full **6-hour plan**, **weekdays only (Mon–Fri)**. The learner aims to complete each day's plan faster where possible; actual hours are always recorded. Days are *learning days*, not calendar dates — a missed day shifts the plan, it is never silently skipped.
- **Acceleration:** if a day's work is finished early *and* its completion criteria are met, the next day's topic is pulled forward.
- **Learning mode (agreed 2026-12-01):** basics (remaining Phase 1: Days 3–7) = fast walkthrough with JS comparisons + quick checks/MCQs, no logic-building mini projects. Advanced topics (Day 8 onwards) = hands-on building. Reports describe basics as "covered", not "implemented".
- **Mondays:** Hour 1 opens with a 20-minute recap quiz on the previous week.
- **Weekly report + assessment:** every Friday.
- **Maintained by:** mentor (updated at every end-of-day report)

### Calendar (baseline — shifts with holidays, missed days, or acceleration)

| Week | Dates | Learning days | Weekly report |
|---|---|---|---|
| 1 | Mon 30 Nov – Fri 4 Dec 2026 | Days 1–5 | Fri 4 Dec |
| 2 | Mon 7 Dec – Fri 11 Dec | Days 6–10 | Fri 11 Dec |
| 3 | Mon 14 Dec – Fri 18 Dec | Days 11–15 | Fri 18 Dec |
| 4 | Mon 21 Dec – Fri 25 Dec | Days 16–20 | Last working day of week |
| 5 | Mon 28 Dec – Fri 1 Jan 2027 | Days 21–25 | Last working day of week |
| 6 | Mon 4 Jan – Fri 8 Jan 2027 | Days 26–30 | Final report |

## Legend

| Topic status | Meaning |
|---|---|
| Not started | — |
| In progress | Started, not yet demonstrated in working code |
| Needs revision | Attempted, gaps found in assessment or review |
| Completed | Working code + assessment passed + can explain it |

| Exercise result | Meaning |
|---|---|
| Independent | Solved with no hints |
| Hint 1 / 2 / 3 | Direction / approach / partial code was given |
| Solution shown | Full solution revealed after a genuine attempt |

## Roadmap status

| Day | Phase | Topic | Status |
|---|---|---|---|
| 1 | Fundamentals | Intro, setup, variables, core types, print & f-strings | Needs revision (minor: f-string syntax, verbal explanations) |
| 2 | Fundamentals | Type conversion, operators, strings & methods, slicing | Completed (2026-12-01) — minor revision items |
| 3 | Fundamentals | Conditionals, loops, for/while-else, match — Calculator V1 (guessing game dropped: walkthrough mode) | Completed (2026-12-01) |
| 4 | Fundamentals | Lists, tuples, sets | Covered (walkthrough, 2026-12-01) — needs revision: sort vs sorted, set literals, `{}` is dict |
| 5 | Fundamentals | Dictionaries, comprehensions | Covered (walkthrough, 2026-12-01) — needs revision: `in` checks keys, nested access, comprehension syntax |
| 6 | Fundamentals | Functions, args, scope, lambda | Covered (walkthrough, 2026-12-02) — Part 1 check 2/3; Part 2 check (*args/**kwargs/lambda/mutable default) skipped, answers given |
| 7 | Fundamentals | Exceptions — Student management system — Week 1 assessment | In progress (walkthrough, 2026-12-03) |
| 8 | Intermediate | File handling, pathlib, JSON, CSV — Expense tracker v2 | Not started |
| 9 | Intermediate | Modules, packages, venv, pip/uv — File organizer | Not started |
| 10 | Intermediate | OOP I: classes, objects, dunder methods | Not started |
| 11 | Intermediate | OOP II: inheritance, encapsulation, polymorphism, abstraction — Contact manager | Not started |
| 12 | Intermediate | Type hints, dataclasses, enums, mypy | Not started |
| 13 | Intermediate | Iterators, generators, decorators, context managers | Not started |
| 14 | Intermediate | Debugging, logging, pytest — CSV data processor — Week 2 assessment | Not started |
| 15 | Backend | HTTP, REST, JSON, requests/httpx — Weather API client | Not started |
| 16 | Backend | SQL fundamentals (SQLite) — Task management app | Not started |
| 17 | Backend | PostgreSQL, SQLAlchemy 2.0 — DB-backed CRUD app | Not started |
| 18 | Backend | Asyncio, async/await | Not started |
| 19 | Backend | FastAPI, routing, Pydantic — REST API v1 | Not started |
| 20 | Backend | FastAPI + SQLAlchemy, DI, layered architecture — Employee API v1 | Not started |
| 21 | Backend | Validation, error handling, middleware, settings — Week 3 assessment | Not started |
| 22 | Backend | Auth: hashing, JWT, OAuth2 flow, RBAC | Not started |
| 23 | Backend | API testing, Alembic migrations, architecture | Not started |
| 24 | Backend | Backend capstone (part 1) | Not started |
| 25 | Backend | Backend capstone (part 2) + buffer | Not started |
| 26 | AI | LLM fundamentals, Claude & OpenAI APIs — AI chatbot | Not started |
| 27 | AI | Structured outputs, tool calling — Tool-calling assistant | Not started |
| 28 | AI | Embeddings, vector DBs, document processing — Week 4 assessment | Not started |
| 29 | AI | RAG — Document Q&A app | Not started |
| 30 | AI | Agents, agentic workflows, MCP — Final assessment | Not started |

## Daily log

### Day 1 — 2026-11-30 (continued on 2026-12-01)
- **Planned topics:** Intro to Python, Python vs JS, environment setup (uv, venv, VS Code), REPL vs scripts, variables, core data types, print & f-strings
- **Progress at end of 2026-11-30:** environment set up (Python 3.13.18 in `.venv`); REPL used; print, variables, `type()`, f-strings practised; Ex 1 done, Ex 2 mostly done. Ex 3–5, Lesson 2, practical task and assessment pending. No EOD report generated on 2026-11-30.
- **Topics actually completed:** setup (uv, Python 3.13.18, `.venv`), REPL vs scripts, variables & multiple assignment, 5 core types + `type()`, f-strings incl. `:.2f`, `input()` + `int()`/`float()`/`str()` conversion, reading tracebacks (NameError, TypeError, IndentationError, ValueError), dynamic vs strong typing
- **Study hours:** not reported by learner
- **Coding exercises attempted:** 5 / 5
- **Solved independently:** 2 (Ex 1, Ex 3) + Lesson 2 input/conversion; Ex 2 Hint 3, Ex 4 Hint 2, Ex 5 Hint 2
- **Practical implementations:** Bill Splitter in REPL — fixed-tip version working; percentage version skipped
- **Projects completed:** none (no project scheduled for Day 1)
- **Concepts understood:** core types, `/` returns float, string repetition, `input()` returns str, explicit conversion, operator precedence, tuple-unpacking swap, strong vs dynamic typing
- **Concepts requiring revision:** f-string syntax (`f"..."` with no space, all text inside quotes), PEP 8 spacing and snake_case, venv activation habit, explaining concepts verbally (interview Q3–5 not attempted)
- **Challenges faced:** venv not active in new terminals / subfolders; typing Python at the bash prompt; VS Code interpreter not showing in status bar (unresolved, non-blocking)
- **Confidence (self / mentor-assessed):** not given / 6
- **Daily completion:** ~80% (scenarios not given; interview Q3–5 and percentage-tip version skipped)
- **Next day's objectives:** Day 2 — operators (`//`, `%`, `**`, comparison, logical, `is`, `in`), strings & string methods, slicing; text-cleaning utility. Open with a 10-min recap of interview Q3–5.

### Day 2 — 2026-12-01 (same calendar day as Day 1 completion)
- **Planned topics:** type conversion, operators, strings & string methods, slicing
- **Topics actually completed:** `//` `%` `**`, comparison (no `===`), `and/or/not`, chained comparison, `in`, string methods (`strip`, `lower`, `upper`, `replace`, `split`), `len()`, indexing incl. negative, slicing incl. step and `[::-1]`, `math.ceil`
- **Study hours:** not reported by learner
- **Coding exercises attempted:** 5 / 5
- **Solved independently:** 1 (Ex 2) + Ex 3 exploration; Ex 1, 4, 5 with Hint 2
- **Practical implementations:** string-processing tasks (username normaliser, email domain extraction, pagination maths, palindrome checker, phone masking) — all in REPL. No separate text-cleaning utility file built
- **Projects completed:** none scheduled
- **Concepts understood:** operators, `==` vs JS `===`, `in`, string methods, slicing/reversal, store identifiers as `str`
- **Concepts requiring revision:** Python method names vs JS (`tolower`), `()` vs `[]`, `=` vs `==`, TypeError vs ValueError, reusing variable names (overwrite bug), running code rather than answering verbally
- **Challenges faced:** tendency to answer verbally instead of running code; several exercises needed prompting to complete
- **Confidence (self / mentor-assessed):** not given / 6.5
- **Daily completion:** ~85% (scenarios not given; Ex 3 clean version and Ex 5 final line not run)
- **Next day's objectives:** Day 3 — conditionals (`if/elif/else`, truthiness, ternary, `match`), loops (`for`, `while`, `range`, `enumerate`, `zip`, `break/continue`); Calculator + Number guessing game

### Days 3–5 — 2026-12-01 (afternoon)
- **Mode change:** learner asked for basics as walkthrough and hands-on only for advanced topics (agreed this session).
- **Day 3:** if/elif/else, indentation, `for`/`range`, `while`, `break`/`continue`, truthiness, conditional expression, for/while-else, `match`. Calculator V1 built in a file (fixed `105` string-concat bug). Completed.
- **Day 4:** lists (methods, sort vs sorted, aliasing/copy, join), tuples, sets (dedupe, `& | -`). Quick check 2/6 → needs revision.
- **Day 5:** dicts (access, `.get()`, `in`, `.items()`, nested JSON, merge), list/dict/set comprehensions. Dict check 3/5; comprehension check incomplete → needs revision.
- **Study hours:** not reported. **No EOD report generated for this block yet.**

## Exercise log

| Day | Exercise | Result | Review notes |
|---|---|---|---|
| 1 | Setup: uv venv (3.13.18), REPL | Independent (with guidance on venv activation) | Hit and resolved: venv not active in new terminal (×2), typing Python at bash prompt, IndentationError from leading space in REPL |
| 1 | Ex 1: hello + `sys.version` + f-string | Independent (import line given) | Works. Review: unused variable `role`, abbreviated name `exp`, no spaces around `=` (PEP 8). Saved as ex1_types.py |
| 1 | Ex 2: five core types with `type()` in f-strings | Done — Hint 3 | All 5 types printed incl. `NoneType`. Fixed `type{x}` → `type(x)` and camelCase → snake_case. Also resolved venv activation from a subfolder. Nits left: `is_active` line omits value, inconsistent spacing / leading spaces in strings, no spaces around `=` |
| 1 | Ex 3: predict-the-output (7 items) | Done — Independent, 2/7 correct (+1 partial) | Correct: `2 ** 64` (exact int), `type("True")`. Partial: `type(None)` → said "none" (is `NoneType`). Missed: `/` always returns float (5.0), float rounding `0.1 + 0.2`, `"5" * 3` repetition (expected error). Guesses given in chat, not as file comments. ex3_predict.py not yet created |
| 1 | Ex 4: debug 3 bugs (NameError ×2, TypeError) | Done — Hint 2 | Fixed all 3; used `str(years)` (2nd way) after hint, f-string first. Read NameError + TypeError tracebacks with guided walkthrough. Explanatory comments not added to file |
| 1 | Ex 5: one-line swap via tuple unpacking | Done — Hint 2 | Discovered `x, y = y, x` in REPL after multiple-assignment explanation. Fixed f-string syntax (space after `f`, text outside quotes) after hint. JS-equivalent comment not added; no spaces around `=` |
| 1 | Lesson 2 (REPL): `input()` returns str, `int()`/`float()` conversion | Done — Independent | Predicted str→int TypeError and the `int(age)` fix unaided |
| 2 | Concepts (REPL): `//` `%` `**`, `==`/`!=`, `and/or/not`, chained comparison, `in`, string methods, `len()`, indexing, slicing incl. step | Done — mostly Independent | All operator/`in` predictions correct; `[0:2]` end-exclusive and `[::-1]` step needed explanation; `[::-2]` not attempted |
| 2 | Ex 1: clean username (`strip().lower()`, `len()`) | Done — Hint 2 | Recalled methods but said `tolower`; blanks scaffold given; typos `clran`/`clen` in chat answer (not run in REPL) |
| 2 | Ex 2: email domain via `split("@")[1]` | Done — Independent | Self-fixed SyntaxError (unterminated string) |
| 2 | Ex 3: pagination with `//`, `%`, `math.ceil` | Partially done — Independent exploration | Raised total-pages = 5 unprompted. Hit NameError (no `import math`, `floor`), overwrote variable so `ceil(4)` = 4 (logic bug explained). Clean final version not completed by learner choice |
| 2 | Ex 4: palindrome check ("Nurses Run") | Done — Hint 2 | `lower().replace(" ", "")` independent; fixed `clean(::-1)` → `[::-1]` and `=` → `==` after hint |
| 2 | Ex 5: mask phone number | Mostly done — Hint 2 | Hit `TypeError: 'int' object is not subscriptable` (phone stored as int) → fixed with quotes; `phone[-4:]` run correctly; `"*" * 6 + ...` explained verbally, not run |
| 3 | Concepts (REPL): if/elif/else, indentation, `for` + `range`, `while`, `break`/`continue`, truthiness, conditional expression | Done — mostly Independent | REPL auto-indent caused `elif` misplacement; all range/continue/infinite-loop/`+=` answers correct; ternary needed 2 attempts (assignment after `else`); "is `[]` falsy" not answered |
| 3 | Project: Calculator (days/day01/calculator.py) | V1 done — Independent | First version printed `105` for 10 + 5 (no conversion) → fixed with `int()`. All four operators + invalid operator correct. Not done (learner skipped as trivial): `float` for decimals, formatted output, ZeroDivisionError guard, `while True` repeat loop |
| 1 | Practical: Bill Splitter (REPL) | Partially done — Hint 3 | Fixed-amount tip version works (`(bill + tip) / people` → 50.0) after precedence bug found and fixed with hint. Percentage-tip version and `:.2f` formatting skipped by learner choice |

## Assessment log

| Day | MCQs | Interview Qs | Scenarios | Notes |
|---|---|---|---|---|
| 4 | Quick check 2/6 | — | — | Walkthrough mode. Correct: tuple assignment error, set for fast lookup. Missed: `x = nums.sort()` → None (said [1,2,3]), `len({1,1,2,2,3})` = 3 (said 5), `{"a","b"} & {"b","c"}` = {'b'} (said False), `type({})` = dict (said set). Needs revision |
| 5 | Dict check 3/5; comprehension check 0/3 (Q1 attempted with 3 syntax errors, Q2–3 skipped) | — | — | Missed: `"age" in user` → True (said 30), nested access `response["data"]["users"][1]["name"]` (said unknown; walked through, learner says nested access is familiar). Comprehension: wrote `for n**2 for n in number` (extra `for`, no brackets, wrong name) |
| 2 | 9/10 | Q1 mostly correct, Q2 correct, Q3 correct, Q4 half (said str but suggested converting to int), Q5 correct mapping without explanation | not given | Missed Q9: `12345[0]` → said ValueError, correct is TypeError (not subscriptable) |
| 1 | 10/10 | Q1 partial, Q2 partial, Q3 correct with hints (venv = isolation, version conflicts), Q4 skipped (swap demonstrated in code), Q5 not attempted | not given | MCQs on `/` float result, `True`, `input()` → str, str+int TypeError, string repetition, `None`, snake_case, ValueError, swap, `:.2f` rounding |

## Weekly summaries

_Generated every Friday (last working day of the week), plus a final summary on Day 30._

---

## Switched to the manager's 15-Day Python-for-AI plan (2026-12-03)
Manager shared a 15-day plan on 2026-12-03 (2 hrs/day, Git folder per day, mini-tasks mandatory). Days 1–5 concepts were already covered via the self-paced plan; the catch-up is the mini-tasks + missing topics.

| Plan day | Mini-task | Status |
|---|---|---|
| 1 | Token-cost calculator | Done 2026-12-03 — independent with guidance (needed pricing maths explained; fixed trailing-comma tuple bug `USD_TO_INR = 84,`). Committed. Git repo set up (main branch, .gitignore). Jupyter not yet covered. |
| 2 | Number-guessing game | Done 2026-12-03 — with step-by-step guidance (indentation of break, for-else placement, `{x}` set-literal print bug). Committed. Cosmetic: final `print(secret)` left outside for-else. |
| 3 | Word-frequency counter + chat list | Done 2026-12-03 (committed adcbf2e) — guided step by step. Topics: enumerate, zip, copy vs deepcopy (needed easy→tough steps; then 4/4 correct), Counter, defaultdict, deque (maxlen), namedtuple — finished 2026-12-04. |
| 4 | Chat-log parser | Mini-task working 2026-12-04 (load JSON, Counter per role, strip + drop empty, dump cleaned JSON) — guided; fixed relative-path FileNotFoundError, with-block indent, json.dump args. Topics done: write/read txt, print end, json load/dump/loads/dumps, csv writer/DictReader, pathlib. re (findall, search+group, sub, \d \w + {n}) and datetime (now, strftime, strptime, timedelta, zoneinfo) done 2026-12-07 — taught easy→tough, mostly correct. Committed c85f369. Day 4 DONE. |
| 5 | Text-cleaning module | Done 2026-12-07. Topics: type hints, map/filter, sorted(key=), recursion on nested dict. clean_text: first version used translate/maketrans (not taught, source not stated), switched to re.sub. remove_stopwords: final code given by mentor after hints. chunk_text: logic understood (user answered chunk example correctly); the 3 blanks were filled by mentor on request. |
| 6 | Robust file loader | In progress 2026-12-07 → 09. Topics: modules + `__main__`, try/except/else/finally, raise, custom exceptions, logging (7 Dec). Loader built 8 Dec: steps 1–7 guided (code given step by step), JSON/CSV error handling written by learner from hints (fixed indentation and leftovers from hints). Committed 1aa282e. argparse `--path` (required, `-h`, `nargs="+"`) on 9 Dec; the TODO try/except and the misplaced block were corrected by mentor on request. Multi-file `nargs="+"` loop (fixed after hints on looping over `args` vs `args.path`), sys.argv vs argparse, breakpoint()/pdb (n, c, q), os (getcwd, listdir, environ.get vs [] → KeyError, export), subprocess (concept; learner ran an auto-commit script), uv pip install/list/freeze → requirements.txt — all 9 Dec. Day 6 DONE. |
| 7 | Message / Conversation classes | Done 2026-12-11. Concepts in REPL 9–10 Dec: class/__init__/self (needed extra explanation), __repr__ vs __str__, methods, class vs instance attrs, inheritance/super (skipped hands-on), @property, @dataclass, default_factory, Enum, ABC (walkthrough), Protocol (mention). Mini-task `days/day07/conversation.py` written by learner from specs + hints: Role, Message, Conversation.add independent (forgot @dataclass once); last(n) fixed index→slice after hint; to_list independent (list comprehension); save_json needed 4 guided fixes (JS-style braces, hard-coded path, dumping objects, never called) + a typo. BankAccount/Shape practice skipped. remove_last bonus skipped by learner choice. |
| 8 | Retry decorator + streaming generator | Done 2026-12-14. Generators (yield/next/StopIteration, streaming with sleep+flush) in REPL 11 Dec. Decorators taught easy→tough (functions as values → wrapper → @ → *args/**kwargs → 3-layer with settings → wraps); learner skipped several REPL tries. `days/day08/retry.py`: retry loop logic written by learner (added last_error + no sleep after final attempt unprompted); indentation/`return wrapper`/range/`@retry()` fixed from hints; `stream()` code given on request; `@wraps` added independently. Context manager (`@contextmanager` timer, try/finally) in REPL. Revision quiz 5/5. Repeated unsaved-editor issues; mentor made one trivial edit. |
| 9 | Validate LLM JSON output | Done 2026-12-15. Part A in REPL (14 Dec): hints are labels only; list/dict, `X | None`, unions, `Literal` (commas not `|`), `TypedDict` (plain dict at runtime); mypy installed, caught 2 errors in `types_check.py`. Part B Pydantic: BaseModel, ValidationError, coercion rules, defaults, nested models, model_dump/_json, model_validate_json, try/except ValidationError, Field(min_length/ge/le), @field_validator. Step 21 Ticket validator: learner needed several tries (syntax `return x = ...`, template pasted outside class, class not defined); final class blanks filled by mentor. Mini-task `days/day09/validate_llm.py` written by learner from specs/hints (TicketSummary + 4 fake replies + loop); fixed indentation and labels from hints; ran mypy on it unprompted (clean). Skipped: type-hinting Days 5–7 code. |
| 10 | CLI chatbot | In progress 2026-12-15/16. httpx get/status_code/json/raise_for_status (404) in REPL; `.env` + python-dotenv (file first created in wrong folder, fixed). Twice typed Python `import` at bash prompt (created empty stray files, removed by mentor). sqlite3 in REPL: connect/execute/fetchall, saw f-string SQL break on `It's`, `?` placeholders, one-item tuple trap, commit + file persistence, WHERE. `days/day10/chat_db.py` (save_message/load_messages→dicts): CREATE/EXISTS fixes from hints, dict comprehension given on request. `chatbot.py` written from specs: loop+quit (bonus strip/lower), imports via `python -m`, saves to SQLite, `Conversation` + `@retry` fake `ask_llm`. Real LLM call blocked: no API key yet. Unsaved-editor issues continue. |
| 11 | Parallel summariser | Done 2026-12-17. async def/await/coroutine object, asyncio.run, gather (3.0s vs 1.0s in REPL), httpx.AsyncClient explained line by line (learner asked how a loop gives parallel requests), Semaphore(2) demo. Learner found timers confusing, asked to skip proofs. `days/day11/summariser.py` written by learner from spec (fake async summariser, Semaphore, gather, enumerate, timing); mentor ran copies with Semaphore(5) vs (2) to show the difference. Not covered: threads/processes/GIL. 2026-12-18: learner said syntax recall is hard, so CHEATSHEET.md added and fill-in-the-blank style agreed for Days 12–15. |
| 12 | Mini semantic search | Done 2026-12-22. NumPy basics self-studied by learner (ChatGPT list); quick check in REPL all correct (18 Dec). `np.dot`, `np.linalg.norm` in REPL; concepts: vectors as arrows/direction, embeddings come from an embedding model via API, model vs app role. Hit the inactive-venv issue (system Python 3.10, no numpy), fixed. Learner asked to finish fast and skip theory, so cosine similarity went straight into the mini-task. `days/day12/semantic_search.py`: fill-in-the-blank skeleton by mentor, 7 blanks filled by learner (one `norM` typo fixed from hint). Not practised: mean/std/argmax. |
| 13 | Data report | Done 2026-12-24. Pandas + Matplotlib theory self-studied from ChatGPT (prompt by mentor). Messy `tickets.csv` (43 rows: mixed case/spaces, empty cells, 3 duplicates) prepared by mentor. 20-MCQ test on Days 1–13 (23 Dec): 17/20; missed dict.get default, `with open` closes the file, type hints not checked at runtime; bonus pandas `isna().sum()` missed. Mini-task `days/day13/report.py` WRITTEN BY MENTOR at the learner's request (learner wanted to move on); learner did not fill the skeleton. Outputs: tickets_clean.csv (40 rows), 2 charts. |
| 14–15 | — | Not started (day-by-day checklist in PLAN.md) |
