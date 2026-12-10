# AI Improvement Record

## Original Development

I planned the program in my project proposal. I picked a hardware store inventory program because I work at a hardware store and
I have experience using an inventory maintenance program so I thought that it would be fun to make one on my own.
My goal for the first commit was to have the files, menu, and a simple inventory display working.
I mostly just researched ways to make the menu and printed text look clean and organized since thats what an end user views.

## AI Tools Used

Claude

## Improvements Requested

I asked Claude for a practical list of ways to improve the original version, without overhauling it.
I then picked some of the smaller changes so that I could understand, test, and explain them.

## Changes Accepted

"Saving after every change" My original version only saved when the user picked save and exit. Now it saves after every change so nothing gets lost if the program is closed.
add_item() and update_quantity() now return true/false, main_menu() saves when changed is true.
I tested it by recording a sale, closing the program, and reopening it.

"Skipping bad lines" If a line in a CSV file has bad data, only that line gets skipped instead of the program crashing.
try reads each line and except skips ones with ValueError or IndexError.
I tested this by typing abc into a quantity in inventory.csv.

"Automatic dates" The user used to have to type the date for every sale or delivery. Now datetime fills in today's date.
date.today() gets the date from the users computer.
I tested this by recording a sale and checking the history.

"Blank fields ask again" Leaving a field blank used to cancel adding the whole item. Now it just asks that question again.
get_text() checks each answer immediately.
I tested this by pressing Enter with no answer typed.

"Low stock warning" The program warns the user right away when a sale drops an item below its reorder level.
After a sale update_quantity() checks if the quantity is less than the reorder_level.
I tested it by selling PVC elbows until they went below 10.

"One number function" My original version had two functions that were almost the same for whole numbers and prices. Now one function does both.
get_number() takes number_type, which is int for whole numbers or float for prices.
I tested it by typing five and -3 for a quantity and abc for a price.

"Prices with 2 decimals" Prices and the total value always show 2 decimal places like $18.50.
:.2f in the f-string will always show 2 decimal places.
I checked that $18.5 now shows as $18.50.

## Changes Rejected or Revised

Claude suggested bigger changes like using the csv module and sorting with lambda, but I did not use them because I don't know them and it required tons of rewriting.
It also suggested adding an option to delete items, but that would change the menu and would cause issues with the history file such as reusing IDs.

## What I Learned

I learned that one function can do the job of two by passing int or float as a parameter.
I also learned how datetime can automatically fill in information the user would have to type. 
I learned you can use return True or False to tell main_menu when something changed.
I realized that you can catch two errors at once with except (ValueError, IndexError).
