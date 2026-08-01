def km_to_miles(km):
    return km * 0.621371
def  miles_to_km(miles):
    return miles * 1.60934
def kg_to_pounds(kg):
    return kg * 2.20462
def pounds_to_kg(pounds):
    return pounds / 2.20462
def celsius_to_fahreheit(c):
    return (c * 1.8) + 32
def fahreheit_to_celsius(f):
    return (f - 32) / 1.8

while True:
    print("\n--- Փոխարկման համակարգ---")
    print("1. Կիլոմետր -> Մղոն")
    print("2. Մղոն -> Կիլոմետր")
    print("3. Կիլոգրամ -> Ֆունտ")
    print("4. Ֆունտ -> Կիլոգրամ")
    print("5. Ցելսիուս -> Ֆարենհայթ")
    print("6. Ֆարենհայթ -> Ցելսիուս")
    print("7. Դուրս գալ")

    choise = input("Ընտրեք գործողությունը")
    if choise == '7':
        print("Ցտեսություն")
        break
    if choise in ['1', '2', '3', '4', '5', '6']:
        value = float(input("Ներմուծեք արժեքը փոխարկման համար"))

        if choise =='1':
            print(f"{value} կմ = {km_to_miles(value):.2f}մղոն")
        if choise == '2':    
            print(f"{value} մղոն = {miles_to_km(value):.2f}կմ")
        if choise == '3':
            print(f"{value} կգ = {kg_to_pounds(value):.2f}ֆունտ")    
        if choise == '4':
             print(f"{value} ֆունտ = {pounds_to_kg(value):.2f}կգ")   
        if choise == '5':
            print(f"{value} ցելսիուս = {celsius_to_fahreheit(value):.2f}F")
        if choise == '6':
            print(f"{value} F = {fahreheit_to_celsius(value):.2f}ցելսիուս")    

    else:
        print("Խնդրում եմ ներմուծել 1-7 թվերը")