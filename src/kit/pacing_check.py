import ast
import re
import sys


def chunks(t):
    return [p for p in re.split(r"(?<=[.?!])\s+", t.strip()) if p]


def audit_file(path):
    notes = []
    tree = ast.parse(open(path, encoding="utf8").read())
    for fn in ast.walk(tree):
        if isinstance(fn, ast.FunctionDef) and fn.name.startswith("sc"):
            for n in ast.walk(fn):
                if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "nar":
                    if not (n.args and isinstance(n.args[0], ast.Constant) and isinstance(n.args[0].value, str)):
                        notes.append((fn.name, n.lineno, "narration is not a plain string literal"))
                        continue
                    sents = chunks(n.args[0].value)
                    steps = len(n.args) - 1
                    if steps == 0:
                        notes.append((fn.name, n.lineno, "no steps: voice plays on a static screen"))
                    elif steps < len(sents):
                        notes.append((fn.name, n.lineno, "%d sentences but only %d steps: some sentences have no visual change" % (len(sents), steps)))
                    for st in n.args[1:]:
                        for sub in ast.walk(st):
                            if isinstance(sub, ast.Call) and getattr(sub.func, 'id', '') == 'Indicate' and sub.args and isinstance(sub.args[0], ast.Name) and sub.args[0].id in ('title', 'head', 'ttl', 'header'):
                                notes.append((fn.name, n.lineno, 'decorative Indicate on the title is not linked to the words; use still() for a sentence with no visual'))
                    for s in sents:
                        if len(s.split()) > 28:
                            notes.append((fn.name, n.lineno, "sentence over 28 words, split it: " + s[:50]))
    return notes


if __name__ == "__main__":
    bad = 0
    for p in sys.argv[1:]:
        for fn, line, msg in audit_file(p):
            print("PACING %s:%d %s %s" % (p, line, fn, msg))
            bad += 1
    print("pacing notes:", bad)
