import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(BASE_DIR, "tasks.json")

def load_tasks():
    if os.path.exists(FILE):
        try:
            with open(FILE, "r", encoding="utf-8") as f:
              data = json.load(f)
              if isinstance(data, list):
                  return data
        except (json.JSONDecodeError, ValueError):
            pass
    return [{"task": "Առաջին խնդիր", "done": False}]          

def save_tasks():
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)


tasks = load_tasks()


def view():
    done_cnt = len([t for t in tasks if t["done"]])
    print(f"\n--- Ցուցակ ({done_cnt}/{len(tasks)} ավարտված) ---")
    for i, t in enumerate(tasks, 1):
        print(f"{i}. {'yes ' if t['done'] else '[ ]'}{t['task']}")

def add():
    if name := input("Անվանումը: ").strip():
        tasks.append({"task": name, "done": False})
        save_tasks()

def toggle():
    view()
    if tasks and(idx := int(input("Համարը: "))-1) <=len(tasks):
       tasks[idx]["done"] = not tasks[idx]["done"]
       save_tasks()

def remove():
    view()
    if tasks and(idx := int(input("Հեռացման համարը: "))-1) <= len(tasks):
        print(f"<<{tasks.pop(idx)['task']}>>-ը հեռացվեց")
        save_tasks()

while True:
    print("\n1. Տեսել | 2. Ավելացնել | 3. Փոխել կարգավիճակը | 4. Ջնջել | 5. Ելք")
    cmd = input("Ընտրություն : ").strip()
    if cmd == "1": view()
    elif cmd == "2": add()
    elif cmd == "3": toggle()
    elif cmd == "4": remove()
    elif cmd == "5": break    
