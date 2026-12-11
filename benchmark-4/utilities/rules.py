#!/usr/bin/env python3
"""a-graph utility (stdio): receives {"text": <the cleaned report>} and returns {"text": ...} with only the lines that the
keyword rule of an agent selects, in the order of the report. The arguments are one or more rules (see RULES below):
with one, the text is its lines; with more, the lines of each, preceded by its name, as section.py of benchmark 2 gives
the sections (benchmark-1-2/utilities/section.py). No selected line becomes "(nothing)". A message that is already a JSON object or list (the answer of another node, which
a node can take together with the report) is given back unchanged, since a utility gets every message the node takes.

The rules start from those of keyword-rules/keyword_rules.py (notes, section 7) and were corrected after reading, model
free, the labelled values they missed in the 108 reports (4 December 2026):
- addresses: a postcode is also found when OCR changed a digit into a letter (O, I, l, S) or broke its spaces, if it
  keeps at least one real digit; the address may start up to 6 lines above the postcode (it was 4);
- finances: more words for the totals; lines of numbers only, up to 4 lines below a keyword line, are taken too;
- identity: the first 10 lines (it was 5); more words; the 2 lines below each keyword line;
- people: one rule per kind of field (examiner, trustees, donors and employees) instead of one list of words;
  `people` is the union of the three, for the graph with one agent for the group;
- texts: unchanged (texts6).
"""
import json
import re
import sys

I = re.I
PC = r'\b[A-Z]{1,2}\d[A-Z\d]? ?\d[A-Z]{2}\b'
PC_OCR = r'[A-Z]{1,2} *[\dOIl] *[\dA-Z]? *[\dOIlS] *[A-Z]{2}\b'
AMT = r'\d[\d,]*\d|\(\s*\d'
NUMBERS_ONLY = r'^[\s£$\-–()\d.,]*\d[\s£$\-–()\d.,]*$'
YEARS = r'^\W*(£\W*)?((19|20)\d\d|£)(\W+((19|20)\d\d|£|notes?))*\W*$'
IDENTITY = (r'charit\w* (registration |registered )?(no|number)|registered (charity )?(no|number)'
            r'|company (registration |registered )?(no|number)|reg\w*\.? ?no|charity no|(year|period) (ended|ending)'
            r'|\bbank\b|\bbankers?\b|period end|charity commission\w*\W+(no|number)|registered charity|registration number'
            r'|investment (managers?|advis\w+)')
FINANCES = (r'cash|bank|net assets|total funds|funds (carried|at)|net (income|expenditure|movement|incoming|outgoing)'
            r'|surplus|deficit|balance|net current assets|excess of|reserves|carried forward|brought forward'
            r'|total capital|total income|total assets less')
EXAMINER = (r'to be reached|independent examiner|examiner|auditors?\b|chartered (certified )?accountants?'
            r'|reporting accountant|scrutineer|statutory auditor|for and on behalf of')
QUALIFICATION = r'\b(F?CA|F?CCA|ACIB|AAT|ACMA|FCMA|CPFA|ICAEW|LLP|Ltd|Limited|& Co)\b'
TRUSTEES_HEADING = r'\b(trustees?|directors?|council members|committee( members)?|governors?|officers|management committee)\b'
TITLE = r'\b(chair\w*|treasurer|secretary|president|vice[- ]\w+|clerk|proprietor|founder|patron)\b'
DONOR = (r'donat\w*|grants?\b|thank\w*|funded|funding|support(ed|ers)?|sponsor\w*|gift|legacy|bequest|trust\b'
         r'|foundation|lottery')
EMPLOYEE = r'staff|employ\w*|manager|coordinator|co-ordinator|leader|administrator|worker|assistant|clerk|officer|director'
TEXTS = (r'objects?\b|objectives?|activit|purposes?|basis of (preparation|accounting)|prepared (under|in accordance|on)'
         r'|accounting policies|event|project|fundrais|appeal|festival|fair\b|concert|walk|run\b|quiz|dinner|ball\b')


def select(L, agent):
    n = len(L)

    def m(p, fl=I):
        return {i for i, x in enumerate(L) if re.search(p, x, fl)}

    def around(S, up, down=0):
        return {j for i in S for j in range(max(0, i - up), min(n, i + down + 1))}

    def block(S, maxlen, maxn, blanks):
        # from each line of S, the next lines while they are short (a signature, a list of names), at most maxn lines;
        # it stops at a longer line or after more than `blanks` empty lines in a row
        out = set()
        for i in S:
            out.add(i)
            empty = 0
            for j in range(i + 1, min(n, i + maxn + 1)):
                x = L[j].strip()
                if not x:
                    empty += 1
                    if empty > blanks:
                        break
                    continue
                empty = 0
                if len(x) > maxlen:
                    break
                out.add(j)
        return out

    def examiner():
        return block(m(EXAMINER), 70, 14, 2) | around(m(QUALIFICATION, 0), 1, 1)

    def trustees():
        headings = {i for i in m(TRUSTEES_HEADING) if len(L[i].strip()) <= 45}
        return block(headings, 100, 40, 3) | around(m(TITLE), 1, 1)

    def others():
        return around(m(DONOR), 0, 1) | around(m(EMPLOYEE), 1, 2)

    if agent == 'identity':
        return around(m(IDENTITY), 0, 2) | set(range(min(n, 10)))
    if agent == 'addresses':
        ocr = {i for i, x in enumerate(L) if any(re.search(r'\d', t) for t in re.findall(PC_OCR, x))}
        return around(m(PC, 0) | ocr, 6)
    if agent == 'finances':
        keyword = m(FINANCES)
        numbers = m(NUMBERS_ONLY, 0)
        years = m(YEARS)
        S = {i for i in keyword if re.search(AMT, L[i])}
        S |= {j for i in keyword for j in range(i + 1, min(n, i + 5)) if j in numbers}
        return S | ({max([y for y in years if y < i], default=-1) for i in S} - {-1})
    if agent == 'texts':
        return around(m(TEXTS), 0, 6)
    if agent == 'examiner':
        return examiner()
    if agent == 'trustees':
        return trustees()
    if agent == 'others':
        return others()
    if agent == 'people':
        return examiner() | trustees() | others()
    raise ValueError(agent)


RULES = ['identity', 'addresses', 'finances', 'texts', 'people', 'examiner', 'trustees', 'others']


def text_for(text, agent):
    lines = text.splitlines()
    return "\n".join(lines[i] for i in sorted(select(lines, agent)))


def is_json(text):
    try:
        return isinstance(json.loads(text), (dict, list))
    except json.JSONDecodeError:
        return False


def main():
    keys = sys.argv[1:]
    if not keys or any(k not in RULES for k in keys):
        sys.exit(f"rules.py: give one or more rules of {RULES}")
    received = json.loads(sys.stdin.read())
    text = received.get("text")
    if not isinstance(text, str):
        sys.exit("rules.py: the input has no text")
    if is_json(text):
        out = text
    else:
        parts = [text_for(text, k).strip() or "(nothing)" for k in keys]
        out = parts[0] if len(keys) == 1 else "\n\n".join(f"{k.upper()}:\n{t}" for k, t in zip(keys, parts))
    json.dump({"text": out}, sys.stdout, ensure_ascii=False)


if __name__ == "__main__":
    main()
