try:
    with open("tasks.txt", "r", encoding="utf-8") as file:
        tasks = [line.strip() for line in file]
except FileNotFoundError:
    tasks = []

while True:
    print("\n1: Ցույց տալ | 2: Ավելացնել  | 3: Ելք")
    choise = input("Ընտրիր (1, 2 կամ 3):")

    if choise == "1":
        print("Քո առաջադրանքները:", tasks) 
 
    elif choise == "2":
        new_task = input("Գրիր առաջադրանքը:")
        tasks.append(new_task)

        with open("tasks.txt", "a", encoding="utf-8") as file:
            file.write(new_task + "\n")


    elif choise == "3":
        print("Ցտեսություն")
        break
