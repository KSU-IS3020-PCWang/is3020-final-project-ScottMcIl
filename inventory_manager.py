# Inventory Maintenance Program
# IS 3020 Final Project  Scott McIlhany
#
# This program is made to track inventory for a hardware store.
# Right now it can load the inventory from data/inventory.csv, show
# every item, and save the inventory again when the program closes.
# The rest of the menu options will be added in later versions.

inventory_file_name = "data/inventory.csv"


# Functions for loading and saving the files

def load_inventory(file_name):
    """This opens the inventory CSV and turns each line into a dictionary inside a list."""
    inventory = []

    try:
        with open(file_name, "r") as inventory_file:
            header = inventory_file.readline()  # this skips the header row

            for line in inventory_file:
                line = line.strip()

                # This makes sure blank lines get skipped
                if line != "":
                    parts = line.split(",")
                    item = {
                        "item_id": parts[0],
                        "name": parts[1],
                        "category": parts[2],
                        "quantity": int(parts[3]),
                        "reorder_level": int(parts[4]),
                        "unit_price": float(parts[5])
                    }
                    inventory.append(item)

        print(f"Loaded {len(inventory)} items from {file_name}.")

    except FileNotFoundError:
        # This will only happen the first time the program is run since there is no file yet
        print("No inventory file found. Starting with an empty inventory.")

    return inventory


def save_inventory(file_name, inventory):
    """This writes the header and then every item in the list back to the CSV."""
    with open(file_name, "w") as inventory_file:
        inventory_file.write("item_id,name,category,quantity,reorder_level,unit_price\n")

        for item in inventory:
            inventory_file.write(f"{item['item_id']},{item['name']},{item['category']},{item['quantity']},{item['reorder_level']},{item['unit_price']}\n")

    print(f"Inventory saved to {file_name}.")


# Functions that keep asking until the user enters something valid

def get_valid_number(prompt):
    """This will keep  asking until the user enters a whole number that is 0 or higher."""
    number = -1  # this starts as an invalid number so the loop runs at least once

    while number < 0:
        try:
            number = int(input(prompt))

            if number < 0:
                print("Please enter 0 or a positive number.")

        except ValueError:
            # If someone types text like "ten" int() will fail and this catches it
            print("Invalid input. Please enter a whole number.")

    return number

# Functions for the main inventory featurs

def display_inventory(inventory):
    """This prints every item in the inventory on its own line."""
    if len(inventory) == 0:
        print("No items in inventory.")
    else:
        print("\n--- Current Inventory ---")
        for item in inventory:
            print(f"{item['item_id']} | {item['name']} | {item['category']} | Qty: {item['quantity']} | Reorder at: {item['reorder_level']} | ${item['unit_price']}")


# Main menu that runs the whole program

def main_menu():
    """This loads the files, runs the menu, and saves everything before the program closes."""
    inventory = load_inventory(inventory_file_name)
    choice = ""

    while choice != "9":
        print("\n=== Inventory Maintenance Program ===")
        print("1. View all inventory")
        print("2. Add a new item")
        print("3. Record a sale or delivery")
        print("4. Low-stock report")
        print("5. Search for an item")
        print("6. Filter by category")
        print("7. Total inventory value")
        print("8. View sale and delivery history")
        print("9. Save and exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            display_inventory(inventory)
        elif choice == "2":
            print("This option is not finished yet and will be added in a later version.")
        elif choice == "3":
            print("This option is not finished yet and will be added in a later version.")
        elif choice == "4":
            print("This option is not finished yet and will be added in a later version.")
        elif choice == "5":
            print("This option is not finished yet and will be added in a later version.")
        elif choice == "6":
            print("This option is not finished yet and will be added in a later version.")
        elif choice == "7":
            print("This option is not finished yet and will be added in a later version.")
        elif choice == "8":
            print("This option is not finished yet and will be added in a later version.")
        elif choice == "9":
            save_inventory(inventory_file_name, inventory)
            print("Goodbye")
        else:
            print("Invalid choice. Please enter a number from 1 to 9.")


# This starts the program
main_menu()
