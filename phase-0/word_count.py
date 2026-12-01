import re
from collections import Counter

with open("sample.txt", encoding="utf-8") as f:
    text = f.read().lower()

words = re.findall(r"[a-z']+", text)
counts = Counter(words)

print(f"Total words: {len(words)}")
print(f"Unique words: {len(counts)}")
print("\nTop 10:")
for word, n in counts.most_common(10):
    print(f"{word:<15}{n}")