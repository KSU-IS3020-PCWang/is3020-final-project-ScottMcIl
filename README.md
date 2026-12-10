# IS 3020 Final Project

## Student and Project Information

- Student name: Scott McIlhany
- GitHub username: ScottMcIl
- Project title: Inventory Maintenance Program
- Application purpose: This application helps a store track inventory without having to count and record it by hand. 
Users can see inventory, add new items, record sales and deliveries, search for an item, and generate a low-stock report. 
All inventory is saved to a CSV file so it loads again the next time the program runs.

## How to Run the Application

The program needs Python 3.10 or newer. 
To run it, open the project folder and open inventory_manager.py. Then you type a number from 1 to 9 to pick a menu option. 
The data folder also needs to stay in the project folder since that is where the CSV files get saved.

## Major Features

This program can view all of the inventory, add a new item, record a sale or delivery, show a low stock report, 
search for an item by name, filter by category, show the total inventory value, 
and show the history of every sale and delivery with the date it happened.

## Python Concepts Used

Each feature is its own function and main_menu() runs the entire program. 
The inventory is stored as a list of dictionaries with one dictionary for each item. This is so I can pull values by name. 
If/elif/else statements handle the menu choices and check the stock levels. A while loop runs the menu and for loops go through the items. 
The inventory and history get saved to CSV files after every save and exit. 
Try/except catches it when text is typed instead of a number and when a file is missing.

## Data Files

The inventory.csv file stores each item with its item_id, name, category, quantity, reorder_level, and unit_price. 
The history.csv file stores each sale or delivery with the date, item_id, name, change_type, amount, and new_quantity.

## Testing Summary

I tested every menu option. I also tested typing text instead of a number, negative numbers, leaving fields blank, 
adding an item ID that already exists, selling more than what is in stock, and running the program with the CSV files missing. 
I also closed and reopened it to make sure everything got saved.

## AI Use

I used Claude to improve my original version of the program. The main changes were saving after every change,
filling in the date automatically, skipping bad lines in the CSV files instead of crashing, asking the user again when a field is left blank,
and warning when an item gets low. More details are in AI_USAGE.md.
