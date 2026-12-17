import json
from pathlib import Path

DB = Path.home() / ".pydo.json"


def load():
    return json.loads(DB.read_text()) if DB.exists() else []


def save(items):
    DB.write_text(json.dumps(items, indent=2))


def add(task):
    items = load()
    items.append({"task": task, "done": False})
    save(items)
    return len(items)


def complete(i):
    items = load()
    items[i]["done"] = True
    save(items)
