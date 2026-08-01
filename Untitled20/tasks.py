todo_list = []

def add_tasks(task_name):
    if task_name.strip():
        todo_list.append(task_name.strip())
        print(f"<<{task_name}>> առաջադրանքը ավելացվեց")
    else:
        print("Առաջադրանքի անունը չի կարող դատարկ լինել ")    

def show_tasks():
    if not todo_list:
        print("Ցուցակը դատարկ է")
    else:
        for index, task in enumerate(todo_list, 1):
            print(f" {index}. {task}")

def delete_tasks(index):
    if 1<= index <= len(todo_list):
        removed = todo_list.pop(index - 1)
        print(f" <<{removed}>> առաջադրանքը հեռացվեց")
    else:
        print("Սխալ համար։ այդպիսի առաջադրանք չկա")

