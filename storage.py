# storage.py
# Saving and loading the equipment list to a CSV file.

import csv
from equipment import Laptop, ArduinoKit, RaspberryPiKit

FILE_NAME = "loans.csv"


def make_item(kind, item_id, name):
    # Pick the right class from the text in the file
    if kind == "Laptop":
        return Laptop(item_id, name)
    if kind == "Arduino":
        return ArduinoKit(item_id, name)
    if kind == "Raspberry Pi":
        return RaspberryPiKit(item_id, name)
    return None


def save_items(items, file_name=FILE_NAME):
    try:
        with open(file_name, "w", newline="") as f:
            writer = csv.writer(f)
            for item in items.values():
                row = [item.kind(), item.get_id(), item.get_name(),
                       item.get_borrower(), item.get_due()]
                writer.writerow(row)
        return True
    except OSError:
        print("Could not save the file.")
        return False


def load_items(file_name=FILE_NAME):
    items = {}
    try:
        with open(file_name, "r", newline="") as f:
            for row in csv.reader(f):
                if len(row) != 5:
                    continue  # skip broken lines
                item = make_item(row[0], row[1], row[2])
                if item is None:
                    continue
                if row[3] != "":
                    item.load_loan(row[3], row[4])
                items[item.get_id()] = item
    except FileNotFoundError:
        print("No save file found. Starting with an empty list.")
    except OSError:
        print("Could not read the save file.")
    return items
