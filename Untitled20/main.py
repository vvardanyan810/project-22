from tasks import add_tasks, show_tasks, delete_tasks

def main_menu():
    while True:
        print("\n" + "=" * 25)
        print(" --- TODO ՀԱՎԵԼՎԱԾ --- ")
        print("=" * 25)
        print("1. ավելացնել առաջադրանք")
        print("2. տեսնել առաջադրանքը")
        print("3. հեռացնել առաջադրանքը")
        print("4. Ելք")
        print("=" * 25)

        choise = input("Ընտրիր տարբերակը 1-4 ։").strip()

        if choise == "1":
            task = input("Մուտռքագրեք առաջադրանքը")
            add_tasks(task)
        elif choise == "2":
            show_tasks()
        elif choise == "3":
            show_tasks()
            if todo_list_has_items():
                try:
                    num = int(input("մուտքագրիր հեռացվող առաջադրանքի համարը"))
                    delete_tasks(num)
                except ValueError:
                    print("մուտքագրեք ճիշտ թիվ")
        elif choise == "4":
            print("Ցտեսություն")
            break
        else:
            print("Սխալ ընտրություն փորձիր նորից")

def todo_list_has_items():
    from tasks import todo_list
    return len(todo_list) > 0


if __name__ == "__main__":
    main_menu()
