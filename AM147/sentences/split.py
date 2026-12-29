#!/usr/bin/env python3
"""Young & Mohlenkamp's LaTeX -> one numbered sentence per line: L<lecture>.tsv with number, kind (s = text, x = exercise), text.
Usage: split.py <folder with equation.tex linear.tex function.tex differential.tex>
The book: CC BY-NC-SA 4.0, Todd Young and Martin J. Mohlenkamp. Numbers are stable as long as the source is the same."""
import re
import sys
from pathlib import Path

PARTS = "equation linear function differential".split()
KEEP = "\x01"


def clean(t):
    t = re.sub(r"(?<!\\)%.*", "", t)
    t = re.sub(r"\\begin\{(figure|table)\}(.*?)\\end\{\1\}", lambda m: "\n\n" + " ".join(caption(m[2])) + "\n\n", t, flags=re.S)
    t = re.sub(r"\\begin\{(picture|center)\}.*?\\end\{\1\}", " ", t, flags=re.S)
    return t


def unhide(t):
    """Drop \\hide{...}: text the authors keep in the source but do not print."""
    while (i := t.find("\\hide{")) > -1:
        d = 0
        for k in range(i + 5, len(t)):
            d += (t[k] == "{") - (t[k] == "}")
            if not d:
                break
        t = t[:i] + t[k + 1:]
    return t


assert unhide(r"a \hide{b {c} d}e") == "a e"


def caption(t):
    i, out = t.find(r"\caption{"), []
    if i > -1:
        d, j = 0, i + 8
        for k in range(j, len(t)):
            d += (t[k] == "{") - (t[k] == "}")
            if not d:
                out.append(t[j + 1:k])
                break
    return out


def plain(s):
    s = re.sub(r"\\footnote\{((?:[^{}]|\{[^{}]*\})*)\}", r" (\1)", s)
    s = re.sub(r"\\href\{[^}]*\}\{([^}]*)\}|\\programlink\{([^}]*)\}", lambda m: m[1] or m[2], s)
    s = re.sub(r"\\(label|index|vspace|hspace|cite|includegraphics|centerline)\*?(\[[^]]*\])?\{[^{}]*\}", " ", s)
    for _ in range(3):
        s = re.sub(r"\\(emph|textbf|textit|texttt|textsc|mbox|textrm|text)\s*\{([^{}]*)\}", r"\2", s)
    s = re.sub(r"\{\s*\\(em|bf|it|tt|sc|rm)\b\s*([^{}]*)\}", r"\2", s)
    s = re.sub(r"\\(begin|end)\{[a-z*]*\}(\[[^]]*\])?(\{[^{}]*\})*|\\(noindent|medskip|bigskip|smallskip|newpage|clearpage|small|large|normalsize|hfill|quad|sc|em|bf|it|tt|protect|centering)\b", " ", s)
    s = re.sub(r"\\lstinputlisting(\[[^]]*\])?\{[^}]*/([^}/]*)\}", r"⟦\2⟧", s)
    s = re.sub(r"\(?\\ref\{[^}]*\}\)?", "(ref)", s)
    s = s.replace("~", " ").replace(r"\ ", " ").replace("``", '"').replace("''", '"').replace("---", " - ").replace("--", "-").replace(r"\&", "&").replace(r"\%", "%").replace(r"\_", "_")
    return re.sub(r"\s+", " ", s).strip()


def restore(s, kept):
    while KEEP in s:  # a formula can hold a held piece of its own
        s = re.sub(KEEP + r"(\d+)" + KEEP, lambda m: kept[int(m[1])], s)
    return re.sub(r"\s+", " ", s).strip()


def cut(text, code):
    """Cut after . ? ! before a capital or a formula, and after a program before a capital."""
    text = re.sub(rf"(?<=[.?!])([\"')]*)\s+(?=[\"'(]*[A-Z{KEEP}])", r"\1\n", text)
    text = re.sub(rf"({KEEP}(\d+){KEEP})\s+(?=[A-Z])", lambda m: m[1] + ("\n" if m[2] in code else " "), text)
    return text.split("\n")


assert cut(f"See Eq. 3. Then {KEEP}0{KEEP} Next. {KEEP}1{KEEP} holds.", {"0"}) == ["See Eq. 3.", f"Then {KEEP}0{KEEP}", "Next.", f"{KEEP}1{KEEP} holds."]


def sentences(body):
    kept = []

    def hold(x):
        kept.append(x)
        return f"{KEEP}{len(kept) - 1}{KEEP}"
    # code, displayed formulas and inline formulas are held whole, so a full stop inside them ends no sentence
    body = re.sub(r"\\begin\{lstlisting\}(\[[^\n]*\])?(.*?)\\end\{lstlisting\}", lambda m: " " + hold(" ⟦" + " ⏎ ".join(x.rstrip() for x in m[2].strip().splitlines() if x.strip()) + "⟧ ") + " ", body, flags=re.S)
    body = re.sub(r"\\begin\{verbatim\}(.*?)\\end\{verbatim\}", lambda m: hold(" ⟦" + m[1].strip() + "⟧ "), body, flags=re.S)
    body = re.sub(r"\\verb\*?([^a-zA-Z\s])(.*?)\1", lambda m: hold("`" + m[2] + "`"), body)
    body = clean(body)

    def shown(m):
        x = re.sub(r"\\label\{[^}]*\}|\\nonumber|\\hspace\*?\{[^}]*\}", "", m[2]).strip()
        end = re.search(r"[.]\s*(\\\\\s*)?(\\end\{\w+\}\s*)*$", x)
        return " " + hold("$" + re.sub(r"\s+", " ", x) + "$") + (". " if end else " ")
    body = re.sub(r"\\begin\{(equation\*?|align\*?|eqnarray\*?|displaymath|split)\}(.*?)\\end\{\1\}", shown, body, flags=re.S)
    body = re.sub(r"(\\\[)(.*?)\\\]", shown, body, flags=re.S)
    body = re.sub(r"(\$\$)(.*?)\$\$", shown, body, flags=re.S)
    body = re.sub(r"\$(.+?)\$|\\\((.+?)\\\)", lambda m: hold("$" + (m[1] or m[2]).strip() + "$"), body, flags=re.S)
    out, kind = [], "s"
    for block in re.split(r"\n\s*\n|\\item(?:\[[^]]*\])?|(?=\\(?:sub)*section\*?\{)|(?=\\begin\{(?:thm|defn|exercise|enumerate|itemize|list)\})|\\par\b", body):
        head = re.match(r"\s*\\(?:sub)*section\*?\{((?:[^{}]|\{[^{}]*\})*)\}", block)
        if head:
            kind = "x" if "xercise" in head[1] else "s"
            block = block[head.end():]
        one = plain(block)
        one = re.sub(r"\b(i\.e|e\.g|etc|vs|Fig|Eq|cf|resp|pp|p|Dr|approx)\.", lambda m: m[0].replace(".", "\x02"), one)
        for s in cut(one, {str(i) for i, k in enumerate(kept) if k.startswith(" ⟦")}):
            s = restore(s, kept).replace("\x02", ".")
            if re.search(r"[A-Za-z]{2}", re.sub(r"\\[A-Za-z]+|\{usecounter|\{(chapter|exercise)\}|\{\\arabic.*", "", s)):
                out.append((kind, s))
    return out


if __name__ == "__main__":
    src, here, n = Path(sys.argv[1]), Path(__file__).parent, 0
    for part in PARTS:
        text = (src / f"{part}.tex").read_text(encoding="utf-8", errors="replace")
        for chap in re.split(r"(?m)^(?=\\chapter\*?(?:\[[^]]*\])?\{)", text)[1:]:
            m = re.match(r"\\chapter(\*?)(?:\[[^]]*\])?\{((?:[^{}]|\{[^{}]*\})*)\}", chap)
            if not m[1] and "Review" not in m[2]:
                n += 1
                name = f"L{n:02d}"
            else:
                name = "R-" + part
            rows = sentences(unhide(chap[m.end():]))
            (here / f"{name}.tsv").write_text("".join(f"{i}\t{k}\t{s}\n" for i, (k, s) in enumerate(rows, 1)), encoding="utf-8")
            print(name, len(rows), plain(m[2]))
