
from collections import Counter

text = """Python is great. Python is easy to learn.
Many AI tools use Python because Python is simple."""

words = text.lower().replace(".","").split()



counts = Counter(words)

for rank, (word, count) in enumerate(counts.most_common(5), start=1):
    print(f"{rank}. {word}: {count}")
