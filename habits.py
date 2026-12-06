"""Habit Tracker — by Shabd Vyas."""
import json, os, sys
from datetime import date

FILE = "habits.json"

def load():
    return json.load(open(FILE)) if os.path.exists(FILE) else {}

def save(data):
    json.dump(data, open(FILE, "w"), indent=2)

if __name__ == "__main__":
    data = load()
    cmd = sys.argv[1] if len(sys.argv) > 1 else "list"
    today = str(date.today())
    if cmd == "done":
        habit = " ".join(sys.argv[2:])
        data.setdefault(habit, [])
        if today not in data[habit]:
            data[habit].append(today)
        save(data)
        print(f"Done! {habit} streak days: {len(data[habit])}")
    else:
        for habit, days in data.items():
            print(f"{habit}: {len(days)} day(s) total")
