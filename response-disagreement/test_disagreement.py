#!/usr/bin/env python3
"""Unit tests of the definitions of PROTOCOL.md (measures.py), with the normalization of the benchmarks (run.py) and,
for the categories of the answers, the criterion of annotation-agreement/ (criterion.py), all imported read-only.

    python3 test_disagreement.py
"""
import importlib.util
import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "annotation-agreement"))
import measures as MS  # noqa: E402

spec = importlib.util.spec_from_file_location("run_test", ROOT / "benchmark-1-2" / "run.py")
run = importlib.util.module_from_spec(spec)
spec.loader.exec_module(run)
import criterion as C  # noqa: E402

C.setup(run)

TEXT = {"id": "bank_name", "type": "text"}
AMOUNT = {"id": "net_assets_current_year_end", "type": "amount"}
LIST = {"id": "trustee_name", "type": "list"}


def norm(field, xs):
    return [run.value(field, x) for x in xs]


def category(field, raw, mentions):
    """The category of one answer with the strict criterion, as response_disagreement.py computes it through
    annotation_agreement.measure (empty from run.value, k from the one-to-one matching)."""
    items = C.returned_items(field, raw)
    ann = [[C.Value(t, None)] for t in mentions]
    s_map, _, _ = C.match(field, items, ann, frozenset())
    return MS.answer_category(field["type"] == "list", run.value(field, raw) == "", len(s_map), len(ann), len(items))


class Disagreement(unittest.TestCase):
    def check(self, values, d):
        self.assertAlmostEqual(MS.disagreement(values), d, places=12)
        self.assertAlmostEqual(MS.disagreement_formula(values), d, places=12)

    def test_cases(self):
        self.check(["a"] * 10, 0)
        self.check(["a"] * 9 + ["b"], 9 / 45)
        self.check(["a"] * 5 + ["b"] * 5, 25 / 45)
        self.check([str(i) for i in range(10)], 1)
        self.check([""] * 10, 0)
        self.check([""] * 8 + ["a"] * 2, 16 / 45)

    def test_normalization(self):
        lists = norm(LIST, [["John Smith", "Ann Lee"], ["ann lee", "JOHN SMITH"]])
        self.assertEqual(MS.disagreement(lists), 0)
        self.assertEqual(MS.disagreement(norm(AMOUNT, ["12,345", "12345.00"])), 0)
        self.assertEqual(MS.disagreement(norm(AMOUNT, ["(500)", "500"])), 1)

    def test_invariant(self):
        self.assertTrue(MS.invariant(["a"] * 10))
        self.assertTrue(MS.invariant([""] * 10))
        self.assertFalse(MS.invariant(["a"] * 9 + ["b"]))
        self.assertTrue(MS.invariant(["x", "x"]))
        self.assertFalse(MS.invariant(["x", "y"]))
        self.assertTrue(MS.invariant(norm(LIST, [["B", "a"], ["A", "b"]])))

    def test_classes(self):
        self.assertEqual([MS.d_class(x) for x in (0, 9 / 45, 0.2, 16 / 45, 0.5, 25 / 45, 1)],
                         ["0", "(0, 0.2]", "(0, 0.2]", "(0.2, 0.5]", "(0.2, 0.5]", "(0.5, 1]", "(0.5, 1]"])


class AnswerCategories(unittest.TestCase):
    def test_single_value(self):
        self.assertEqual(category(TEXT, "", ["Barclays Bank"]), MS.EMPTY)
        self.assertEqual(category(TEXT, "barclays bank", ["Barclays Bank"]), MS.FULL)
        self.assertEqual(category(TEXT, "Lloyds Bank", ["Barclays Bank"]), MS.NO_MATCH)
        self.assertEqual(category(AMOUNT, "12,345.00", ["12345"]), MS.FULL)
        self.assertEqual(category(AMOUNT, "(12,345)", ["12345"]), MS.NO_MATCH)

    def test_lists(self):
        ann = ["John Smith", "Ann Lee"]
        self.assertEqual(category(LIST, [], ann), MS.EMPTY)
        self.assertEqual(category(LIST, ["Ann Lee", "John Smith"], ann), MS.FULL)
        self.assertEqual(category(LIST, ["Ann Lee", "John Smith", "Peter Brown"], ann), MS.FULL_EXTRA)
        self.assertEqual(category(LIST, ["Ann Lee"], ann), MS.PARTIAL)
        self.assertEqual(category(LIST, ["Ann Lee", "Peter Brown"], ann), MS.PARTIAL_EXTRA)
        self.assertEqual(category(LIST, ["Peter Brown"], ann), MS.NO_MATCH)
        self.assertEqual(category(LIST, ["ann lee", "ANN LEE", "John Smith"], ann), MS.FULL)   # duplicates: one item

    def test_inconsistent(self):
        with self.assertRaises(ValueError):
            MS.answer_category(False, True, 0, 1, 1)
        with self.assertRaises(ValueError):
            MS.answer_category(False, False, 0, 1, 0)
        with self.assertRaises(ValueError):
            MS.answer_category(False, False, 1, 1, 2)


class PairCategories(unittest.TestCase):
    def test_invariant(self):
        self.assertEqual(MS.labelled_pair(["x"] * 10, [MS.FULL] * 10), (MS.FULL, None, 10, False))
        self.assertEqual(MS.labelled_pair([""] * 10, [MS.EMPTY] * 10), (MS.EMPTY, None, 0, False))
        self.assertEqual(MS.labelled_pair(["x"] * 10, [MS.FULL] * 9 + [MS.NO_MATCH])[0], MS.INV_MIXED)

    def test_variable(self):
        # the two pairs of the review: 9 full and 1 empty, 1 full and 9 empty
        a = MS.labelled_pair(["x"] * 9 + [""], [MS.FULL] * 9 + [MS.EMPTY])
        b = MS.labelled_pair(["x"] + [""] * 9, [MS.FULL] + [MS.EMPTY] * 9)
        self.assertEqual(a, (MS.VAR_BEST_FULL, MS.VAR_SOME_FULL, 9, True))
        self.assertEqual(b, (MS.VAR_BEST_FULL, MS.VAR_SOME_FULL, 1, True))
        self.assertEqual(MS.labelled_pair(["x", "y"] * 5, [MS.FULL, MS.FULL_EXTRA] * 5),
                         (MS.VAR_BEST_FULL, MS.VAR_ALL_FULL, 10, False))
        self.assertEqual(MS.labelled_pair(["x"] * 5 + [""] * 5, [MS.PARTIAL] * 5 + [MS.EMPTY] * 5),
                         (MS.VAR_BEST_PARTIAL, MS.VAR_NO_FULL, 0, False))
        self.assertEqual(MS.labelled_pair(["x"] * 5 + [""] * 5, [MS.NO_MATCH] * 5 + [MS.EMPTY] * 5),
                         (MS.VAR_BEST_NONE, MS.VAR_NO_FULL, 0, False))

    def test_unlabelled(self):
        self.assertEqual(MS.unlabelled_pair([""] * 10), MS.U_INV_EMPTY)
        self.assertEqual(MS.unlabelled_pair(["x"] * 10), MS.U_INV_NONEMPTY)
        self.assertEqual(MS.unlabelled_pair(["x"] * 9 + ["y"]), MS.U_VAR_NONEMPTY)
        self.assertEqual(MS.unlabelled_pair(["x"] * 9 + [""]), MS.U_VAR_MIXED)


if __name__ == "__main__":
    unittest.main()
