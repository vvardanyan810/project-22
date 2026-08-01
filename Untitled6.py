def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

def menu():
    print("Ջերմաստիճանի փոխարկում")
    print("1․ Ցելսիուս -> Ֆարենհայտ")
    print("2․ Ֆարենհայտ -> Ցելսիուս")
    print("3․ Ելք")

    select = input("Ընտրեք տարբերակը")

    if select == '1':
        c = float(input("ներմուծեք ջերմաստիճանը ցելսիուսով"))
        f = celsius_to_fahrenheit(c)
        print(f"{c}C = {f}F\n")
    elif select == '2':
        f = float(input("ներմուծեք ջերմաստիճանը ֆարենհայտով"))
        c = fahrenheit_to_celsius(f)
        print(f"{f}F = {c}C\n")
    elif select == '3':
        print("ցտեսություն")
    else:
        print("սխալ ընտրություն")
menu()        