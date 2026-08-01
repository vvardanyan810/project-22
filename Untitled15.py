class bankAccount :
    def __init__(self,owner):
        self.owner = owner
        self.balance = 0

    def deposite(self,amount):
        if amount > 0:
            self.balance += amount
            print(f"{amount} դրամ հաջողությամբ մուտքագրվեց:Հաշվեկշիռը {self.balance} դրամ է")
        else:
            print("Մուտքագրվող գումարը պետք է դրական լինի")

    def withdraw(self,amount):
        if amount > self.balance:
            print(f"Անբավարար միջոցներ: Ձեր հաշվին կա ընդամենը {self.balance} դրամ")
        elif amount <= 0:
             print("Ելքագրվող գումարը պետք է դրական լինի")
        else:
            self.balance -= amount
            print(f"{amount} դրամ հաջողությամբ ելքագրվեց: Մնաց {self.balance} դրամ")

my_account = bankAccount("Վարդան")
my_account.deposite(10000)
my_account.withdraw(3000)
my_account.withdraw(23000)                          


        
        