"""Definitions of context-features/ (PROTOCOL.md): the coverage criterion and the information measures.

No data is read here: the functions are used by context_features.py and tested by test_features.py.
"""
import math
import random
import re
from collections import Counter


# ---------------------------------------------------------------- coverage (paper, Section 3.2)


def words(s):
    """The text reduced to its words, lower case, with a space at both ends: as W in benchmark-3/empties_fixed.py and
    benchmark-4/empties.py."""
    return " " + " ".join(re.findall(r"\w+", s.lower())) + " "


def annotated_values(labels, field_id, lab2f):
    """The annotated values of a field in one report, as sets of words; empty set = not annotated."""
    out = set()
    for l in labels:
        f = lab2f.get(l["label"])
        if f and f["id"] == field_id and words(l["text"]).strip():
            out.add(words(l["text"]))
    return out


def covered(text, values, kind):
    """True if the text covers the annotated values (single-value field: any of them; list: all of them), False if
    not, None if the field has no annotated value: not annotated is not absent."""
    if not values:
        return None
    t = words(text)
    hit = [v in t for v in values]
    return all(hit) if kind == "list" else any(hit)


# ---------------------------------------------------------------- information, plug-in


def plugin(dist):
    """Entropy in bits of {value: probability}: as plugin() of multi-input-test/run_multi.py."""
    return -sum(p * math.log2(p) for p in dist.values() if p > 0)


def empirical(values):
    c = Counter(values)
    return {k: n / len(values) for k, n in c.items()}


def mi_dists(dists, weights):
    """(H(Y), sum p H(Y|.), I) for distributions with weights, plug-in, I never negative: the same arithmetic as
    decomposition() of run_multi.py, which receives groups of answers instead of distributions."""
    mix = Counter()
    for d, w in zip(dists, weights):
        for k, p in d.items():
            mix[k] += w * p
    h = plugin(mix)
    cond = sum(w * plugin(d) for d, w in zip(dists, weights))
    return h, cond, max(0.0, h - cond)


def mi_x(groups, weights):
    """I(Y;X): every context its own class."""
    return mi_dists([empirical(g) for g in groups], weights)[2]


def classes(groups, weights, f):
    """The distributions of the classes of f: P(y|c) = sum_{x in c} p(x) P(y|x) / p(c), and p(c). The contexts of a
    class are weighted by p(x), never pooled (pooling would weight every context by its number of answers)."""
    pc, num = {}, {}
    for g, w, c in zip(groups, weights, f):
        pc[c] = pc.get(c, 0.0) + w
        acc = num.setdefault(c, Counter())
        for k, p in empirical(g).items():
            acc[k] += w * p
    keys = sorted(pc, key=str)
    return [{k: v / pc[c] for k, v in num[c].items()} for c in keys], [pc[c] for c in keys]


def mi_f(groups, weights, f):
    """I(Y;f(X)) with the classes aggregated by weight."""
    d, w = classes(groups, weights, f)
    return mi_dists(d, w)[2]


def h_f(weights, f):
    pc = Counter()
    for w, c in zip(weights, f):
        pc[c] += w
    return plugin(pc)


def paired_bootstrap(cols, b=4000):
    """95% intervals of the means of several columns over the same reports, resampled together: the same report
    indices for every column. With one column it gives what run.bootstrap gives (Random(0), the same draws and sums)."""
    n = len(cols[0])
    if n < 2:
        return [(float("nan"), float("nan")) for _ in cols]
    rnd = random.Random(0)
    means = [[] for _ in cols]
    for _ in range(b):
        idx = [rnd.randrange(n) for _ in range(n)]
        for m, col in zip(means, cols):
            m.append(sum(col[i] for i in idx) / n)
    return [(sorted(m)[int(0.025 * b)], sorted(m)[int(0.975 * b) - 1]) for m in means]


def shuffle_groups(groups, rnd):
    """The answers of all the contexts shuffled among them, in groups of the same sizes (as run_multi.shuffled_mi)."""
    pool = [v for g in groups for v in g]
    rnd.shuffle(pool)
    out, i = [], 0
    for g in groups:
        out.append(pool[i:i + len(g)])
        i += len(g)
    return out
