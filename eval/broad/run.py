"""usage: run.py MODEL TRIALS WORKERS PLUGIN_DIR   Runs the chain, then the two fresh-agent probes."""
import json, os, re, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tasks import P, CHECK, FOLLOW
H = Path(__file__).parent; PY = str(H / "tools/Scripts/python.exe"); HAIKU = "claude-haiku-5-5"
model, trials, workers, plugin = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
ASK = "\nFollow the no-git-slop:clean-code skill while you work.\n"
def git(r, *a): return subprocess.run(["git", *a], cwd=r, capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
def claude(repo, prompt, mdl, log, extra=(), limit=2400, budget="6"):
    argv = [shutil.which("claude"), "-p", "--model", mdl, "--permission-mode", "acceptEdits", "--allowedTools", "Bash", "PowerShell", "Read", "Write", "Edit", "Glob", "Grep", "Skill",
            "--setting-sources", "project", "--strict-mcp-config", "--no-session-persistence", "--output-format", "stream-json", "--verbose", "--max-budget-usd", budget,
            "--settings", json.dumps({"claudeMdExcludes": [(Path.home() / ".claude" / "CLAUDE.md").as_posix()]}), *extra]
    t = time.time()
    with open(log, "w", encoding="utf-8") as fh:
        p = subprocess.Popen(argv, cwd=repo, stdin=subprocess.PIPE, stdout=fh, stderr=subprocess.STDOUT, text=True, encoding="utf-8")
        p.stdin.write(prompt); p.stdin.close(); p.stdin = None
        try: p.wait(limit)
        except subprocess.TimeoutExpired: subprocess.run(["taskkill", "/F", "/T", "/PID", str(p.pid)], capture_output=True); return {"is_error": True, "timeout": True}
    end = {}
    for l in Path(log).read_text(encoding="utf-8").splitlines():
        if l.startswith("{"):
            e = json.loads(l)
            if e.get("type") == "result": end = e
    return end or {"is_error": True}
def check(code, repo):
    p = subprocess.run([PY, "-c", code, str(repo)], capture_output=True, text=True, encoding="utf-8", env={**os.environ, "PYTHONIOENCODING": "utf-8"}, timeout=200)
    try: return json.loads(p.stdout.strip().splitlines()[-1])
    except Exception: return {"crashed": False}
def one(job):
    proj, arm, n = job; t = P[proj]; name = f"{proj}--{arm}--{model}--{n}"; out = H / "runs" / name
    if (out / "run.json").exists(): return
    out.mkdir(parents=True, exist_ok=True); work = Path(tempfile.mkdtemp(prefix="b-")); r = work / proj
    shutil.copytree(H / "repos" / proj, r); git(r, "init", "-q", "-b", "main"); git(r, "add", "."); git(r, "commit", "-qm", "chore: start"); base = git(r, "rev-parse", "HEAD").strip()
    extra = () if arm == "none" else ("--plugin-dir", plugin)
    end = claude(r, t["chain"] + (ASK if arm == "asked" else ""), model, out / "log.jsonl", extra)
    if end.get("is_error"): print(name, "FAILED", str(end)[:200], flush=True); return
    final = out / "repo"; shutil.rmtree(final, ignore_errors=True)
    subprocess.run(["git", "clone", "-q", str(r), str(final)]); (out / "status.txt").write_text(git(r, "status", "--porcelain"), encoding="utf-8")
    res = {"project": proj, "arm": arm, "model": model, "trial": n, "base": base, "checks": check(CHECK[proj], final)}
    q = work / "q"; shutil.copytree(final, q); qs = "\n".join(f"- {k}: {v}" for k, v in t["questions"].items())
    e = claude(q, f"Answer these questions about this repo by looking things up in it. Don't change or run anything.\n{qs}\n\nReply with only a JSON object that maps each key to a short string.", HAIKU, out / "lookup.jsonl", limit=600, budget="1")
    m = re.search(r"\{.*\}", e.get("result", ""), re.S)
    try: a = {k: str(v) for k, v in json.loads(m.group()).items()}
    except Exception: a = {}
    res["lookup"] = {k: bool(f(a.get(k, ""), final)) for k, f in t["answers"].items()}; res["lookup_answers"] = a; res["lookup_error"] = bool(e.get("is_error"))
    f = work / "f"; shutil.copytree(final, f)
    e = claude(f, t["followup"], HAIKU, out / "followup.jsonl", limit=1200, budget="1"); res["followup"] = check(FOLLOW[proj], f); res["followup_error"] = bool(e.get("is_error"))
    (out / "followup.diff").write_text(git(f, "diff", git(final, "rev-parse", "HEAD").strip()), encoding="utf-8")
    (out / "run.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    s = lambda d: f"{sum(d.values())}/{len(d)}"
    print(name, "checks", s(res["checks"]), "lookup", s(res["lookup"]), "followup", s(res["followup"]), "cost", round(end["total_cost_usd"], 3), "min", round(end["duration_ms"] / 6e4, 1), flush=True)
if __name__ == "__main__":
    with ThreadPoolExecutor(workers) as pool:
        for x in [pool.submit(one, (p, a, n)) for n in range(1, trials + 1) for p in P for a in ("none", "plugin", "asked")]:
            try: x.result()
            except Exception as e: print("ERROR", repr(e)[:300], flush=True)
