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
#
# This is the final version after using AI to improve the program. I have added and labeled comments
# explaining which changes were suggested by AI and an explanation.

# [AI] datetime comes with Python so nothing has to be installed.
# It is used to fill in today's date for every sale and delivery.
from datetime import date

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
                    # [AI] If one line has bad data, like text where a
                    # number should be because someone edits the CSV file, only that line gets skipped
                    # instead of the whole program crashing.
                    try:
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
                    except (ValueError, IndexError):
                        print(f"Skipped a line with bad data: {line}")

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


def load_history(file_name):
    """This opens the history CSV and turns each sale or delivery into a dictionary inside a list."""
    history = []

    try:
        with open(file_name, "r") as history_file:
            header = history_file.readline()  # this skips the header row

            for line in history_file:
                line = line.strip()

                if line != "":
                    # [AI] A bad line will get skipped here as well
                    try:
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
                    except (ValueError, IndexError):
                        print(f"Skipped a line with bad data: {line}")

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


# Functions that keep asking until the user enters something valid

def get_number(prompt, number_type):
    """This will keep asking until the user enters a number that is 0 or higher."""
    # [AI] My original version had get_valid_number and
    # get_valid_price which were almost the same. This one function does
    # both. number_type is int for whole numbers and float for prices.
    number = -1  # this starts as an invalid number so the loop runs at least once

    while number < 0:
        try:
            number = number_type(input(prompt))

            if number < 0:
                print("Please enter 0 or a positive number.")

        except ValueError:
            # If someone types text like "ten" the conversion will fail and this catches it
            print("Invalid input. Please enter a number.")

    return number


def get_text(prompt):
    """This will keep asking until the user enters text that is not blank and has no commas."""
    # [AI] In my original version leaving a field blank canceled
    # adding the whole item. Now it will ask that one question again.
    # Commas are still not allowed since they would break the CSV file.
    text = input(prompt).strip()

    while text == "" or "," in text:
        if text == "":
            print("This cannot be blank.")
        else:
            print("This cannot have a comma in it.")
        text = input(prompt).strip()

    return text


# Functions for the main inventory features

def display_inventory(inventory):
    """This prints every item in the inventory on its own line."""
    if len(inventory) == 0:
        print("No items in inventory.")
    else:
        print("\n--- Current Inventory ---")
        for item in inventory:
            # [AI] :.2f makes prices always show 2 decimal places like $18.50
            print(f"{item['item_id']} | {item['name']} | {item['category']} | Qty: {item['quantity']} | Reorder at: {item['reorder_level']} | ${item['unit_price']:.2f}")


def find_item(inventory, item_id):
    """This finds the item with a matching ID. It will return None if there is no match."""
    for item in inventory:
        # Both IDs use .lower() so "hb-0142" will still match "HB-0142"
        if item["item_id"].lower() == item_id.lower():
            return item

    return None  # this only runs if the loop never found a match


def add_item(inventory):
    """This asks for the new item's information and adds it to the inventory list."""
    item_id = get_text("Enter item ID (example HB-0142): ").upper()

    # Each item needs its own ID so similar items like different bolt sizes are tracked separately
    if find_item(inventory, item_id) is not None:
        print("An item with that ID already exists.")
        return False

    name = get_text("Enter item name: ")
    category = get_text("Enter category (example fasteners): ").lower()
    quantity = get_number("Enter quantity on hand: ", int)
    reorder_level = get_number("Enter reorder level: ", int)
    unit_price = round(get_number("Enter unit price: ", float), 2)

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
    return True  # True tells main_menu that something changed and needs to be saved


def update_quantity(inventory, history):
    """This records a sale or delivery for an item and saves it to the history."""
    item = find_item(inventory, get_text("Enter item ID: "))

    if item is None:
        print("Item not found.")
        return False

    print(f"{item['name']} currently has {item['quantity']} in stock.")
    change_type = input("Type 'sale' or 'delivery': ").strip().lower()

    if change_type == "delivery":
        amount = get_number("How many arrived? ", int)
        item["quantity"] = item["quantity"] + amount

    elif change_type == "sale":
        amount = get_number("How many were sold? ", int)

        # This makes sure the quantity can never go below zero
        if amount > item["quantity"]:
            print(f"Not enough stock for that sale. Only {item['quantity']} left.")
            return False
        item["quantity"] = item["quantity"] - amount

    else:
        print("Invalid choice. Type sale or delivery.")
        return False

    print(f"New quantity: {item['quantity']}")
    log_change(history, item, change_type, amount)

    # [AI] This warns the user immediately when a sale makes an item drop
    # below its reorder level instead of waiting for the low stock report.
    if item["quantity"] < item["reorder_level"]:
        print(f"Warning: {item['name']} is now below its reorder level of {item['reorder_level']}.")

    return True


def log_change(history, item, change_type, amount):
    """This adds the sale or delivery with today's date to the history list."""
    record = {
        # [AI] My original version made the user type the date.
        # Now date.today() gets today's date and strftime turns it into
        # MM/DD/YYYY text so it cannot be typed wrong.
        "date": date.today().strftime("%m/%d/%Y"),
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
    word = get_text("Enter part of the item name: ").lower()
    found_count = 0

    for item in inventory:
        # Both use .lower() so "Bolt" will still match "bolt"
        if word in item["name"].lower():
            print(f"{item['item_id']} | {item['name']} | Qty: {item['quantity']} | ${item['unit_price']:.2f}")
            found_count = found_count + 1

    if found_count == 0:
        print("No matching items found.")


def filter_by_category(inventory):
    """This prints every item in the category the user types."""
    category = get_text("Enter a category (example plumbing): ").lower()
    found_count = 0

    print(f"\n--- Items in {category} ---")
    for item in inventory:
        if item["category"] == category:
            print(f"{item['item_id']} | {item['name']} | Qty: {item['quantity']} | ${item['unit_price']:.2f}")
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
    """This loads the files, runs the menu, and saves after every change."""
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
        print("9. Exit")
        choice = input("Choose an option: ").strip()

        # [AI] The functions that change something return True.
        # When they do, the program saves right away instead of waiting until
        # the user exits. This is so nothing is lost if the program is closed.
        changed = False

        if choice == "1":
            display_inventory(inventory)
        elif choice == "2":
            changed = add_item(inventory)
        elif choice == "3":
            changed = update_quantity(inventory, history)
        elif choice == "4":
            low_stock_report(inventory)
        elif choice == "5":
            search_items(inventory)
        elif choice == "6":
            filter_by_category(inventory)
        elif choice == "7":
            print(f"Total inventory value: ${total_inventory_value(inventory):.2f}")
        elif choice == "8":
            view_history(history)
        elif choice == "9":
            print("Goodbye")
        else:
            print("Invalid choice. Please enter a number from 1 to 9.")

        if changed:
            save_inventory(inventory_file_name, inventory)
            save_history(history_file_name, history)
            print("Changes saved.")


# This starts the program
main_menu()