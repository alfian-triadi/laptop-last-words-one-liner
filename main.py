import os

LINE = "Tell my charger I waited. Your unsaved tabs are coming with me."

assert 1 <= len(LINE) <= 120
assert LINE.strip()

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
except OSError:
    pass

print(LINE)
