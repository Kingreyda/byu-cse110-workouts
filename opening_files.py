people = [
    "Stephanie 36",
    "John 29",
    "Emily 24",
    "Gretchen 54",
    "Noah 12",
    "Penelope 32",
    "Michael 2",
    "Jacob 10"
]
smallest_age = 99999999999999999

for person in people:
    name = person.split()[0]
    age = int(person.split()[1])
    
    if age < smallest_age:
        smallest_age = age
        youngest_person = name

print(f"The youngest person is {youngest_person} with an age of {smallest_age}.")