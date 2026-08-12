with open("hr_system.txt") as file:
    next(file)  # Skip the header line
    for line in file:

        parts = line.split(" ")

        name = parts[0]
        id = int(parts[1])
        title = parts[2].lower()
        salary = float(parts[3])

        paycheck = salary / 24
        if "manager" in title or title == "engineer":
            paycheck += 1000

        print(f"{name} (ID: {id}), {title} - ${paycheck:.2f}")