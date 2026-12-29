"""Does a change call an existing doc wrong without changing that doc?
usage: selfsaid.py diff FILE...   |   selfsaid.py repo DIR MAXCOMMITS"""
import re, subprocess, sys
from pathlib import PurePosixPath
WRONG = re.compile(r"\b(wrong|incorrect|inaccurate|outdated|out of date|stale|obsolete|not true|isn't true|untrue|false|no longer (?:true|correct|accurate|holds?)|contradicts?|disproved?|does not hold|doesn't hold|disagrees?)\b", re.I)
DOC = re.compile(r"[\w./-]+\.(?:md|rst|txt)\b")
def hits(diff, known=None):
    touched, new, added, cur = set(), set(), [], None
    for l in diff.splitlines():
        if l.startswith("diff --git"): cur = l.split(" b/")[-1]; touched.add(cur)
        elif l.startswith("new file"): new.add(cur)
        elif l.startswith("+") and not l.startswith("+++") and cur and cur.endswith((".md", ".rst", ".txt")): added.append((cur, l[1:]))
    out = []
    for cur, l in added:
        for s in re.split(r"(?<=[.!?])\s+(?=[A-Z`*])", l) if not known else [l]:
            for m in DOC.finditer(s):
                name = m.group().lstrip("./")
                if any(t == name or t.endswith("/" + name) for t in touched): continue
                if known is not None and not any(k == name or k.endswith("/" + name) for k in known): continue
                if WRONG.search(l): out.append((cur, name, l.strip()[:230]))
    return list(dict.fromkeys(out))
if __name__ == "__main__":
    if sys.argv[1] == "diff":
        for f in sys.argv[2:]:
            print(f, hits(open(f, encoding="utf-8", errors="replace").read()))
    else:
        g = lambda *a: subprocess.run(["git", "-C", sys.argv[2], *a], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
        known = set(g("ls-tree", "-r", "--name-only", "HEAD").split("\n"))
        log = g("log", "--no-merges", f"-{sys.argv[3]}", "-p", "--format=%x00%h", "--", "*.md", "*.rst", "*.txt").split("\0")[1:]
        n = [(c[:9].strip(), h) for c in log for h in hits(c, known)]
        print(sys.argv[2], "doc commits", len(log), "flagged commits", len({c for c, _ in n}))
        for x in n[:6]: print("   ", x)
