# test_equipment.py
# Automated tests for the Lab Equipment Loans program.
# Run:  python3 -m unittest test_equipment -v

import io
import os
import tempfile
import unittest
from unittest.mock import patch
from contextlib import redirect_stdout
from datetime import date, timedelta

from equipment import Equipment, Laptop, ArduinoKit, RaspberryPiKit
from storage import load_items, save_items, row_to_item
from main import ask_int


def quiet(func, *args):
    """Run func but hide the error messages the classes print."""
    with redirect_stdout(io.StringIO()):
        return func(*args)


class TestLending(unittest.TestCase):
    # ----- normal data -----
    def test_01_laptop_lend_normal(self):
        item = Laptop("L1", "Dell")
        self.assertTrue(quiet(item.lend, "Sarah", 3))
        self.assertEqual(item.get_due(), str(date.today() + timedelta(days=3)))

    def test_02_arduino_lend_normal(self):
        item = ArduinoKit("A1", "Uno kit")
        self.assertTrue(quiet(item.lend, "Jack", 10))
        self.assertEqual(item.get_borrower(), "Jack")

    def test_03_raspberry_pi_lend_normal(self):
        item = RaspberryPiKit("R1", "Pi 4 kit")
        self.assertTrue(quiet(item.lend, "Cy", 14))
        self.assertTrue(item.is_on_loan())

    def test_04_return_makes_item_available(self):
        item = Laptop("L1", "Dell")
        quiet(item.lend, "Sarah", 2)
        self.assertTrue(quiet(item.give_back))
        self.assertFalse(item.is_on_loan())

    # ----- boundary data -----
    def test_05_laptop_limit_3_ok_4_rejected(self):
        self.assertTrue(quiet(Laptop("L1", "Dell").lend, "Sarah", 3))
        self.assertFalse(quiet(Laptop("L2", "HP").lend, "Sarah", 4))

    def test_06_kits_limit_14_ok_15_rejected(self):
        self.assertTrue(quiet(ArduinoKit("A1", "Uno").lend, "Jack", 14))
        self.assertFalse(quiet(ArduinoKit("A2", "Mega").lend, "Jack", 15))
        self.assertFalse(quiet(RaspberryPiKit("R1", "Pi").lend, "Cy", 15))

    def test_07_one_day_ok_zero_days_rejected(self):
        self.assertTrue(quiet(Laptop("L1", "Dell").lend, "Sarah", 1))
        self.assertFalse(quiet(Laptop("L2", "HP").lend, "Sarah", 0))

    def test_08_overdue_boundaries(self):
        today = date.today()
        past, due_today, future = Laptop("L1", "a"), Laptop("L2", "b"), Laptop("L3", "c")
        past.load_loan("Sarah", str(today - timedelta(days=1)))
        due_today.load_loan("Jack", str(today))
        future.load_loan("Cy", str(today + timedelta(days=1)))
        self.assertTrue(past.is_overdue())        # one day late
        self.assertFalse(due_today.is_overdue())  # due today is not late
        self.assertFalse(future.is_overdue())
        self.assertFalse(Laptop("L4", "d").is_overdue())  # not on loan

    # ----- invalid data -----
    def test_09_empty_student_rejected(self):
        self.assertFalse(quiet(Laptop("L1", "Dell").lend, "   ", 2))

    def test_10_lend_item_already_on_loan(self):
        item = Laptop("L1", "Dell")
        quiet(item.lend, "Sarah", 2)
        self.assertFalse(quiet(item.lend, "Jack", 1))
        self.assertEqual(item.get_borrower(), "Sarah")

    def test_11_return_item_not_on_loan(self):
        self.assertFalse(quiet(Laptop("L1", "Dell").give_back))

    def test_12_empty_name_rejected(self):
        item = Laptop("L1", "Dell")
        self.assertFalse(quiet(item.set_name, "   "))
        self.assertEqual(item.get_name(), "Dell")

    def test_13_bad_date_in_load_loan_rejected(self):
        item = Laptop("L1", "Dell")
        self.assertFalse(item.load_loan("Ana", "not-a-date"))
        self.assertFalse(item.is_on_loan())

    # ----- classes -----
    def test_14_polymorphism_and_inheritance(self):
        kinds = [Laptop("L1", "a").kind(), ArduinoKit("A1", "b").kind(),
                 RaspberryPiKit("R1", "c").kind()]
        self.assertEqual(kinds, ["Laptop", "Arduino", "Raspberry Pi"])
        self.assertTrue(all(isinstance(i, Equipment) for i in
                            (Laptop("L1", "a"), ArduinoKit("A1", "b"), RaspberryPiKit("R1", "c"))))

    def test_15_private_attribute_not_reachable(self):
        item = Laptop("L1", "Dell")
        # getattr with a string avoids Python mangling the name inside this test class
        with self.assertRaises(AttributeError):
            getattr(item, "__borrower")
        self.assertEqual(item.get_borrower(), "")  # the getter still works


class TestFiles(unittest.TestCase):
    def test_16_save_and_load_round_trip(self):
        pi = RaspberryPiKit("R1", "Pi 4 kit")
        quiet(pi.lend, "Cy", 5)
        items = {"L1": Laptop("L1", "Dell"), "R1": pi}
        path = os.path.join(tempfile.mkdtemp(), "test.csv")
        save_items(items, path)
        loaded = load_items(path)
        self.assertEqual(set(loaded), {"L1", "R1"})
        self.assertIsInstance(loaded["R1"], RaspberryPiKit)
        self.assertEqual(loaded["R1"].get_borrower(), "Cy")
        self.assertEqual(loaded["R1"].get_due(), pi.get_due())

    def test_17_missing_file_gives_empty_list(self):
        self.assertEqual(quiet(load_items, "does_not_exist.csv"), {})

    def test_18_broken_rows_are_skipped(self):
        path = os.path.join(tempfile.mkdtemp(), "bad.csv")
        with open(path, "w", newline="") as f:
            f.write("Laptop,L1,Dell,,\nbroken line\nUnknown,X1,Thing,,\n")
        loaded = load_items(path)
        self.assertEqual(list(loaded), ["L1"])

    def test_19_to_row_has_kind_first(self):
        item = Laptop("L1", "Dell")
        quiet(item.lend, "Sarah", 2)
        row = item.to_row()
        self.assertEqual(row[:4], ["Laptop", "L1", "Dell", "Sarah"])
        self.assertEqual(row[4], item.get_due())

    def test_20_row_to_item_round_trip(self):
        original = RaspberryPiKit("R1", "Pi 4 kit")
        quiet(original.lend, "Cy", 5)
        copy = row_to_item(original.to_row())
        self.assertIsInstance(copy, RaspberryPiKit)
        self.assertEqual(copy.to_row(), original.to_row())

    def test_21_row_to_item_bad_rows_give_none(self):
        self.assertIsNone(row_to_item(["Laptop", "L1"]))               # too short
        self.assertIsNone(row_to_item(["Toaster", "T1", "x", "", ""]))  # unknown kind

    # ----- ask_int (Task 6 step 4) -----
    def test_22_ask_int_valid_and_boundaries(self):
        with patch("builtins.input", return_value="3"):
            self.assertEqual(ask_int("Days: ", 1, 3), 3)   # top of range
        with patch("builtins.input", return_value="1"):
            self.assertEqual(ask_int("Days: ", 1, 3), 1)   # bottom of range

    def test_23_ask_int_letters_and_empty(self):
        for text in ("abc", "", "2.5"):
            with patch("builtins.input", return_value=text):
                self.assertIsNone(quiet(ask_int, "Days: ", 1, 3))

    def test_24_ask_int_out_of_range(self):
        for text in ("0", "4", "-1", "999"):
            with patch("builtins.input", return_value=text):
                self.assertIsNone(quiet(ask_int, "Days: ", 1, 3)) 
if __name__ == "__main__":
    unittest.main()

