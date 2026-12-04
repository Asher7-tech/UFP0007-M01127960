# Test Plan - Lab Equipment Loans (Option B)

This plan covers the classes in `equipment.py`, the file handling in `storage.py` and the menu in `main.py`.

- **Part A** has 18 automated tests in `test_equipment.py`. Run them with:
  ```
  python3 -m unittest test_equipment -v
  ```
- **Part B** has 8 menu tests that I ran by typing the input into `main.py`.

Test types: **Normal** (expected input), **Boundary** (values at the edge of what is allowed) and **Invalid** (wrong input that must not crash the program).

"Today" means the date the test is run. The tests that need dates in the past or future build them from today's date, so they give the same result on any day.

**Result: Part A, 18 of 18 passed. Part B, 8 of 8 passed.**

## Part A - Automated tests (`test_equipment.py`)

| # | Type | Test | Input | Expected result | Actual result | Pass/Fail |
|---|------|------|-------|-----------------|---------------|-----------|
| 1 | Normal | Lend a laptop | `Laptop L1`, student "Ana", 3 days | `lend()` returns True; due date is today + 3 days | Returned True; due date was today + 3 days | Pass |
| 2 | Normal | Lend an Arduino kit | `ArduinoKit A1`, student "Ben", 10 days | Returns True; borrower is "Ben" | Returned True; borrower was "Ben" | Pass |
| 3 | Normal | Lend a Raspberry Pi kit | `RaspberryPiKit R1`, student "Cy", 14 days | Returns True; item is on loan | Returned True; item was on loan | Pass |
| 4 | Normal | Return a lent item | Lend a laptop, then `give_back()` | Returns True; item becomes available | Returned True; item was available | Pass |
| 5 | Boundary | Laptop day limit | A laptop lent for 3 days, then another for 4 days | 3 accepted (True); 4 rejected (False) | 3 accepted; 4 rejected with "Days must be from 1 to 3" | Pass |
| 6 | Boundary | Kit day limit | Arduino kit for 14 and 15 days; Raspberry Pi kit for 15 days | 14 accepted; both 15s rejected | 14 accepted; both 15s rejected with "Days must be from 1 to 14" | Pass |
| 7 | Boundary | Minimum days | A laptop lent for 1 day, then another for 0 days | 1 accepted; 0 rejected | 1 accepted; 0 rejected | Pass |
| 8 | Boundary | Overdue dates | Loans due yesterday, today and tomorrow, plus an item not on loan | Only the loan due yesterday is overdue | Only the loan due yesterday was overdue | Pass |
| 9 | Invalid | Empty student name | `lend("   ", 2)` | Returns False with a message | Returned False; "Student name cannot be empty." | Pass |
| 10 | Invalid | Lend an item already on loan | Lend to "Ana", then try to lend to "Ben" | Second lend returns False; borrower stays "Ana" | Returned False; borrower stayed "Ana" | Pass |
| 11 | Invalid | Return an item not on loan | `give_back()` on an available laptop | Returns False with a message | Returned False; "This item is not on loan." | Pass |
| 12 | Invalid | Empty equipment name | `set_name("   ")` on an item named "Dell" | Returns False; name stays "Dell" | Returned False; name stayed "Dell" | Pass |
| 13 | Invalid | Bad date when loading a loan | `load_loan("Ana", "not-a-date")` | Returns False; item not on loan | Returned False; item was not on loan | Pass |
| 14 | Normal | Inheritance and polymorphism | `kind()` on a Laptop, ArduinoKit and RaspberryPiKit | "Laptop", "Arduino", "Raspberry Pi"; all are `Equipment` objects | Matched; all three were `Equipment` objects | Pass |
| 15 | Invalid | Encapsulation | Read the private `__borrower` from outside the class | AttributeError; `get_borrower()` still works | AttributeError raised; getter returned "" | Pass |
| 16 | Normal | Save and load a file | Save a laptop and a lent Pi kit, then load the file | Both items come back with the correct classes, borrower and due date | Items loaded correctly | Pass |
| 17 | Invalid | Missing save file | `load_items("does_not_exist.csv")` | Empty dictionary, no crash | Returned an empty dictionary | Pass |
| 18 | Invalid | Broken rows in the file | A file with one valid row, one broken line and one unknown type | Only the valid row is loaded | Only `L1` was loaded | Pass |

## Part B - Menu tests (typed into `main.py`)

| # | Type | Test | Input | Expected result | Actual result | Pass/Fail |
|---|------|------|-------|-----------------|---------------|-----------|
| M1 | Invalid | Wrong menu choices | `9`, then `abc`, then `0` | Message after each wrong choice; menu keeps running | "Please choose 0 to 7." shown twice; program carried on, then saved and exited | Pass |
| M2 | Invalid | Letters instead of days | Lend item `L2`, student "Ana", days `abc` | Message; no loan made; no crash | "Please enter a whole number."; menu returned | Pass |
| M3 | Invalid | Duplicate item ID | Add item with ID `L2`, which already exists | Message; item not added | "ID is empty or already used."; menu returned | Pass |
| M4 | Normal | Save and exit | Choose `0` | Data saved and program exits | "Saved. Bye!" and the program ended | Pass |
| M5 | Normal | Show overdue loans | Choose `7` with a loan due on 2026-12-02 in the data file | Overdue loan listed with "OVERDUE" | The loan was listed with "OVERDUE" | Pass |
| M6 | Normal | Lend then return | Lend `L2` to "Ana" for 2 days, then return `L2` | "Loan saved" with a due date, then "Item returned." | Due date shown 2 days ahead; "Item returned." | Pass |
| M7 | Invalid | Unknown item ID | Lend item `ZZ` | Message; no crash | "No item with that ID." | Pass |
| M8 | Normal | Search by name | Choose `6`, search "dell" | The matching item is listed | The Dell laptop was listed with its status | Pass |

## Bugs found and fixed

| # | Bug | Cause | How it was found | Fix | Retest |
|---|-----|-------|------------------|-----|--------|
| 1 | `ImportError: cannot import name 'Equipment'` when running `test_equipment.py` | The parent class in `equipment.py` was still called `Item` | The VS Code debugger stopped on line 12 and showed the exception | Renamed `Item` to `Equipment`, and changed `Laptop(Item)` and `ArduinoKit(Item)` to use `Equipment` | All 18 tests pass |
| 2 | `NameError: name 'Equipment' is not defined` (2 tests errored, line 98) | The import line in the test file was missing `Equipment` and `RaspberryPiKit` | The terminal traceback pointed to line 98 | Restored the import line and made sure `RaspberryPiKit` exists in `equipment.py` | All 18 tests pass |
| 3 | `IndentationError` at line 38 of `test_equipment.py` | Tabs and spaces were mixed when the code was copied in | Python reported the exact line | Used "Convert Indentation to Spaces" (4 spaces) in VS Code | File compiles and tests run |
| 4 | `OSError: [Errno 48] Address already in use` when starting `web.py` | An older copy of `web.py` was still running on port 8000 | The debugger's exception popup on the `HTTPServer(...)` line | Found the process with `lsof -i :8000`, stopped it with `kill`, and restarted `web.py` | Page loads at localhost:8000 |
| 5 | Git push failed and the rebase stopped with "Permission denied" | `__pycache__/*.pyc` files had been committed | Git's error messages in the terminal | Ran `git rm -r --cached __pycache__`, added a `.gitignore`, and finished the rebase | Push succeeded, no `__pycache__` on GitHub |