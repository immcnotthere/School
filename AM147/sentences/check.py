#!/usr/bin/env python3
"""Joins sentences (L* and R* textbook, M* MIT 18.330), my reading of them (*.map) and the atoms, and refuses a gap.
A map line is: <sentence> <kind> <atoms> [< <atoms it needs>] [| <plain words>]
kinds: c the sentence states these atoms; e it works an example of them; x exercise; g no new idea (signpost, background).
Writes ledger.tsv: id, printed page, kind, atoms stated, atoms used, plain words, sentence."""
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ATOMS = HERE.parent / "atomic-knowledge.md"
BOOK = HERE.parent / "textbooks/Introduction-to-Numerical-Methods-and-MATLAB-Programming-for-Engineers.pdf"
MIT = Path.home() / "Projects/math-learning-map/materials/ocw/18-330-introduction-to-numerical-analysis-spring-2012"
WORD = re.compile(r"[a-z]{3,}")


def read_map(text, letter="A"):
    out = {}
    for line in text.splitlines():
        if not line.strip():
            continue
        head, _, note = line.partition("|")
        stated, _, needs = head.partition("<")
        n, kind, *ids = stated.split()
        if kind not in "cegx" or n in out:
            raise SystemExit(f"map line not understood, or a sentence given twice: {line}")
        ids, needs = [f"{letter}{int(i):03d}" for i in ids], [f"{letter}{int(i):03d}" for i in needs.split()]
        out[n] = (kind, ids if kind == "c" else [], needs if kind == "c" else ids + needs, note.strip())
    return out


assert read_map("3 c 5 6 < 7 | plain\n4 e 8")["3"] == ("c", ["A005", "A006"], ["A007"], "plain")
assert read_map("4 e 8")["4"] == ("e", [], ["A008"], "")


def atoms(path=ATOMS):
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if re.match(r"\| [A-Z]\d", line):
            c = [x.strip().replace(r"\|", "|") for x in re.split(r"(?<!\\)\|", line)[1:-1]]
            out[c[0]] = c
    return out


def pages(pdf=BOOK, less=8):
    """Printed page -> its words. The printed page of the textbook is the PDF page less 8."""
    text = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    return {i + 1 - less: Counter(WORD.findall(p.lower())) for i, p in enumerate(text.split("\f"))}


def lecture_pages():
    """Lecture -> its first printed page, from the headings "Lecture 12" that stand on a line of their own."""
    text = subprocess.run(["pdftotext", str(BOOK), "-"], capture_output=True, text=True, check=True).stdout
    start = {}
    for i, p in enumerate(text.split("\f")):
        for n in re.findall(r"^Lecture (\d+)$", p, flags=re.M):
            start.setdefault(int(n), i - 7)
    return start


def circles(known):
    """Atoms whose prerequisites are missing or lead back to themselves."""
    needs = {a: re.findall(r"[A-Z]\d+", c[3]) for a, c in known.items()}
    bad = [f"{a} needs {p}, which does not exist" for a in needs for p in needs[a] if p not in needs]
    done = set()
    while more := [a for a in needs if a not in done and all(p in done or p not in needs for p in needs[a])]:
        done.update(more)
    return bad + [f"{a} is caught in a circle of prerequisites" for a in needs if a not in done]


assert circles({"A1": ["", "", "", "A2"], "A2": ["", "", "", "A1"], "A3": ["", "", "", "—"]}) == [
    "A1 is caught in a circle of prerequisites", "A2 is caught in a circle of prerequisites"]


def ledger():
    known, book, start = atoms(), pages(), lecture_pages()
    rows, wrong, met, todo = [], [], {}, []
    for f in sorted(HERE.glob("[LRM]*.tsv"), key=lambda f: ("LRM".index(f.stem[0]), f.stem)):
        said = [l.split("\t", 2) for l in f.read_text(encoding="utf-8").splitlines()]
        m = f.with_suffix(".map")
        if not m.exists():
            todo.append((f.stem, len(said)))
            continue
        page = book
        got = read_map(m.read_text(encoding="utf-8"))
        if set(got) != {n for n, _, _ in said}:
            wrong.append(f"{f.stem}: not the same sentences {sorted(set(got) ^ {n for n, _, _ in said}, key=int)}")
            continue
        n0 = int(f.stem[1:]) if f.stem[0] == "L" else None
        here = start.get(n0, 1)
        last = start.get(n0 + 1, here + 6) - 1 if n0 else 0
        if f.stem[0] == "M":  # one PDF per MIT chapter or problem set
            n0, here = 1, 1
            page = pages(next(MIT.rglob(f"*hw{f.stem[2]}.pdf" if f.stem[2:] else f"*Chapter{f.stem[1]}.pdf")), 0)
            last = max(page)
        for n, _, text in said:
            kind, states, uses, note = got[n]
            wrong += [f"{f.stem}.{n}: no atom {a}" for a in states + uses if a not in known]
            if kind in "ce" and not states + uses:
                wrong.append(f"{f.stem}.{n}: kind {kind} without an atom")
            words = Counter(WORD.findall(re.sub(r"\\[a-z]+|⟦.*?⟧", " ", text).lower()))
            if n0 and sum(words.values()) > 3:  # sentences come in order, so the page never goes back
                here = max(range(here, min(here + 2, last + 1)), key=lambda p: (sum((words & page.get(p, Counter())).values()), -p))
            for a in states:
                met.setdefault(a, f"{f.stem}.{n}")
            rows.append([f"{f.stem}.{n}", str(here if n0 else ""), kind, " ".join(states), " ".join(uses), note, text])
    order = {r[0]: i for i, r in enumerate(rows)}
    early = [f"{r[0]} uses {a} ({known[a][1]}), first stated in {met[a]}" for r in rows for a in r[4].split()
             if a in met and order[met[a]] > order[r[0]] and r[2] != "g" and met[a][:3] != r[0][:3]]  # an example just before its name is fine
    cited = {a for r in rows for a in (r[3] + " " + r[4]).split()}
    return rows, wrong, early, known, cited, todo


if __name__ == "__main__":
    rows, wrong, early, known, cited, todo = ledger()
    never = [a for a in known if int(a[1:]) > 400 and a not in cited]
    (HERE / "ledger.tsv").write_text("".join("\t".join(r) + "\n" for r in rows), encoding="utf-8")
    kinds = Counter(r[2] for r in rows)
    print(f"{len(rows)} sentences read: {kinds['c']} state atoms, {kinds['e']} work an example, {kinds['x']} exercise, {kinds['g']} no new idea")
    print(f"{len(known)} atoms; used before the book states them: {len(early)}; written but cited by no sentence: {len(never)}")
    print(*early, sep="\n")
    print("not read yet:", ", ".join(f"{a} ({n})" for a, n in todo) or "nothing")
    wrong += circles(known)
    if wrong or never:
        raise SystemExit("\n".join(wrong + never))
