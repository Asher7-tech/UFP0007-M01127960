# Lab Equipment Loans

**Module:** UFP0007 Fundamentals of Computing and Software Development
**Option chosen:** Option B - Lab Equipment Loans

A Python program that keeps track of lab equipment that students borrow (laptops and Arduino kits). You can lend and return items, and the program shows which loans are overdue. It uses only the standard Python library, and all the data in it is made up.

## How to run

You need Python 3.7 or newer. Open a terminal in the project folder and run:

```
python3 main.py
```

(On Windows, use `python main.py`.) The menu keeps running until you choose `0`.

## Menu

| Choice | What it does |
|--------|--------------|
| 1 | View all items and their status |
| 2 | Add an item (laptop or Arduino kit) |
| 3 | Lend an item to a student for a number of days |
| 4 | Return an item |
| 5 | Rename an item |
| 6 | Search by item name or student name |
| 7 | Show overdue loans |
| 0 | Save and exit |

The program also saves after every action, so data is kept even if it is closed unexpectedly.

## Loan rules

| Type | Maximum loan |
|------|--------------|
| Laptop | 3 days |
| Arduino kit | 14 days |
| Raspberry Pi kit | 14 days |

A loan is overdue only **after** its due date. An item due today is still on time.

## Files

| File | Purpose |
|------|---------|
| `main.py` | The menu and user input. Run this file. |
| `equipment.py` | The classes: `Equipment` (parent) and `Laptop`, `ArduinoKit`, `RaspberryPiKit` (children) |
| `storage.py` | Saving and loading the data in a CSV file |
| `loans.csv` | The saved data (made-up). Loaded when the program starts. |
| `test_equipment.py` | 18 automated tests (`unittest`) |
| `test_plan.md` | The test plan, with inputs, expected results and actual results |
| `web.py` | Optional extra: a simple web page version (see below) |

## How the code is organised

- **Encapsulation:** each item's data (ID, name, borrower, due date) is private. It can only be changed through methods that check the value, such as `set_name()`, `lend()` and `give_back()`.
- **Inheritance:** `Laptop`, `ArduinoKit` and `RaspberryPiKit` inherit the shared data and loan logic from `Equipment`.
- **Polymorphism:** each child class overrides `kind()` and `max_days()`. The shared `lend()` method calls `self.max_days()` without checking the item's type.
- **Data:** items are stored in a dictionary (ID to item object) and saved as one row per item in `loans.csv`: type, ID, name, borrower, due date. Broken rows are skipped when loading.
- **Wrong input:** invalid menu choices, empty names, bad numbers and invalid dates give a message instead of crashing the program.

## Running the tests

```
python3 -m unittest test_equipment -v
```

All 18 tests should pass. The test plan is in `test_plan.md`.

## Optional web page

```
python3 web.py
```

Then open http://localhost:8000 in a browser. Press `Ctrl+C` in the terminal to stop it. This is an extra and is not needed to use the main program.

