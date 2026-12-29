#!/usr/bin/env python3
"""MIT 18.330 (spring 2012) chapters 1-7 -> numbered sentences M1.tsv ... M7.tsv; problem sets 1-8 -> M81.tsv ... M88.tsv.
Run: python3 -I split_mit.py ~/Projects/math-learning-map/materials/ocw/18-330-introduction-to-numerical-analysis-spring-2012
The PDFs lose signs: a sum prints as "N" or "o", epsilon as "f". The .map notes give the true reading where it matters."""
import re
import subprocess
import sys
from pathlib import Path

HEAD = re.compile(r"^(?:\d+|\d\.\d(?:\.\d)?\.? .*|\d\.\d(?:\.\d)?|CHAPTER \d.*|Chapter \d|MIT OpenCourseWare|http://ocw.*|18\.330 Intro.*|Spring 2012|For information about citing.*)$")
SHORT = re.compile(r"\b(i\.e|e\.g|etc|vs|resp|cf|Eq|Fig|w\.r\.t|a\.k\.a|Prof|Dr|no)\.")


def sentences(text):
    text = text.replace("\u00ad\n", "").replace("ﬁ", "fi").replace("ﬂ", "fl").replace("ﬀ", "ff").replace("ﬃ", "ffi").replace("ﬄ", "ffl")
    lines = [l.strip() for l in text.replace("\f", "\n").splitlines()]
    one = " ".join(l for l in lines if l and not HEAD.match(l))
    one = SHORT.sub(lambda m: m[0].replace(".", "\x02"), one).replace(". . .", "\x03")
    one = re.sub(r"\b(Definition|Theorem|Lemma|Example|Corollary) (\d+)\.", "\x04\\1 \\2:", one)
    out = []
    for s in re.split(r"(?<=[.?!\x03])\s+(?=[A-Z“(][a-z]|A |I |We )|(?<=[.?!][)”])\s+(?=[A-Z][a-z]|A )|\s*•\s*|\x04", one):
        s = s.strip().replace("\x02", ".").replace("\x03", "...")
        words = re.findall(r"[A-Za-z]{3,}", s)
        if len(words) < 3 and out:
            out[-1] += " " + s
        elif s:
            out.append(s)
    return out


assert sentences("A sum, i.e. two\nterms, is here. It ends now, fine. x\n\n3\n\n• One more item here") == [
    "A sum, i.e. two terms, is here.", "It ends now, fine. x", "One more item here"]

if __name__ == "__main__":
    for i in range(1, 8):
        pdf = next(Path(sys.argv[1]).rglob(f"*Chapter{i}.pdf"))
        rows = sentences(subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True, check=True).stdout)
        (Path(__file__).parent / f"M{i}.tsv").write_text("".join(f"{n}\ts\t{s}\n" for n, s in enumerate(rows, 1)), encoding="utf-8")
        print(f"M{i}", len(rows))
    for i in range(1, 9):  # the problem sets: one line per question or part
        pdf = next(Path(sys.argv[1]).rglob(f"*hw{i}.pdf"))
        text = " ".join(subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True, check=True).stdout.split("MIT OpenCourseWare")[0].split())
        rows = [q.strip() for q in re.split(r"\s(?=(?:\d\. (?:\(|[A-Z])|\(?[a-f]\) |• ))", text)[1:]]
        (Path(__file__).parent / f"M8{i}.tsv").write_text("".join(f"{n}\tx\t{s}\n" for n, s in enumerate(rows, 1)), encoding="utf-8")
        print(f"M8{i} (problem set {i})", len(rows))
