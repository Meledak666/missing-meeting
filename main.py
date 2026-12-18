import os

os.makedirs("/output", exist_ok=True)
line = "Sorry, I rehearsed this apology in the shower at 8:40 and somehow forgot the 9:00 meeting it was for."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
