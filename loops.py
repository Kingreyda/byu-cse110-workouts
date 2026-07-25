amount = 0
penalty = 0

####WHILE LOOP###
#Keep looping as long as the number is less than or equal to 20

while amount < 20:
    amount = float(input("\nWhat is your amount: "))

    if amount < 20:
        penalty += 2
        
        print(f"\nThere is penalty for typing wrong number which is ${penalty:.2f}")

total = amount + penalty

print(f"\nYour amount is: ${total:.2f} ")

###FOR LOOP###
#And nested loop

print()

for i in range (5):
    print(f"{i}", end = "")

    for j in range (10, 40, 10):
        print(f"--{j}", end = "")
        
    print ()

#Add names to classes
print()

row = 0
for row in range (3):

    for col in range (5):
        print(f"*", end = "")
        
    print()