"""
Author: Olaribigbe King David
Purpose: Shopping Cart Program
Instructor: Mark Colton

Creative Addition:
Added a quantity option when adding items, so the cart stores name, price, and quantity.
"""

# Shopping Cart Program

cart_names = []
cart_prices = []
cart_quantities = []

print("\n===================================")
print("Welcome to the Shopping Cart Program!")
print("===================================")

while True:
    print("\nPlease select one of the following:")
    print("1. Add item")
    print("2. View cart")
    print("3. Remove item")
    print("4. Compute total")
    print("5. Quit")

    choice = input("Please enter an action: ")

    if choice == "1":
        name = input("What item would you like to add? ")
        price = float(input(f"What is the price of '{name}'? "))
        quantity = int(input(f"How many '{name}' would you like to add? "))

        cart_names.append(name)
        cart_prices.append(price)
        cart_quantities.append(quantity)

        print(f"'{name}' (x{quantity}) has been added to the cart.")

    elif choice == "2":
        if not cart_names:
            print("Your cart is empty.")

        else:
            print("The contents of the shopping cart are:")
            for i in range(len(cart_names)):
                print(f"{i+1}. {cart_names[i]} (x{cart_quantities[i]}) - ${cart_prices[i]:.2f}")

    elif choice == "3":
        if not cart_names:
            print("Your cart is empty, nothing to remove.")

        else:
            print("The contents of the shopping cart are:")
            for i in range(len(cart_names)):
                print(f"{i+1}. {cart_names[i]} (x{cart_quantities[i]}) - ${cart_prices[i]:.2f}")

            remove_index = int(input("Which item would you like to remove? ")) - 1

            if 0 <= remove_index < len(cart_names):
                removed_item = cart_names.pop(remove_index)
                cart_prices.pop(remove_index)
                cart_quantities.pop(remove_index)
                print(f"'{removed_item}' has been removed.")
                
            else:
                print("Invalid choice. Please try again.")

    elif choice == "4":
        total = 0
        for i in range(len(cart_names)):
            total += cart_prices[i] * cart_quantities[i]
        print(f"The total price of the items in the shopping cart is ${total:.2f}")

    elif choice == "5":
        print("Thank you. Goodbye.")
        break

    else:
        print("Invalid choice. Please try again.")
