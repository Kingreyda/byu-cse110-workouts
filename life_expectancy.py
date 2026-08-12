"""
Author: Olaribigbe King David
purpose: Data Analysis Project

Creativity Addition:

In addition to the required year-based analysis, I added a country
analysis feature that allows the user to enter the name of a country
and view the average, minimum, and maximum life expectancy for that
country across all available years in the dataset.

I also added validation checks to prevent division-by-zero errors
and display a helpful message when a requested year or country is
not found in the dataset.
"""

# Open the CSV file and skip the header line
with open ("life-expectancy.csv") as expectancy_file:
    next(expectancy_file)
    
    # Variables
    country = ""
    lowest_life_expectancy_country = ""
    highest_life_expectancy_country = ""

    year = 0
    max_life_expectancy_year = 0
    min_life_expectancy_year = 0

    life_expectancy = 0
    highest_life_expectancy = 0
    lowest_life_expectancy = 99999999999999999

    count = 0
    total = 0
    average = 0

    # User variables
    user_min_country = ""
    user_max_country = ""

    user_year = 0
    user_life_expectancy = 0
    user_max_life_expectancy = 0
    user_min_life_expectancy = 999999999

    user_count = 0
    user_total = 0
    user_average = 0

    #Continued user variables
    country_count = 0
    country_total = 0
    country_average = 0
    
    country_min_life_expectancy = 999999999
    country_max_life_expectancy = 0


    user_year = int(input("\nEnter the year of interest: "))
    user_country = input("Enter the country of interest: ").strip().lower()

    for line in expectancy_file:
        parts = line.strip().split(",")
        
        countries = parts[0].lower()
        code = parts[1]
        year = int(parts[2])
        life_expectancy = float(parts[3])

        count += 1
        total += life_expectancy

        if life_expectancy > highest_life_expectancy:
            highest_life_expectancy = life_expectancy

            max_life_expectancy_year = year
            highest_life_expectancy_country = countries
        
        if life_expectancy < lowest_life_expectancy:
            lowest_life_expectancy = life_expectancy

            min_life_expectancy_year = year
            lowest_life_expectancy_country = countries

        # User year Input Section
        if year == user_year:
            user_count += 1

            user_total += life_expectancy
            user_life_expectancy = life_expectancy

            if user_life_expectancy > user_max_life_expectancy:
                user_max_life_expectancy = life_expectancy

                user_max_year = year
                user_max_country = countries

            if user_life_expectancy < user_min_life_expectancy:
                user_min_life_expectancy = user_life_expectancy
                
                user_min_year = year
                user_min_country = countries
        
        # User country Input Section
        if countries == user_country:
            country_count += 1
            country_total += life_expectancy

            if life_expectancy < country_min_life_expectancy:
                country_min_life_expectancy = life_expectancy

            if life_expectancy > country_max_life_expectancy:
                country_max_life_expectancy = life_expectancy

    # Calculate averages and display the results
    if count > 0:
        overall_average = total / count

        print(f"\nThe overall maximum life expectancy is: {highest_life_expectancy:.3f} from {highest_life_expectancy_country} in {max_life_expectancy_year}")
        print(f"The overall minimum life expectancy is: {lowest_life_expectancy:.3f} from {lowest_life_expectancy_country} in {min_life_expectancy_year}")

    else:
        print("No records found in the dataset.")

    if user_count > 0:
        user_average = user_total / user_count
       
        print(f"\nFor the year {user_year}:")
        print(f"The average life expectancy across all countries was: {user_average:.2f}")
        print(f"The maximum life expectancy was in {user_max_country} with {user_max_life_expectancy:.2f}")
        print(f"The minimum life expectancy was in {user_min_country} with {user_min_life_expectancy:.3f}")

    else:
        print("No records found in the dataset..")

    if country_count > 0:
        country_average = country_total / country_count

        print(f"\nFor the country {user_country.capitalize()}:")
        print(f"The average life expectancy across all years was: {country_average:.2f}")
        print(f"The minimum life expectancy was: {country_min_life_expectancy:.2f}")
        print(f"The maximum life expectancy was: {country_max_life_expectancy:.2f}")

    else:
        print("No records found in the dataset.")



