"""The criterion of recognition of the context test (PROTOCOL.md, "Measures"), shared by the utility score.py, by the
report of test_context.py and by its control of the criterion. Values are normalized with run.py (norm_text,
norm_amount), so that they are judged as in the benchmark.

Version 2 (29 November 2026). The negative control showed three kinds of different values that version 1 judged the
same: postal codes that differ in one character, people with the same surname and different initials, and a role
contained in a wider one ("Chairman" in "Deputy Chairman"). Version 2 adds a rule for each, on top of version 1.

Version 3 (29 November 2026). Some labels of addresses and banks span more than one line of the report ("Horsham\nWest
Sussex"), and agents often answer with one of those lines. Version 2 judged such an answer by the share of the words
of the label it contains, so the same kind of answer was recognized or wrong by the number of words ("Buckfastleigh"
for "Buckfastleigh\nDevon" recognized, "Horsham" for "Horsham\nWest Sussex" wrong). Version 3 recognizes, for the
fields in LINES, an answer equal to one whole line, or to consecutive lines, of the label (split at new lines and
commas), compared after normalization without spaces and with no letter of difference: a tolerance of one letter
accepted "East Sussex" for "Horsham\nWest Sussex".

Version 4 (30 November 2026). A person is compared by surname, taken as the last word once honorifics and letters
after the name are removed; a word missing from those lists became the surname. Three labels of the sample end with
such a word ("A.E.G. de Capell Brooke Esq.", "P A Nicholls MBE MAAT", "Charlotte Cross FCCA BSc IMA"), so "P A
Nicholls" was judged wrong and "MAAT" recognized. Version 4 adds esq, maat and ima to the letters after the name, and
brig to the honorifics ("Brig. A Berry").
"""
import difflib
import re

VERSION = 4
SIMILAR = 0.85           # difflib ratio for two texts that differ only by OCR errors
POSTAL = ("principal_office_postal_code", "independent_examiner_postal_code")
LINES = ("principal_office_street_address", "principal_office_city", "independent_examiner_street_address",
         "independent_examiner_city", "bank_name")
PEOPLE = ("trustee_name", "independent_examiner_name", "named_employee")
ROLES = ("trustee_title",)
OCR = str.maketrans("OILSBZ", "011582")           # characters OCR confuses, read the same way in both values
HONORIFICS = {"mr", "mrs", "ms", "miss", "dr", "rev", "revd", "reverend", "ven", "venerable", "prof", "professor",
              "sir", "dame", "lady", "lord", "cllr", "councillor", "lt", "col", "capt", "captain", "canon", "fr",
              "father", "sister", "brother", "hon", "the", "rt", "right", "brig"}
LETTERS_AFTER = {"fca", "aca", "acca", "fcca", "cta", "cpfa", "obe", "mbe", "cbe", "frcs", "frcp", "mrcp", "bsc",
                 "ba", "ma", "msc", "phd", "jp", "dl", "qc", "kc", "fcie", "cima", "aat", "fmaat", "dcha", "fcma", "cpa",
                 "maat", "ima", "esq"}
MODIFIERS = {"vice", "deputy", "assistant", "co", "joint", "acting", "former", "past", "ex", "interim", "associate"}


def digits(s):
    return re.sub(r"\D", "", s) if isinstance(s, str) else ""


def status(run, ftype, answer, label, field=None):
    """recognized, empty or wrong: the answer of an agent for one field against its labelled value."""
    items = [x for x in (answer if isinstance(answer, list) else [answer]) if isinstance(x, str) and x.strip()]
    if not items:
        return "empty"
    return "recognized" if any(same(run, ftype, x, label, field) for x in items) else "wrong"


def same_v1(run, ftype, x, label):
    if ftype == "amount":                                   # the same digits; the sign is compared apart
        return bool(digits(label)) and digits(x) == digits(label)
    a, b = run.norm_text(x), run.norm_text(label)
    if not a or not b or digits(a) != digits(b):            # a different number is never the same value
        return False
    if difflib.SequenceMatcher(None, a, b).ratio() >= SIMILAR:
        return True
    if difflib.SequenceMatcher(None, a.replace(" ", ""), b.replace(" ", "")).ratio() >= SIMILAR:
        return True
    short, long_ = (a, b) if len(a.split()) <= len(b.split()) else (b, a)
    return f" {short} " in f" {long_} " and 2 * len(short.split()) >= len(long_.split())


def same(run, ftype, x, label, field=None):
    if field in POSTAL:                                     # a postal code: every character counts
        key = lambda s: re.sub(r"[^A-Z0-9]", "", s.upper()).translate(OCR)
        return bool(key(label)) and key(x) == key(label)
    if field in PEOPLE:                                     # a person: surname and first name or initial
        return same_person(run, x, label)
    if field in LINES and same_line(run, x, label):         # one or more whole lines of the label
        return True
    if not same_v1(run, ftype, x, label):
        return False
    if field in ROLES:
        return same_role(run, x, label)
    return True


def same_line(run, x, label):
    """True when the answer equals one whole line, or consecutive lines, of a label written on more than one line (split
    at new lines and commas): normalized, without spaces, with no letter of difference."""
    parts = [p.strip() for p in re.split(r"[\n,]", label) if p.strip()]
    if len(parts) < 2:
        return False
    a = run.norm_text(x).replace(" ", "")
    return bool(a) and any(a == run.norm_text(" ".join(parts[i:j])).replace(" ", "")
                           for i in range(len(parts)) for j in range(i + 1, len(parts) + 1))


def name_parts(run, s):
    """The surname and the given names (or initials) of a person: the part before the first comma or bracket, where
    the letters after the name usually begin, without honorifics and letters after the name."""
    s = re.split(r"[,(]", s, maxsplit=1)[0].split()
    while s and re.sub(r"[^a-z]", "", s[-1].lower()) in LETTERS_AFTER:   # A.C.A., F.C.A. at the end
        s = s[:-1]
    words = [w for w in re.split(r"[\s.]+", run.norm_text(" ".join(s))) if w]
    words = [w for w in words if w not in HONORIFICS and w not in LETTERS_AFTER]
    if not words:
        return "", []
    return words[-1], words[:-1]


def same_person(run, x, label):
    """The same surname (with OCR errors) and, when both values have one, the same first given name: compared as a
    name when both are written in full, as an initial otherwise."""
    if digits(x) != digits(label):
        return False
    sx, gx = name_parts(run, x)
    sl, gl = name_parts(run, label)
    if not sx or not sl or difflib.SequenceMatcher(None, sx, sl).ratio() < SIMILAR:
        return False
    if not gx or not gl:
        return True
    a, b = gx[0], gl[0]
    if len(a) > 1 and len(b) > 1:
        return difflib.SequenceMatcher(None, a, b).ratio() >= SIMILAR
    return a[0] == b[0]


def same_role(run, x, label):
    """A role is not the same as a wider one: no word such as vice or deputy may be in one value and not in the
    other."""
    wx, wl = (set(re.split(r"[\s.()]+", run.norm_text(v))) - {""} for v in (x, label))
    return not ((wx ^ wl) & MODIFIERS)


def sign_differs(run, answer, label):
    """For an amount recognized by its digits: True when the answer and the label have different signs."""
    items = answer if isinstance(answer, list) else [answer]
    neg = lambda s: run.norm_amount(s).startswith("-")
    return any(isinstance(x, str) and digits(x) == digits(label) and neg(x) != neg(label) for x in items)
