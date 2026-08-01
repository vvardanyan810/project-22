import random
secret_number = random.randint(1,100)
attempts = 0
print("Ես պահել եմ մի թիվ 1 ից 100․Գուշակիր")
while True:
    guess = int(input("Գուշակիր թիվը"))
    attempts +=1
    if guess > secret_number:
        print("բարձր է")
    elif guess < secret_number:
        print("ցածր է")
    else:
     print(f"Դու գուշակեցիր գաղտնի թիվը {secret_number}")
     print(f"Քեզնից պահանջվեց {attempts} փորձ")
     break    