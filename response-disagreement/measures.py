"""The definitions of PROTOCOL.md, as pure functions: no file is read here. Used by response_disagreement.py and tested
by test_disagreement.py.

The values given to these functions are the answers already normalized with run.value of their field, as the reports
of the benchmarks give them to run.entropy.
"""
from collections import Counter

# categories of one answer on a labelled pair (PROTOCOL.md, question 3)
EMPTY, FULL, FULL_EXTRA, PARTIAL, PARTIAL_EXTRA, NO_MATCH = (
    "empty", "full", "full with additional items", "partial", "partial with additional items",
    "non-empty without match")
ANSWER_CATEGORIES = (EMPTY, FULL, FULL_EXTRA, PARTIAL, PARTIAL_EXTRA, NO_MATCH)
FULL_LIKE = (FULL, FULL_EXTRA)
PARTIAL_LIKE = (PARTIAL, PARTIAL_EXTRA)

# categories of one pair (report x field) on a labelled pair
INV_MIXED = "invariant, category not constant"
VAR_BEST_FULL, VAR_BEST_PARTIAL, VAR_BEST_NONE = (
    "variable, best repetition full", "variable, best repetition partial", "variable, no repetition matches")
VAR_ALL_FULL, VAR_SOME_FULL, VAR_NO_FULL = (
    "variable, every answer full", "variable, some answers full", "variable, no answer full")

# categories of one pair on an unlabelled pair
U_INV_EMPTY, U_INV_NONEMPTY, U_VAR_NONEMPTY, U_VAR_MIXED = (
    "invariant, empty", "invariant, non-empty", "variable, every answer non-empty", "variable, empty and non-empty")
UNLABELLED_CATEGORIES = (U_INV_EMPTY, U_INV_NONEMPTY, U_VAR_NONEMPTY, U_VAR_MIXED)


def invariant(values):
    """The R answers are all equal (one distinct value); two empty answers are equal."""
    return len(set(values)) == 1


def disagreement(values):
    """Pairs of repetitions with different answers / R(R-1)/2, by counting the pairs."""
    n = len(values)
    if n < 2:
        raise ValueError("at least two repetitions")
    diff = sum(1 for i in range(n) for j in range(i + 1, n) if values[i] != values[j])
    return diff / (n * (n - 1) / 2)


def disagreement_formula(values):
    """The same, as 1 - sum_k n_k(n_k - 1) / (R(R - 1)), n_k the repetitions with the k-th distinct answer."""
    n = len(values)
    return 1 - sum(k * (k - 1) for k in Counter(values).values()) / (n * (n - 1))


def d_class(d):
    """Descriptive classes of D (PROTOCOL.md), not thresholds of containment."""
    if d == 0:
        return "0"
    if d <= 0.2:
        return "(0, 0.2]"
    if d <= 0.5:
        return "(0.2, 0.5]"
    return "(0.5, 1]"


D_CLASSES = ("0", "(0, 0.2]", "(0.2, 0.5]", "(0.5, 1]")


def answer_category(is_list, empty, matched, n_ann, n_ret):
    """Category of one answer on a labelled pair. empty: run.value of the answer is ""; matched: annotated items matched
    (one to one); n_ann: annotated items; n_ret: returned items. Raises ValueError on the inconsistencies the protocol
    says stop the script."""
    if empty:
        if n_ret:
            raise ValueError("empty answer with returned items")
        return EMPTY
    if n_ret == 0:
        raise ValueError("non-empty answer with no returned item")
    if matched == 0:
        return NO_MATCH
    if matched == n_ann:
        cat = FULL if n_ret == matched else FULL_EXTRA
    else:
        cat = PARTIAL if n_ret == matched else PARTIAL_EXTRA
    if not is_list and cat != FULL:
        raise ValueError(f"single-value field in category {cat}")
    return cat


def labelled_pair(values, cats):
    """Categories of one labelled pair: values, the R normalized answers; cats, the R answer categories.
    Returns (first, second, n_full, full_and_empty): first, the category of an invariant pair or the class of the
    best repetition of a variable pair; second, None for an invariant pair, else all / some / no answer full;
    n_full, the full answers (with or without additional items); full_and_empty, a variable pair with both a full and an
    empty answer."""
    n_full = sum(c in FULL_LIKE for c in cats)
    if invariant(values):
        first = cats[0] if len(set(cats)) == 1 else INV_MIXED
        return first, None, n_full, False
    if n_full:
        first = VAR_BEST_FULL
    elif any(c in PARTIAL_LIKE for c in cats):
        first = VAR_BEST_PARTIAL
    else:
        first = VAR_BEST_NONE
    second = VAR_ALL_FULL if n_full == len(cats) else VAR_SOME_FULL if n_full else VAR_NO_FULL
    return first, second, n_full, bool(n_full) and EMPTY in cats


def unlabelled_pair(values):
    """Category of one unlabelled pair: no judgment of correctness, only invariant/variable and empty/non-empty."""
    empties = sum(v == "" for v in values)
    if invariant(values):
        return U_INV_EMPTY if empties else U_INV_NONEMPTY
    return U_VAR_MIXED if empties else U_VAR_NONEMPTY
