#!/usr/bin/env python3
"""ECON 114 sources -> numbered sentences, one .tsv per chapter or handout.
Run: python3 -I split.py <folder with the .Rmd chapters> <MIT 14.32 folder>
K files: the Key Concept boxes of the same sections.
B5 B8 B9 B11 B12 B15: Hanck, Arnold, Gerber and Schmelzer, Introduction to Econometrics with R (CC BY-NC-SA 4.0,
github.com/mca91/EconometricsWithR), sections 5.4, 8, 9, 11, 12 and 15.4, prose only: the R code is left out.
N1-N5: MIT 14.32 (spring 2007) recitations 4/13, 4/20, 4/27, 5/4, 5/11. Q0-Q6: its problem sets.
The MIT PDFs lose Greek letters and signs; the .map notes give the true reading where it matters."""
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHORT = re.compile(r"\b(i\.e|e\.g|etc|vs|resp|cf|Eq|Fig|i\.i\.d|et al|w\.r\.t|Prof|Dr|approx|p)\.")


def cut(text):
    kept = []

    def hold(m):
        kept.append(" ".join(m[0].split()))
        return f" \x01{len(kept) - 1}\x01 "
    text = re.sub(r"\$\$.*?\$\$|\\begin\{(align\*?|equation\*?)\}.*?\\end\{\1\}|\$[^$]+?\$", hold, text, flags=re.S)
    text = SHORT.sub(lambda m: m[0].replace(".", "\x02"), " ".join(text.split()))
    out = []
    for s in re.split(r"(?<=[.?!])\s+(?=[A-Z“\"(\x01])|(?<=[.?!][)”])\s+(?=[A-Z])|\s•\s", text):
        while "\x01" in s:
            s = re.sub("\x01(\\d+)\x01", lambda m: kept[int(m[1])], s)
        s = re.sub(r"\s+([.,;:)])", r"\1", " ".join(s.replace("\x02", ".").split()))
        s = re.sub(r"`[^`]*`", lambda m: re.sub(r" ?\$ ?", "$", m[0]), s)  # dat$X in code is no formula
        if len(re.findall(r"[A-Za-z]{3,}", re.sub(r"\$.*?\$", "", s))) < 2 and out and not re.fullmatch(r"\d+\.", s):
            out[-1] += " " + s
        elif s and not re.fullmatch(r"\d+\.", s):  # a list number on its own line
            out.append(s)
    return out


assert cut("We use $a. B$ here, i.e. there. Now $$x = 1. $$ is shown. (See also this.) Done now.") == [
    "We use $a. B$ here, i.e. there.", "Now $$x = 1. $$ is shown.", "(See also this.)", "Done now."]


def book(text):
    text = re.sub(r"^```.*?^```\s*$", "\n\n", text, flags=re.S | re.M)
    text = re.sub(r"<!--.*?-->|<script.*?</script>|<style.*?</style>|<iframe.*?</iframe>", " ", text, flags=re.S)
    text = re.sub(r"`r\s+ttcode\([\"'](.*?)[\"']\)`", r"`\1`", text)
    text = re.sub(r"`r [^`]*`|</?[a-z][^>\n]{0,200}>|\{#[^}]*\}|\{-\}|\[\^[^\]]*\]:?", " ", text)
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"^#+ .*$|^\|.*$|^[-=|+ ]{4,}$|\\(BeginKnitrBlock|EndKnitrBlock)\S*", "\n\n", text, flags=re.M)
    text = text.replace("**", "").replace("\\@ref", "")
    rows = []
    for block in re.split(r"\n\s*\n|\n\s*(?:[-+*]|\d+\.)\s", text):
        block = re.sub(r"(?<!\w)\*(\S[^*\n]*)\*", r"\1", block)
        if re.search(r"[A-Za-z]{3}", block):
            rows += cut(block)
    return rows


def boxes(text):
    """The Key Concept boxes: the book prints them from inside R chunks, with the backslashes doubled."""
    got = re.findall(r"cat\((['\"])\s*<div class = ['\"]keyconcept.*?>(.*?)</div>", text, flags=re.S)
    return [s for _, b in got for s in book(re.sub(r"<h3[^>]*> *(.*?) *</h3>", r"\n\n\1.\n\n", b.replace("\\\\", "\\")))]


def handout(pdf):
    text = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    lines = [" ".join(l.split()) for l in text.replace("\f", "\n").splitlines()]
    skip = re.compile(r"^(Cite as|Massachusetts Institute|OpenCourseWare|Cite$|\d+$)")
    rows, block = [], []
    for l in [*lines, ""]:
        if skip.match(l):
            continue
        if not l or re.match(r"^(?:[A-E]\.|\d+\.|[a-e]\.|i+\.|/\*|proc |)\s?", l) and re.match(r"^(?:[A-E]\. |\d+\. |[a-e]\. |i+\. | )", l):
            if block and re.search(r"[A-Za-z]{3}", " ".join(block)):
                rows += cut(" ".join(block))
            block = []
        block += [l] if l else []
    return rows


if __name__ == "__main__":
    rmd, mit = Path(sys.argv[1]), Path(sys.argv[2])
    todo = []
    for n in (5, 8, 9, 11, 12, 15):
        text = (rmd / f"{n:02d}-ch{n}.Rmd").read_text(encoding="utf-8")
        if n in (5, 15):  # only section 4
            code = re.sub(r"^```.*?^```\s*$", lambda m: re.sub("(?m)^## ", "#. ", m[0]), text, flags=re.S | re.M)
            text = "## " + re.split(r"(?m)^## ", code)[4]
        todo.append((f"K{n}", "s", boxes(text)))
        todo.append((f"B{n}", "s", book(re.split(r"(?m)^## Exercises", text)[0])))
    for i, d in enumerate(("4_13", "4_20", "4_27", "5_4", "5_11"), 1):
        todo.append((f"N{i}", "s", handout(next(mit.rglob(f"*rec_{d}.pdf")))))
    for i in range(7):
        todo.append((f"Q{i}", "x", handout(next(mit.rglob("*ps0_07.pdf" if i == 0 else f"*psy07n0{i}.pdf")))))
    for name, kind, rows in todo:
        (HERE / f"{name}.tsv").write_text("".join(f"{i}\t{kind}\t{s}\n" for i, s in enumerate(rows, 1)), encoding="utf-8")
        print(name, len(rows))
