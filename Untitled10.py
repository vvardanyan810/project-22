contact = {
    "Vardan": "+374 99 111 111",
    "Aram": "+374 55 222 333",
    "Armen": "+374 98 888 991",
    "Artur": "+374 94 556 777"
}

search_number = input("Enter a name")
if search_number in contact:
    print(f"{search_number}: her number is {contact[search_number]}")
else:
    print(f"Unfortunately,'{search_number}' no contact was found by that name")

