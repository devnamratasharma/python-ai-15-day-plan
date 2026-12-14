import random
import time
from functools import wraps

def retry(times=3, delay=1):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):

            last_error = None

            for attempt in range(1, times+1):
                    try:
                        result = func(*args, **kwargs)
                        return result

                    except Exception as e:
                        last_error = e
                        print(f"Attempt {attempt} failed: {e}")

                    if attempt < times:
                        time.sleep(delay)

            raise last_error

        return wrapper
    return decorator



@retry(times=5, delay=0.5)
def call_llm(prompt):
    if random.random() < 0.7:          # fails 70% of the time
        raise ConnectionError("API timeout")
    return f"Reply to: {prompt}"

def stream(text, delay=0.2):
    for word in text.split():
        time.sleep(delay)
        yield word

if __name__ == "__main__":
    reply = call_llm("Hello")
    for w in stream(reply):
        print(w, end=" ", flush=True)
    print()
    print(call_llm.__name__)
