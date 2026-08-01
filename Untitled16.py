from datetime import datetime

class BankAccount:
    ban_name = "Python bank"

    def __init__(self,owner,balance=0.0):
        self.owner = owner
        self.balance = balance
        self.transactions = []

    def _log_transactions(self,transaction_type,amount):
            time_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            log_entry = f"[{time_str}] {transaction_type}: {amount}: դրամ | Մնացորդ: {self.balance} դրամ"
            self.transactions.append(log_entry)

    def deposit(self,amount):
        if amount > 0:
              self.balance += amount
              print(f"{self.owner} ի հաշվին ավելացվեց {amount} դրամ:")
              self._log_transactions("Ավանդ",amount)
        else:
             print("Ավանդադրվող գումարը պետք է դրական լինի")

    def withdraw(self,amount):
        if amount<= 0:
           print("Հանվող գումարը պետք է դրական լինի")
        elif amount > self.balance:
             print(f"Գործարքը ձախողվեց. {self.owner} ի հածվին չկա բավարար գումար:")
        else:
             self.balance -= amount
             print(f"{self.owner} ի հաշվից հանվեց {amount} դրամ:")
             self._log_transactions("Կանխիկացում", -amount)

    def transfer(self, other_account,amount):
         if amount <= 0:
              print("Փոխանցվող գումարը պետք է դրական լինի")
         elif amount > self.balance:
              print(f"Փոխանցումը ձախողվեց: {self.owner} ի հաշվին չկա բավարար գումար")
         else:
              self.balance -= amount
              other_account.balance += amount

              print(f"{amount} դրամ փոխանցվեց {self.owner} ից {other_account.owner}:")

              self._log_transactions(f"Փոխանցում դեպի {other_account.owner}", -amount)
              other_account._log_transactions(f"Փոխանցում {self.owner} ից",amount)

    def print_statement(self):
         print(f" {self.owner} ի գործարքների պատմությունը")
         if not self.transactions:
              print("Գործարքներ առկա չեն")
         else:
              for transaction in self.transactions:
                   print(transaction)

         print(f"Ընթացիկ մնացորդ : {self.balance} դրամ")


account1 = BankAccount("Արսեն",1000)
account2 = BankAccount("Արամ", 700)          

account1.deposit(500)
account1.withdraw(200)

account1.transfer(account2, 400)

account1.print_statement()
account2.print_statement()
                   


              

        


        






        