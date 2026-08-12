#colours = ["red", "green", "blue", "yellow", "purple"]

#print(colours[3])
#for i in range(len(colours)):
#    normal_index = i + 1
#    print(f"{normal_index} - {colours[i].capitalize()}" )
#
#new_colour = ("white")
#for i in range(len(colours)):
#    colours [2] = new_colour
#    print(colours[i])

numbers = []
user_number = -1

while user_number != 0:
   user_number = float(input("\nWhat number: "))

   if user_number != 0:
      numbers.append(user_number)


sum = 0

for i in numbers:
   sum = sum + i

number_count = len(numbers)
average = sum / number_count

largest = numbers[0]

for i in numbers:
   if i > largest:
      largest = i

smallest_positive = 99999999999999999
for i in numbers:
   if i > 0 and i < smallest_positive:
      smallest_positive = i

print()
print(sum) 
print(f"{average:.2f}")
print(largest)
print(smallest_positive)
