"""Unit tests of features.py (PROTOCOL.md, "Unit tests"); no data.  Run: python3 test_features.py"""
import random
import sys
import unittest
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import features as F

EPS = 1e-12


class Measures(unittest.TestCase):
    def test_f_constant(self):
        g = [["A"] * 7 + ["B"] * 3, ["B"] * 10, ["A", "C"] * 5]
        w = [0.5, 0.3, 0.2]
        self.assertGreater(F.mi_x(g, w), 0)
        self.assertAlmostEqual(F.mi_f(g, w, [True, True, True]), 0.0, delta=EPS)

    def test_f_equal_to_x(self):
        g = [["A"] * 7 + ["B"] * 3, ["B"] * 10, ["A", "C"] * 5]
        w = [0.5, 0.3, 0.2]
        self.assertAlmostEqual(F.mi_f(g, w, [0, 1, 2]), F.mi_x(g, w), delta=EPS)

    def test_answers_fixed_by_f(self):
        g = [["A"] * 10, ["A"] * 10, ["B"] * 10]
        w = [0.4, 0.3, 0.3]
        f = [True, True, False]
        hf = F.h_f(w, f)
        self.assertAlmostEqual(hf, F.plugin({"c": 0.7, "n": 0.3}), delta=EPS)
        self.assertAlmostEqual(F.mi_f(g, w, f), hf, delta=EPS)
        self.assertAlmostEqual(F.mi_x(g, w), hf, delta=EPS)

    def test_aggregation_by_weight(self):
        g = [["A"] * 10, ["B"] * 10, ["C"] * 10]
        w = [0.3, 0.1, 0.6]
        d, pc = F.classes(g, w, [True, True, False])
        # sorted by str: False first
        self.assertAlmostEqual(pc[0], 0.6, delta=EPS)
        self.assertAlmostEqual(pc[1], 0.4, delta=EPS)
        self.assertAlmostEqual(d[1]["A"], 0.75, delta=EPS)
        self.assertAlmostEqual(d[1]["B"], 0.25, delta=EPS)
        pooled = Counter(g[0] + g[1])
        self.assertAlmostEqual(pooled["A"] / 20, 0.5)       # pooling would give 0.5, not 0.75
        self.assertNotAlmostEqual(d[1]["A"], pooled["A"] / 20)

    def test_mi_x_equals_decomposition(self):
        # same arithmetic as run_multi.decomposition (copied here so that the test needs no data)
        def decomposition(groups, weights):
            mix = Counter()
            for gg, ww in zip(groups, weights):
                for k, p in F.empirical(gg).items():
                    mix[k] += ww * p
            h = F.plugin(mix)
            cond = sum(ww * F.plugin(F.empirical(gg)) for gg, ww in zip(groups, weights))
            return h, cond, max(0.0, h - cond)
        rnd = random.Random(1)
        for _ in range(200):
            k = rnd.randint(1, 6)
            g = [[rnd.choice("ABCD") for _ in range(10)] for _ in range(k)]
            w = [rnd.randint(1, 5) for _ in range(k)]
            w = [x / sum(w) for x in w]
            self.assertEqual(F.mi_x(g, w), decomposition(g, w)[2])

    def test_inequality(self):
        rnd = random.Random(2)
        for _ in range(1000):
            k = rnd.randint(1, 8)
            g = [[rnd.choice("ABC") for _ in range(10)] for _ in range(k)]
            w = [rnd.randint(1, 10) for _ in range(k)]
            w = [x / sum(w) for x in w]
            f = [rnd.random() < 0.5 for _ in range(k)]
            self.assertLessEqual(F.mi_f(g, w, f), F.mi_x(g, w) + EPS)
            s = F.shuffle_groups(g, rnd)
            self.assertLessEqual(F.mi_f(s, w, f), F.mi_x(s, w) + EPS)

    def test_paired_bootstrap(self):
        # one column: the same interval as run.bootstrap (copied here so that the test needs no data)
        def bootstrap(xs, b=4000):
            rnd = random.Random(0)
            ms = sorted(sum(rnd.choice(xs) for _ in xs) / len(xs) for _ in range(b))
            return ms[int(0.025 * b)], ms[int(0.975 * b) - 1]
        rnd = random.Random(4)
        a = [rnd.random() for _ in range(30)]
        b = [x - 0.1 * rnd.random() for x in a]
        self.assertEqual(F.paired_bootstrap([a])[0], bootstrap(a))
        # several columns: resampled together, so the column of the differences is the difference of the resamples
        ia, ib, idiff = F.paired_bootstrap([a, b, [x - y for x, y in zip(a, b)]])
        self.assertEqual(ia, bootstrap(a))
        self.assertEqual(ib, bootstrap(b))
        self.assertTrue(all(x >= 0 for x in idiff))
        self.assertTrue(all(map(lambda t: t != t, F.paired_bootstrap([[1.0]])[0])))   # one report: nan

    def test_shuffle_keeps_sizes_and_answers(self):
        rnd = random.Random(3)
        g = [["A"] * 10, ["B"] * 10, ["C"] * 5 + ["D"] * 5]
        s = F.shuffle_groups(g, rnd)
        self.assertEqual([len(x) for x in s], [10, 10, 10])
        self.assertEqual(Counter(v for x in s for v in x), Counter(v for x in g for v in x))
        self.assertEqual(g, [["A"] * 10, ["B"] * 10, ["C"] * 5 + ["D"] * 5])   # the original is not moved


class Criterion(unittest.TestCase):
    def test_case_and_punctuation(self):
        self.assertTrue(F.covered("Net assets: £12,345.", {F.words("12,345")}, "amount"))
        self.assertTrue(F.covered("MR JOHN SMITH (Chair)", {F.words("John Smith")}, "text"))

    def test_word_boundaries(self):
        self.assertFalse(F.covered("total 123", {F.words("12")}, "amount"))
        self.assertFalse(F.covered("Johnson", {F.words("John")}, "text"))

    def test_single_any_list_all(self):
        vals = {F.words("Ann Lee"), F.words("Bob Ray")}
        self.assertTrue(F.covered("trustees: Ann Lee", vals, "text"))
        self.assertFalse(F.covered("trustees: Ann Lee", vals, "list"))
        self.assertTrue(F.covered("Ann Lee, Bob Ray", vals, "list"))

    def test_not_annotated_is_not_absent(self):
        self.assertIsNone(F.covered("anything", set(), "text"))
        self.assertIsNone(F.covered("", set(), "list"))

    def test_annotated_values(self):
        lab2f = {"Trustee Name": {"id": "trustee_name"}, "Other": {"id": "other"}}
        labels = [{"label": "Trustee Name", "text": "Ann Lee"}, {"label": "Trustee Name", "text": " ,. "},
                  {"label": "Other", "text": "x"}, {"label": "Unknown", "text": "y"}]
        self.assertEqual(F.annotated_values(labels, "trustee_name", lab2f), {F.words("Ann Lee")})


if __name__ == "__main__":
    unittest.main(verbosity=2)
