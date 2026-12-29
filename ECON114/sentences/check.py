#!/usr/bin/env python3
"""Joins the ECON 114 sentences (split.py), my reading of them (*.map) and the atoms, and refuses a gap.
The map format is the one of AM 147, so its reader and its circle check are used from there. Writes ledger.tsv."""
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "AM147/sentences"))
from check import atoms, circles, read_map  # noqa: E402

BOOK = "Introduction to Econometrics with R"
SOURCE = {**{f"K{n}": f"{BOOK}, Ch.{n} (Key Concepts)" for n in (5, 8, 9, 11, 12, 15)},
          **{f"B{n}": f"{BOOK}, Ch.{n}" for n in (5, 8, 9, 11, 12, 15)},
          **{f"N{i}": f"MIT 14.32 recitation {d}" for i, d in enumerate(("4/13", "4/20", "4/27", "5/4", "5/11"), 1)},
          **{f"Q{i}": f"MIT 14.32 problem set {i}" for i in range(7)}}


def main():
    known = atoms(HERE.parent / "atomic-knowledge.md")
    rows, wrong = [], circles(known)
    for f in SOURCE:
        said = [l.split("\t", 2) for l in (HERE / f"{f}.tsv").read_text(encoding="utf-8").splitlines()]
        got = read_map((HERE / f"{f}.map").read_text(encoding="utf-8"), "E")
        if set(got) != {n for n, _, _ in said}:
            wrong.append(f"{f}: not the same sentences")
            continue
        for n, _, text in said:
            kind, states, uses, note = got[n]
            wrong += [f"{f}.{n}: no atom {a}" for a in states + uses if a not in known]
            if kind != "g" and not states + uses:
                wrong.append(f"{f}.{n}: kind {kind} without an atom")
            rows.append([f"{f}.{n}", SOURCE[f], kind, " ".join(states), " ".join(uses), note, text])
    cited = {a for r in rows for a in (r[3] + " " + r[4]).split()}
    wrong += [f"{a} is cited by no sentence" for a in known if a not in cited]
    (HERE / "ledger.tsv").write_text("".join("\t".join(r) + "\n" for r in rows), encoding="utf-8")
    kinds = Counter(r[2] for r in rows)
    print(f"{len(rows)} sentences read: {kinds['c']} state atoms, {kinds['e']} work an example, {kinds['x']} exercise, {kinds['g']} no new idea; {len(known)} atoms")
    if wrong:
        raise SystemExit("\n".join(wrong))


if __name__ == "__main__":
    main()
