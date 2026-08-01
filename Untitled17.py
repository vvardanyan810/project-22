tasks = [{"task": "Գնել կաթ", "done": False}]

def view():
    done_cnt = len([t for t in tasks if t["done"]])
    print(f"\n--- Ցուցակ ({done_cnt}/{len(tasks)} ավարտված) ---")
    for i, t in enumerate(tasks, 1):
        print(f"{i}.{'[yes]' if t['done'] else '[]'} {t['task']}")

def add():
    if name := input("Անվանումը: ").strip():
        tasks.append({"task":name, "done": False})

def toggle():
    view()
    if not tasks:
        return
    try:
        if 0 <= (idx := int(input("Համարը: "))-1) < len(tasks):
           tasks[idx]["done"] = not tasks[idx]["done"]
        else:
            print("Անվավեր համար")
    except ValueError:
        print("Խնդրում ենք մուտքագրել միայն թիվ")        

def remove():
    view()
    if not tasks:
        return
    try:
       if 0 <=(idx := int(input("Հեռացման համարը: "))-1) < len(tasks):
           removed = tasks.pop(idx)
           print(f"<<{tasks.pop(idx)['task']}>>-ը հեռացվեց")
       else:
           print("Անվավեր համար")
    except ValueError:
        print("Խնդրում եմ մուտքագրել միայն թիվ")           

while True:
    print("\n1. Տեսել | 2. Ավելացնել | 3. Փոխել կարգավիճակը | 4. Ջնջել | 5. Ելք")
    cmd = input("Ընտրություն : ").strip()
    if cmd == "1": view()
    elif cmd == "2": add()
    elif cmd == "3": toggle()
    elif cmd == "4": remove()
    elif cmd == "5": break              
    else:
        print("Անվավեր ընտրություն")