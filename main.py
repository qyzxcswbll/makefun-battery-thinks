import os

line = "Three percent left, and you spent me on 214 unread tabs, a flashlight in daylight, and filming your lunch like it owed you money."

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
except OSError:
    pass

print(line)
