import json
from collections import Counter
with open("days/day04/chat_log.json") as f:
    messages=json.load(f)
roles = [msg["role"] for msg in messages]

cleaned = []
for msg in messages:
    text = msg["content"].strip()
    if text:
        cleaned.append({"role": msg["role"], "content": text})

with open("days/day04/cleaned_chat.json","w") as fw:
 json.dump(cleaned,fw,indent=2)


print(len(cleaned))
print(cleaned)      

print(Counter(roles))
