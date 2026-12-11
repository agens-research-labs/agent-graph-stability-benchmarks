#!/usr/bin/env python3
"""a-graph utility (stdio): receives {"text": ...} and returns {"text": ...} with the OCR text of a sample cleaned of the
characters a model must escape when it copies the text into a JSON answer, which some models fail to do:
  - backslashes are removed;
  - control and private-use characters are removed, except new lines and tabs;
  - straight double quotes become typographic ones, and straight apostrophes become typographic ones.
Nothing else is changed. A message that is already a JSON object or list (the answer of another node, which a node
can take together with the sample) is given back unchanged, since a utility gets every message the node takes.
run.py imports clean() to prepare, in the same way, the messages it builds itself."""
import json
import re
import sys
import unicodedata


def clean(text):
    out = []
    for ch in text:
        if ch == "\\":
            continue
        if ch not in "\n\t" and unicodedata.category(ch) in ("Cc", "Cf", "Co", "Cs", "Cn"):
            continue
        out.append(ch)
    text = "".join(out)
    # a straight quote opens at the start, after a space or an opening bracket, and closes elsewhere
    text = re.sub(r'(^|[\s(\[{])"', "\\1\u201c", text)
    text = text.replace('"', "\u201d")
    return text.replace("'", "\u2019")


def is_json(text):
    try:
        return isinstance(json.loads(text), (dict, list))
    except json.JSONDecodeError:
        return False


def main():
    received = json.loads(sys.stdin.read())
    text = received.get("text")
    if not isinstance(text, str):
        sys.exit("clean.py: the input has no text")
    json.dump({"text": text if is_json(text) else clean(text)}, sys.stdout, ensure_ascii=False)


if __name__ == "__main__":
    main()
