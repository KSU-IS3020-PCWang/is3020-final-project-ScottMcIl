# Inventory Maintenance Program
# IS 3020 Final Project Scott McIlhany
#
# This program is made to track inventory for a hardware store.
# Users can view inventory, add new items, record sales and deliveries,
# see a low stock report, search for an item, filter by category,
# see the total inventory value, and view the history of every sale
# and delivery with the date it happened.
#
# The inventory is saved to data/inventory.csv and the history is saved
# to data/history.csv. This is so everything loads again the next time
# the program is opened.

inventory_file_name = "data/inventory.csv"
history_file_name = "data/history.csv"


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


def load_history(file_name):
    """This opens the history CSV and turns each sale or delivery into a dictionary inside a list."""
    history = []

    try:
        with open(file_name, "r") as history_file:
            header = history_file.readline()  # this skips the header row

            for line in history_file:
                line = line.strip()

                if line != "":
                    parts = line.split(",")
                    record = {
                        "date": parts[0],
                        "item_id": parts[1],
                        "name": parts[2],
                        "change_type": parts[3],
                        "amount": int(parts[4]),
                        "new_quantity": int(parts[5])
                    }
                    history.append(record)

    except FileNotFoundError:
        # If there is no history yet it will just start with an empty list
        print("No history file found. Starting a new history.")

    return history


def save_history(file_name, history):
    """This writes the header and then every sale and delivery back to the history CSV."""
    with open(file_name, "w") as history_file:
        history_file.write("date,item_id,name,change_type,amount,new_quantity\n")

        for record in history:
            history_file.write(f"{record['date']},{record['item_id']},{record['name']},{record['change_type']},{record['amount']},{record['new_quantity']}\n")

    print(f"History saved to {file_name}.")


# Functions that keep asking until the user enters something valid

def get_valid_number(prompt):
    """This will keep asking until the user enters a whole number that is 0 or higher."""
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


def get_valid_price(prompt):
    """This keeps asking until the user enters a price that is 0 or higher."""
    price = -1.0

    while price < 0:
        try:
            price = float(input(prompt))

            if price < 0:
                print("Price cannot be negative.")

        except ValueError:
            # If someone types text instead of a number float() will fail and this catches it
            print("Invalid price. Please enter a number like 4.99.")

    return price


def get_valid_date(prompt):
    """This keeps asking until the user enters a date in MM/DD/YYYY format."""
    valid = False
    date = ""

    while not valid:
        date = input(prompt).strip()
        parts = date.split("/")

        # The date has to split into 3 parts which are the month, day, and a 4 digit year
        if len(parts) == 3 and len(parts[2]) == 4:
            try:
                month = int(parts[0])
                day = int(parts[1])
                year = int(parts[2])

                if month >= 1 and month <= 12 and day >= 1 and day <= 31:
                    valid = True
                else:
                    print("Month must be 1-12 and day must be 1-31.")

            except ValueError:
                print("Date can only contain numbers and slashes.")
        else:
            print("Please use the format MM/DD/YYYY, like 12/07/2026.")

    return date


# Functions for the main inventory features

def display_inventory(inventory):
    """This prints every item in the inventory on its own line."""
    if len(inventory) == 0:
        print("No items in inventory.")
    else:
        print("\n--- Current Inventory ---")
        for item in inventory:
            print(f"{item['item_id']} | {item['name']} | {item['category']} | Qty: {item['quantity']} | Reorder at: {item['reorder_level']} | ${item['unit_price']}")


def find_item(inventory, item_id):
    """This finds the item with a matching ID. It will return None if there is no match."""
    for item in inventory:
        # Both IDs use .lower() so "hb-0142" will still match "HB-0142"
        if item["item_id"].lower() == item_id.lower():
            return item

    return None  # this only runs if the loop never found a match


def add_item(inventory):
    """This asks for the new item's information and adds it to the inventory list."""
    item_id = input("Enter item ID (example HB-0142): ").strip().upper()
    name = input("Enter item name: ").strip()
    category = input("Enter category (example fasteners): ").strip().lower()

    # This checks the text first. Commas are not allowed since they
    # would break the line apart when the CSV file is loaded.
    if item_id == "" or name == "" or category == "":
        print("ID, name, and category cannot be blank.")
    elif "," in item_id or "," in name or "," in category:
        print("ID, name, and category cannot contain commas.")
    elif find_item(inventory, item_id) is not None:
        # Each item needs its own ID so similar items like different bolt sizes are tracked separately
        print("An item with that ID already exists.")
    else:
        quantity = get_valid_number("Enter quantity on hand: ")
        reorder_level = get_valid_number("Enter reorder level: ")
        unit_price = get_valid_price("Enter unit price: ")

        new_item = {
            "item_id": item_id,
            "name": name,
            "category": category,
            "quantity": quantity,
            "reorder_level": reorder_level,
            "unit_price": unit_price
        }
        inventory.append(new_item)
        print(f"{name} added to inventory.")


def update_quantity(inventory, history):
    """This records a sale or delivery for an item and saves it to the history."""
    item_id = input("Enter item ID: ").strip()
    item = find_item(inventory, item_id)

    if item is None:
        print("Item not found.")
    else:
        print(f"{item['name']} currently has {item['quantity']} in stock.")
        change_type = input("Type 'sale' or 'delivery': ").strip().lower()

        if change_type == "delivery":
            amount = get_valid_number("How many arrived? ")
            item["quantity"] = item["quantity"] + amount
            print(f"New quantity: {item['quantity']}")
            log_change(history, item, change_type, amount)

        elif change_type == "sale":
            amount = get_valid_number("How many were sold? ")

            # This makes sure the quantity can never go below zero
            if amount > item["quantity"]:
                print("Not enough stock for that sale.")
            else:
                item["quantity"] = item["quantity"] - amount
                print(f"New quantity: {item['quantity']}")
                log_change(history, item, change_type, amount)

        else:
            print("Invalid choice. Type sale or delivery.")


def log_change(history, item, change_type, amount):
    """This adds the sale or delivery with the date to the history list."""
    date = get_valid_date("Enter today's date (MM/DD/YYYY): ")

    record = {
        "date": date,
        "item_id": item["item_id"],
        "name": item["name"],
        "change_type": change_type,
        "amount": amount,
        "new_quantity": item["quantity"]
    }
    history.append(record)
    print("Change recorded in history.")


def low_stock_report(inventory):
    """This prints every item that has a quantity less than its reorder level."""
    low_count = 0

    print("\n--- Low-Stock Report ---")
    for item in inventory:
        if item["quantity"] < item["reorder_level"]:
            print(f"{item['item_id']} | {item['name']}: {item['quantity']} left (reorder at {item['reorder_level']})")
            low_count = low_count + 1

    if low_count == 0:
        print("All items are stocked.")
    else:
        print(f"{low_count} item(s) need to be reordered.")


def search_items(inventory):
    """This prints every item with a name that contains the word the user types."""
    word = input("Enter part of the item name: ").strip().lower()
    found_count = 0

    for item in inventory:
        # Both use .lower() so "Bolt" will still match "bolt"
        if word in item["name"].lower():
            print(f"{item['item_id']} | {item['name']} | Qty: {item['quantity']} | ${item['unit_price']}")
            found_count = found_count + 1

    if found_count == 0:
        print("No matching items found.")


def filter_by_category(inventory):
    """This prints every item in the category the user types."""
    category = input("Enter a category (example plumbing): ").strip().lower()
    found_count = 0

    print(f"\n--- Items in {category} ---")
    for item in inventory:
        if item["category"] == category:
            print(f"{item['item_id']} | {item['name']} | Qty: {item['quantity']} | ${item['unit_price']}")
            found_count = found_count + 1

    if found_count == 0:
        print("No items found in that category.")


def total_inventory_value(inventory):
    """This adds up quantity times unit price for every item to get the total value."""
    total = 0

    for item in inventory:
        total = total + item["quantity"] * item["unit_price"]

    return round(total, 2)


def view_history(history):
    """This prints every sale and delivery that has been recorded."""
    if len(history) == 0:
        print("No sales or deliveries have been recorded yet.")
    else:
        print("\n--- Sale and Delivery History ---")
        for record in history:
            print(f"{record['date']} | {record['item_id']} | {record['name']} | {record['change_type']} of {record['amount']} | new qty: {record['new_quantity']}")


# Main menu that runs the whole program

def main_menu():
    """This loads the files, runs the menu, and saves everything before the program closes."""
    inventory = load_inventory(inventory_file_name)
    history = load_history(history_file_name)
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
            add_item(inventory)
        elif choice == "3":
            update_quantity(inventory, history)
        elif choice == "4":
            low_stock_report(inventory)
        elif choice == "5":
            search_items(inventory)
        elif choice == "6":
            filter_by_category(inventory)
        elif choice == "7":
            print(f"Total inventory value: ${total_inventory_value(inventory)}")
        elif choice == "8":
            view_history(history)
        elif choice == "9":
            save_inventory(inventory_file_name, inventory)
            save_history(history_file_name, history)
            print("Goodbye")
        else:
            print("Invalid choice. Please enter a number from 1 to 9.")


# This starts the program
main_menu()
