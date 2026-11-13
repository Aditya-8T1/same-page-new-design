"""Checks that before.html and after.html say exactly the same thing.

Compares, in order:
  - every word of text on the page (scripts and styles left out),
  - alt text, aria-labels, titles and placeholders,
  - link targets.
CSS can make text look different (capitals, hidden accordion answers) without changing the words,
so this reads the HTML itself, not what happens to be on screen.

    python3 check_words.py before.html after.html
"""
import re
import sys
from difflib import SequenceMatcher
from html.parser import HTMLParser


class Reader(HTMLParser):
    SKIP = {"script", "style", "noscript", "template", "head"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.words, self.labels, self.links = [], [], []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.skip += 1
        a = dict(attrs)
        for k in ("alt", "aria-label", "title", "placeholder"):
            if a.get(k):
                self.labels.append(f"{k}={a[k].strip()}")
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.words += re.findall(r"\S+", data)


def read(path):
    r = Reader()
    r.feed(open(path, encoding="utf-8").read())
    # the <title> lives in <head>; keep it as a label
    m = re.search(r"<title>(.*?)</title>", open(path, encoding="utf-8").read(), re.S)
    if m:
        r.labels.insert(0, "title=" + " ".join(m.group(1).split()))
    return r


def diff(name, a, b):
    if a == b:
        print(f"  {name}: identical ({len(a)} items)")
        return True
    print(f"  {name}: DIFFERENT ({len(a)} vs {len(b)})")
    for op, i1, i2, j1, j2 in SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op != "equal":
            print(f"    {op}: before {a[i1:i2][:12]} -> after {b[j1:j2][:12]}")
    return False


if __name__ == "__main__":
    before, after = read(sys.argv[1]), read(sys.argv[2])
    print(f"Comparing {sys.argv[1]} and {sys.argv[2]}")
    ok = all([
        diff("words on the page", before.words, after.words),
        diff("alt text, labels and titles", before.labels, after.labels),
        diff("link targets", before.links, after.links),
    ])
    print("MATCH: the words are the same." if ok else "NO MATCH")
    sys.exit(0 if ok else 1)
