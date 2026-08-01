print("ԲԱԶՄԱՊԱՏԿԱԿԱՆ ԱՂՅՈՒՍԱԿ")
print("-" * 54)

print("    |", end="")
for x in range(1,13):
    print(f"{x:4}", end="")
print("\n" + "-" * 54)

for i in range (1, 13):   
    print(f"{i:2}  |",end="")
    for j in range(1,13):
     product = i * j
     print(f"{product:4}", end="")
    print()

