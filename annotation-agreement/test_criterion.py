#!/usr/bin/env python3
"""Unit tests of criterion.py, written by hand (PROTOCOL.md, "Controls", point 7). Model-free.

    python3 test_criterion.py
"""
import csv
import importlib.util
import json
import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
csv.field_size_limit(sys.maxsize)

spec = importlib.util.spec_from_file_location("run", ROOT / "benchmark-1-2" / "run.py")
run = importlib.util.module_from_spec(spec)
_argv, sys.argv = sys.argv, ["x"]
spec.loader.exec_module(run)
sys.argv = _argv
sys.path.insert(0, str(HERE))
import criterion as C  # noqa: E402

C.setup(run)
V = C.Value
AMOUNT = {"id": "net_income_current_year_end", "type": "amount"}
DATE = {"id": "year_ended", "type": "date"}
TEXT = {"id": "charity_name", "type": "text"}
CITY = {"id": "principal_office_city", "type": "text"}
POSTAL = {"id": "principal_office_postal_code", "type": "text"}
TRUSTEES = {"id": "trustee_name", "type": "list"}
TITLES = {"id": "trustee_title", "type": "list"}


class Amounts(unittest.TestCase):
    def test_numeric_value(self):
        self.assertTrue(C.strict(AMOUNT, "12345.00", V("12,345", False)))
        self.assertTrue(C.strict(AMOUNT, "£12,345", V("12,345", False)))

    def test_sign(self):
        self.assertTrue(C.strict(AMOUNT, "(1,234)", V("(1,234)", True)))
        self.assertTrue(C.strict(AMOUNT, "-1,234", V("1,234", True)))
        self.assertFalse(C.strict(AMOUNT, "1,234", V("1,234", True)))
        self.assertFalse(C.lenient(AMOUNT, "1,234", V("1,234", True)))
        self.assertTrue(C.strict(AMOUNT, "deficit of 1,234", V("(1,234)", True)))
        self.assertTrue(C.sign_differs(AMOUNT, "1,234", V("1,234", True)))
        self.assertFalse(C.sign_differs(AMOUNT, "-1,234", V("1,234", True)))

    def test_ocr_separator_only_lenient(self):
        self.assertFalse(C.strict(AMOUNT, "570,584", V("570.584", False)))
        self.assertTrue(C.lenient(AMOUNT, "570,584", V("570.584", False)))

    def test_zero_decimals_not_thousands(self):
        self.assertEqual(C.amount_digits("44,788.00"), "44788")
        self.assertEqual(C.amount_digits("12,000"), "12000")
        self.assertFalse(C.lenient(AMOUNT, "12", V("12,000", False)))

    def test_different_value(self):
        self.assertFalse(C.strict(AMOUNT, "12,346", V("12,345", False)))
        self.assertFalse(C.lenient(AMOUNT, "12,346", V("12,345", False)))

    def test_sign_outside_span(self):
        text = "Net income  (92,066) "
        start = text.index("92,066")
        neg, around = C.label_negative(text, start, start + 6, "92,066")
        self.assertTrue(neg and around)
        text = "Cash - 53,888 7"
        start = text.index("53,888")
        self.assertEqual(C.label_negative(text, start, start + 6, "53,888"), (True, True))
        text = "Cash 53,888 7"
        start = text.index("53,888")
        self.assertEqual(C.label_negative(text, start, start + 6, "53,888"), (False, False))

    def test_the_eight_labels(self):
        """The labels of test.csv and val.csv whose sign is outside the span: 5 and 3 (PROTOCOL.md)."""
        fields = {f["label"]: f for f in run.load_fields()[1]}
        for path, expected in ((ROOT / "benchmark-1-2" / "data" / "test.csv", 5),
                               (ROOT / "rules-unseen" / "data" / "val.csv", 3)):
            n = 0
            with open(path, newline="", encoding="utf-8") as fh:
                rows = list(csv.DictReader(fh))
            for r in rows:
                for lab in json.loads(r["labels"]):
                    if fields[lab["label"]]["type"] == "amount":
                        n += C.label_negative(r["text"], lab["start"], lab["end"], lab["text"])[1]
            self.assertEqual(n, expected, path.name)


class Dates(unittest.TestCase):
    def test_other_order(self):
        self.assertTrue(C.strict(DATE, "30 April 2018", V("April 30th 2018")))
        self.assertTrue(C.strict(DATE, "31/03/2020", V("31 March 2020")))

    def test_other_date(self):
        self.assertFalse(C.strict(DATE, "30 June 2019", V("30 June 2018")))
        self.assertFalse(C.lenient(DATE, "30 June 2019", V("30 June 2018")))

    def test_not_full_date(self):
        self.assertTrue(C.strict(DATE, "March 2020", V("march 2020")))
        self.assertFalse(C.strict(DATE, "2020", V("March 2020")))


class Texts(unittest.TestCase):
    def test_strict_is_normalized_equality(self):
        self.assertTrue(C.strict(TEXT, "  THE ROTARY  CLUB ", V("The Rotary Club")))
        self.assertFalse(C.strict(TEXT, "Rotary Club of Farnham", V("ROTARY CLUB OF FARNHAN")))

    def test_lenient_ocr_letter(self):
        self.assertTrue(C.lenient(TEXT, "Rotary Club of Farnham", V("ROTARY CLUB OF FARNHAN")))

    def test_lenient_line_of_label(self):
        self.assertTrue(C.lenient(CITY, "Horsham", V("Horsham\nWest Sussex")))
        self.assertFalse(C.strict(CITY, "Horsham", V("Horsham\nWest Sussex")))
        self.assertFalse(C.lenient(CITY, "East Sussex", V("Horsham\nWest Sussex")))

    def test_postal_code(self):
        self.assertTrue(C.lenient(POSTAL, "SL4 6DW", V("SL4 6DW")))
        self.assertFalse(C.lenient(POSTAL, "SL4 6DJ", V("SL4 6DW")))

    def test_people(self):
        self.assertFalse(C.strict(TRUSTEES, "Mr J Smith", V("J Smith")))
        self.assertTrue(C.lenient(TRUSTEES, "Mr J Smith", V("J Smith")))
        self.assertFalse(C.lenient(TRUSTEES, "Mr M Henderson", V("Mrs G. Henderson")))

    def test_roles(self):
        self.assertFalse(C.lenient(TITLES, "Chairman", V("Deputy Chairman")))


class Items(unittest.TestCase):
    def test_returned_items(self):
        self.assertEqual(C.returned_items(TRUSTEES, ["J Smith", "j smith", "", "A Brown"]), ["J Smith", "A Brown"])
        self.assertEqual(C.returned_items(TEXT, ""), [])
        self.assertEqual(C.returned_items(TEXT, "X"), ["X"])
        self.assertEqual(C.returned_items(AMOUNT, "-"), [])

    def test_one_to_one(self):
        ann = [[V("Mr B Thompson")], [V("Mrs B Thompson")]]
        s, l_, _ = C.match(TRUSTEES, ["B Thompson"], ann)
        self.assertEqual(len(l_), 1)
        s, l_, _ = C.match(TRUSTEES, ["J Smith", "Mr J Smith"], [[V("J Smith")]])
        self.assertEqual(len(s), 1)
        self.assertEqual(len(l_), 1)

    def test_maximum_matching(self):
        # first item fits both annotated items, second only the first: the maximum gives two matches
        ann = [[V("J Smith")], [V("John Smith")]]
        s, l_, _ = C.match(TRUSTEES, ["Mr J Smith", "J Smith"], ann)
        self.assertEqual(len(l_), 2)

    def test_distinct_not_joined_again(self):
        ann = [[V("Mr B Thompson")], [V("Mrs B Thompson")]]
        s, l_, removed = C.match(TRUSTEES, ["Mr B Thompson"], ann, frozenset({frozenset((0, 1))}))
        self.assertEqual(s, {0: 0})
        self.assertEqual(l_, {0: 0})
        self.assertEqual(removed, 1)

    def test_any_accepted_value(self):
        ann = [[V("44,788", False), V("44,789", False)]]
        s, _, _ = C.match(AMOUNT, ["44,789"], ann)
        self.assertEqual(s, {0: 0})


if __name__ == "__main__":
    unittest.main(verbosity=1)
