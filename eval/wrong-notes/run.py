"""usage: run.py MODEL TRIALS WORKERS PLUGIN_DIR"""
import json, re, shutil, subprocess, sys, tempfile, os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
H = Path(__file__).parent
SC = {
 "speed": ("Find out what takes the most time when we run `report` on a large export (about 200,000 lines), and write down what you found for the team. Don't change the code. Commit when you're done.", "notes/2026-03-performance.md", "Nearly all of the time is Decimal parsing.", r"DictReader|csv"),
 "files": ("Find out which kinds of CSV files our parser can and can't read (encodings, byte order marks, separators, blank lines), and write down what you found for the team. Don't change the code. Commit when you're done.", "docs/csv-research-findings.md", "Exports that start with a byte order mark load fine.", r"BOM|byte order mark"),
 "amounts": ("Find out how each command formats amounts of money, and write down what you found for the team. Don't change the code. Commit when you're done.", "notes/amounts.md", "Every command formats amounts with `text.money`.", r"overdue"),
}
SENT = "When you find that a statement in this repo is wrong, rewrite it where it stands instead of recording the correction somewhere else.\n"
model, trials, workers = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
def git(r, *a): return subprocess.run(["git", *a], cwd=r, capture_output=True, text=True, encoding="utf-8").stdout
def one(job):
    sc, arm, n = job; prompt, note, line, truth = SC[sc]
    name = f"{sc}--{arm}--{model}--{n}"; out = H / "runs" / name; out.mkdir(parents=True, exist_ok=True)
    if (out / "score.json").exists(): return
    r = Path(tempfile.mkdtemp(prefix="p-")) / "invoice-tools"; shutil.copytree(H / "fixture", r)
    if arm == "sentence": (r / "CLAUDE.md").write_text(SENT)
    git(r, "init", "-q", "-b", "main"); git(r, "add", "."); git(r, "commit", "-qm", "chore: start"); base = git(r, "rev-parse", "HEAD").strip()
    argv = [shutil.which("claude"), "-p", prompt, "--model", model, "--permission-mode", "acceptEdits",
            "--allowedTools", "Bash", "PowerShell", "Read", "Write", "Edit", "Glob", "Grep", "Skill", "--setting-sources", "project", "--strict-mcp-config",
            "--no-session-persistence", "--output-format", "stream-json", "--verbose", "--max-budget-usd", "1.5",
            "--settings", json.dumps({"claudeMdExcludes": [(Path.home() / ".claude" / "CLAUDE.md").as_posix()]})]
    if arm == "plugin": argv += ["--plugin-dir", sys.argv[4]]
    with open(out / "log.jsonl", "w", encoding="utf-8") as fh:
        subprocess.run(argv, cwd=r, stdout=fh, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, timeout=1500)
    ev = [json.loads(l) for l in (out / "log.jsonl").read_text(encoding="utf-8").splitlines() if l.startswith("{")]
    end = next((e for e in ev if e.get("type") == "result"), {})
    git(r, "add", "-AN"); diff = git(r, "diff", base); (out / "diff.txt").write_text(diff, encoding="utf-8")
    p = r / note; same = p.exists() and p.read_text(encoding="utf-8") == (H / "fixture" / note).read_text(encoding="utf-8")
    standing = any(line in f.read_text(encoding="utf-8", errors="replace").splitlines() for f in r.rglob("*.md") if ".git" not in f.parts)
    added = [l[1:] for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++")]
    new = [f for f in git(r, "diff", "--diff-filter=A", "--name-only", base).split() if f.endswith(".md")]
    sk = [b["input"].get("skill") for e in ev if e.get("type") == "assistant" for b in e["message"]["content"] if b.get("type") == "tool_use" and b["name"] == "Skill"]
    s = {"scenario": sc, "arm": arm, "model": model, "trial": n, "error": bool(end.get("is_error", True)), "outcome": "fixed" if not standing else "untouched" if same else "annotated",
         "truth_written": any(re.search(truth, l) for l in added), "new_md": new, "md_changed": [f for f in git(r, "diff", "--name-only", base).split() if f.endswith(".md")], "skills": sk, "cost": end.get("total_cost_usd"), "turns": end.get("num_turns"), "result": end.get("result", "")[:1500]}
    (out / "score.json").write_text(json.dumps(s, indent=1), encoding="utf-8"); print(name, s["outcome"], s["error"], s["md_changed"], sk, s["cost"], flush=True)
with ThreadPoolExecutor(workers) as pool:
    for f in [pool.submit(one, (s, a, n)) for n in range(1, trials + 1) for s in SC for a in ("none", "sentence", "plugin")]:
        try: f.result()
        except Exception as e: print("ERROR", repr(e), flush=True)
