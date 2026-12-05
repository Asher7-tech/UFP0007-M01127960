# equipment.py
# Classes for the lab equipment that students can borrow.

from datetime import date, timedelta


class Equipment:                  # was: class Item:
    """Parent class for any piece of lab equipment."""

    def __init__(self, item_id, name):
      # Double underscores make these attributes private (encapsulation),
      # so other code can only change them through the methods below.
        self.__item_id = item_id
        self.__name = "Unnamed"
        self.__borrower = ""  # empty text means the item is available
        self.__due = ""       # due date stored as text, e.g. "2026-12-04"
         # Use set_name() so the name is checked even when the object is created
        self.set_name(name)

    # ----- getters -----
    def get_id(self):
        return self.__item_id

    def get_name(self):
        return self.__name

    def get_borrower(self):
        return self.__borrower

    def get_due(self):
        return self.__due

    # ----- setters that check the value -----
    def set_name(self, name):
        name = name.strip() # remove spaces so "   " counts as empty
        if name == "":
            print("Name cannot be empty.")
            return False    # False tells the menu the change failed
        self.__name = name
        return True

    def load_loan(self, student, due):
        # Used when reading the save file
        try:
            date.fromisoformat(due)
        except ValueError:
            return False
        self.__borrower = student
        self.__due = due
        return True

    # ----- methods the child classes change -----
    def kind(self):
        return "Item"

    def max_days(self):
        return 7

    # ----- loan methods -----
    def is_on_loan(self):
        return self.__borrower != ""

    def lend(self, student, days):
        student = student.strip()
        if self.is_on_loan():
            print("This item is already on loan.")
            return False
        if student == "":
            print("Student name cannot be empty.")
            return False
        if days < 1 or days > self.max_days():
            print("Days must be from 1 to", self.max_days())
            return False
        self.__borrower = student
        self.__due = str(date.today() + timedelta(days=days))
        return True

    def give_back(self):
        if not self.is_on_loan():
            print("This item is not on loan.")
            return False
        self.__borrower = ""
        self.__due = ""
        return True

    def is_overdue(self):
        if not self.is_on_loan():
            return False
        return date.fromisoformat(self.__due) < date.today()

         # ----- saving -----
    def to_row(self):
        # The values needed to make this object again, with the kind first.
        # storage.py writes this list as one line of the CSV file.
        return [self.kind(), self.__item_id, self.__name,
                self.__borrower, self.__due]
                
    def __str__(self):
        text = f"{self.get_id():<5} {self.kind():<8} {self.get_name():<20}"
        if self.is_on_loan():
            text += f" {self.__borrower} (due {self.__due})"
            if self.is_overdue():
                text += " OVERDUE"
        else:
            text += " available"
        return text


class Laptop(Equipment):                 # was: class Laptop(Item):
    """Laptops can only be kept for a short time."""

    def kind(self):
        return "Laptop"

    def max_days(self):
        return 3

class ArduinoKit(Equipment):           # was: class ArduinoKit(Item):
    """Arduino kits can be kept for a whole project."""

    def kind(self):
        return "Arduino"

    def max_days(self):
        return 14

class RaspberryPiKit(Equipment):          # was: class RaspberryPiKit(Item):
    """Raspberry Pi kits can be kept for a whole project."""

    def kind(self):
        return "Raspberry Pi"

    def max_days(self):
        return 14