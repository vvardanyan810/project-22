balance = 5000
while True:
    print("ATM MENU")
    print("1. Check balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choise = input("Ընտրիր տարբերակը")
    if choise == "1":
        print(balance)
    elif choise == "2":
      a = int(input("ինչքան գումար եք ցանկանում ավելացնել")) 
      balance = balance + a
      print("գումարը ավելացվել է")  
    elif choise == "3":
       a = int(input("ինչքան գումար եք ցանկանում հանել"))
       balance = balance - a
       print("գումարը հանվեց ")
    elif choise == "4":
       print("ցտեսություն")
       break   
      

       
    