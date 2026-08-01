from models import Contact, ContactBook

Menu = """
=== Կոնտակտների գիրք  ===
1. Ցուցադրել բոլորը
2. Ավելացնել կոնտակտ
3. Ջնջել կոնտակտ
4. Փնտրել կոնտակտ
5. Ելք
Ընտրություն """

def print_contacts(contacts):
    if not contacts:
        print("(դատարկ է)")
        return
    for c in contacts:
        print(c)


def main():
    book = ContactBook("contacts.json")
    while True:
        try:
            choise = input(Menu).strip()

            if choise == "1":
                print_contacts(book.list.all())

            elif choise =="2":
                name = input("Անուն։").strip()
                phone = input("հեռախոս։").strip()
                email = input("Էլ․ փոստ։").strip()
                if not name:
                    print("Անունը դատարկ չի կարող լինել")
                    continue
                book.add(Contact(name,phone,email))        
                print("Ավելացվեց")

            elif choise =="3":
                name = input("Ջնջելու անունը").strip()
                if book.remove(name):
                    print("Ջնջվեց")
                else:
                    print("Այդպիսի կոնտակտ չկա")

            elif choise =="4":
                keyword = input("Փնտրելու բառը").strip()
                print_contacts(book.serarch(keyword))
            elif choise == "5":
                print("Ցտեսություն")
                break
            else:
                print("Սխալ ընտրություն")

        except Exception as e:
            print(f"Ինչ որ սխալ տեղի ունեցավ {e}")

if __name__ == "__main__":
    main()
                                    
