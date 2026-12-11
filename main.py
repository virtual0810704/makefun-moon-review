import os

LINE = "Three stars: four billion years pulling your tides, and lately your lights outshine me while one species stares back, taking credit."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
