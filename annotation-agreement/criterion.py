"""The strict and the lenient criterion of correspondence and the one-to-one matching (PROTOCOL.md, "Criterion").

Built on context-test/recognition.py (version 4) and on the normalizations of benchmark-1-2/run.py, both used
read-only. The caller passes the module run (run.py) to setup() once.
"""
import ast
import re
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
import sys  # noqa: E402
sys.path.insert(0, str(ROOT / "context-test"))
import recognition  # noqa: E402

run = None


def _date_formats():
    """DATE_FORMATS of range-measure/range_measure.py, read from its text (importing it would load benchmark v4)."""
    tree = ast.parse((ROOT / "range-measure" / "range_measure.py").read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "DATE_FORMATS" for t in node.targets):
            return ast.literal_eval(node.value)
    raise RuntimeError("DATE_FORMATS not found in range-measure/range_measure.py")


DATE_FORMATS = _date_formats()
NUMBER = re.compile(r"-?\d+(\.\d+)?")


def setup(run_module):
    global run
    run = run_module


# ---------------------------------------------------------------- values

def full_date(s):
    """The date, when the normalized value is a full date in one of the formats of range-measure (full_date)."""
    t = run.norm_text(s)
    for f in DATE_FORMATS:
        try:
            return datetime.strptime(t, f)
        except ValueError:
            pass
    return None


def amount(s):
    """(absolute value, negative) from run.norm_amount, or None when the value is not a number."""
    a = run.norm_amount(s)
    if not NUMBER.fullmatch(a):
        return None
    try:
        return Decimal(a.lstrip("-")), a.startswith("-")
    except InvalidOperation:
        return None


def amount_digits(s):
    """The digits of an amount, without a final decimal part made only of zeros (44,788.00 -> 44788)."""
    t = re.sub(r"[.,]0{1,2}(?=\s*\)?\s*$)", "", s.strip())
    return recognition.digits(t)


class Value:
    """An accepted value of an annotated item: the text of the span and, for amounts, its sign, which is negative also
    when the report has the span in brackets or a minus right before it."""

    def __init__(self, text, negative=None):
        self.text = text
        self.negative = negative

    def __repr__(self):
        return f"Value({self.text!r}, negative={self.negative})"


def label_negative(text, start, end, span):
    """The sign of a labelled amount: from the span (minus, brackets, deficit), or from the report around it."""
    a = amount(span)
    neg = bool(a and a[1])
    before, after = text[max(0, start - 3):start], text[end:end + 2]
    around = ("(" in before and ")" in after) or bool(re.search(r"[-–−]\s*$", before))
    return neg or around, (around and not neg)


# ---------------------------------------------------------------- one value against one accepted value

def strict(field, x, v):
    ftype = field["type"]
    if ftype == "amount":
        a, b = amount(x), amount(v.text)
        return bool(a and b) and a[0] == b[0] and a[1] == bool(v.negative)
    if ftype == "date":
        da, db = full_date(x), full_date(v.text)
        if da and db:
            return da == db
    a = run.norm_text(x)
    return bool(a) and a == run.norm_text(v.text)


def lenient(field, x, v):
    if strict(field, x, v):
        return True
    ftype = field["type"]
    if ftype == "amount":
        a, b = amount_digits(x), amount_digits(v.text)
        neg_x = run.norm_amount(x).startswith("-")
        return bool(b) and a == b and neg_x == bool(v.negative)
    if ftype == "date":
        da, db = full_date(x), full_date(v.text)
        if da and db:
            return da == db
    return recognition.same(run, ftype, x, v.text, field["id"])


def sign_differs(field, x, v):
    """Same value (or same digits) of an amount, different sign."""
    if field["type"] != "amount":
        return False
    a, b = amount(x), amount(v.text)
    neg_x = run.norm_amount(x).startswith("-")
    same_value = (bool(a and b) and a[0] == b[0]) or (bool(amount_digits(v.text)) and amount_digits(x) == amount_digits(v.text))
    return same_value and neg_x != bool(v.negative)


# ---------------------------------------------------------------- items and matching

def returned_items(field, raw):
    """The returned items of an answer: the string of a single-value field, the distinct normalized strings of a list
    (the first raw form of each), as run.value treats them. Empty strings are not items."""
    xs = raw if isinstance(raw, list) else [raw]
    out, seen = [], set()
    for x in xs:
        if not isinstance(x, str):
            continue
        n = run.norm_text(x) if field["type"] != "amount" else run.norm_amount(x)
        if n and n not in seen:
            seen.add(n)
            out.append(x)
    if field["type"] != "list":
        out = out[:1] if run.value(field, raw if isinstance(raw, str) else "") else []
    return out


def max_matching(edges, n_left):
    """Maximum bipartite matching by augmenting paths. edges[i]: the right nodes of left node i. Returns {left: right}."""
    match_r = {}

    def augment(i, seen):
        for j in edges[i]:
            if j in seen:
                continue
            seen.add(j)
            if j not in match_r or augment(match_r[j], seen):
                match_r[j] = i
                return True
        return False

    for i in range(n_left):
        augment(i, set())
    return {i: j for j, i in match_r.items()}


def match(field, items, annotated, distinct=frozenset()):
    """One answer against the annotated items of its pair.
    items: returned items (strings); annotated: list of lists of Value (one list per annotated item); distinct: set
    of frozenset({j, k}) of annotated items judged different by hand.
    Returns for each criterion the matching {returned index: annotated index}, and the number of lenient edges taken
    away because they would join again items judged different."""
    se = [[j for j, vs in enumerate(annotated) if any(strict(field, x, v) for v in vs)] for x in items]
    le = [[j for j, vs in enumerate(annotated) if any(lenient(field, x, v) for v in vs)] for x in items]
    removed = 0
    for i in range(len(items)):
        if se[i]:
            keep = [j for j in le[i] if not any(frozenset((j, k)) in distinct for k in se[i])]
            removed += len(le[i]) - len(keep)
            le[i] = keep
    return max_matching(se, len(items)), max_matching(le, len(items)), removed
