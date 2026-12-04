# Lab Equipment Loans

**Module:** UFP0007 Fundamentals of Computing and Software Development
**Option chosen:** Option B - Lab Equipment Loans

A Python program that keeps track of lab equipment that students borrow (laptops and Arduino kits). You can lend and return items, and the program shows which loans are overdue. It uses only the standard Python library, and all the data in it is made up.

## How to run

You need Python 3.7 or newer. Open a terminal in the project folder and run:

```
python3 main.py
```
<<<<<<< HEAD

For the marker: how to access and run this project

This project can be reached in two ways. Both contain the same code.

1. The ZIP file (uploaded to My Learning)
Unzip UFP0007_M01127960_Code.zip.
Open a terminal inside the unzipped folder (the one that contains main.py).
Run the program:
python3 main.py

No installation is needed. The program uses only the standard Python library, and Python 3.7 or newer is enough. 4. To run the tests:

python3 -m unittest test_equipment -v

Optional web page: run python3 web.py and open http://localhost:8000.

The program must be run from inside its own folder, because it reads and writes loans.csv there. Using the program changes loans.csv. To get the original sample data back, unzip the file again.

The Github repository
Repository: https://github.com/Asher7-tech/UFP0007-M01127960 (private)
Access: the module leader has been added as a collaborator. Accept the invitation from your GitHub notifications or email, then open the link above while signed in.
To view the commit history: open the repository, then click Commits. The history shows the program being built step by step, with a message on each commit.
To download a copy:
git clone https://github.com/Asher7-tech/UFP0007-M01127960.git
cd UFP0007-M01127960
python3 main.py
To read the history in a terminal: git log --oneline

Only commits made before the deadline (Sunday 6 December 2026) count.

Where to find each part of the marking criteria
Criterion	Where to look
Working program	main.py, storage.py, loans.csv
Classes and objects	equipment.py
Use of GitHub	The commit history, and this README
Testing and debugging	test_plan.md and test_equipment.py
Report	The Word report uploaded separately to My Learning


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
<<<<<<< HEAD


