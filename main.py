# main.py
# Lab Equipment Loans - run this file to start the program.

from equipment import Laptop, ArduinoKit
from storage import load_items, save_items


def ask_int(prompt, low, high):
    # Returns a whole number, or None if the input was wrong
    text = input(prompt).strip()
    try:
        number = int(text)
    except ValueError:
        print("Please enter a whole number.")
        return None
    if number < low or number > high:    # range check
        print(f"Please enter a number from {low} to {high}.")
        return None
    return number    


def find_item(items):
    # .upper() so "l1" and "L1" find the same item
    item_id = input("Item ID: ").strip().upper()
    if item_id in items:
        return items[item_id]
    print("No item with that ID.")
    return None


def show_list(item_list):
    if len(item_list) == 0:
        print("Nothing to show.")
        return
    for item in item_list:
        print(item)


def add_item(items):
    print("1. Laptop   2. Arduino kit")
    choice = input("Type: ").strip()
    item_id = input("New ID (e.g. L4): ").strip().upper()
    # IDs are the dictionary keys, so each one must be unique
    if item_id == "" or item_id in items:
        print("ID is empty or already used.")
        return
    name = input("Name: ").strip()
    if name == "":
        print("Name cannot be empty.")
        return
    # Each choice makes a different child class from the same parent
    if choice == "1":
        item = Laptop(item_id, name)
    elif choice == "2":
        item = ArduinoKit(item_id, name)
    else:
        print("Wrong type.")
        return
    items[item_id] = item
    print("Item added.")


def lend_item(items):
    item = find_item(items)
    if item is None:
        return
    student = input("Student name: ")
    days = ask_int(f"Days (max {item.max_days()}): ", 1, item.max_days())
    # lend() checks everything else and prints its own error message
    if days is not None and item.lend(student, days):
        print("Loan saved. Due on", item.get_due())


def return_item(items):
    item = find_item(items)
    if item is not None and item.give_back():
        print("Item returned.")


def rename_item(items):
    # This is the program's "update" feature. It allows the user to change the name of an item.
    item = find_item(items)
    if item is None:
        return
    if item.set_name(input("New name: ")):
        print("Name updated.")


def search_items(items):
    word = input("Search name or student: ").strip().lower()
    found = []
    for item in items.values():
        if word in item.get_name().lower() or word in item.get_borrower().lower():
            found.append(item)
    show_list(found)


def overdue_items(items):
    # Builds a list of items that are overdue; show_list() prints it
    late = []
    for item in items.values():
        if item.is_overdue():
            late.append(item)
    return late


def main():
    items = load_items()
    while True: # keeps the menu running until the user chooses to 0
        print("\n--- Lab Equipment Loans ---")
        print("1. View all items")
        print("2. Add item")
        print("3. Lend item")
        print("4. Return item")
        print("5. Rename item")
        print("6. Search")
        print("7. Show overdue loans")
        print("0. Save and exit")
        choice = input("Choose: ").strip()

        # Each menu option calls a function to handle that option. The functions are defined above.
        if choice == "1":
            show_list(list(items.values()))
        elif choice == "2":
            add_item(items)
        elif choice == "3":
            lend_item(items)
        elif choice == "4":
            return_item(items)
        elif choice == "5":
            rename_item(items)
        elif choice == "6":
            search_items(items)
        elif choice == "7":
            show_list(overdue_items(items))
        elif choice == "0":
            if save_items(items):
                print("Saved. Bye!")
            break
        else:
            print("Please choose 0 to 7.")  #handles wrong menu input

        save_items(items)  # save after every change too


if __name__ == "__main__":
    main()
