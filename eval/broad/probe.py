"""Reproduces the reviewer's main bug claims on every run. Writes probe.json."""
import glob, json, os, subprocess, sys, tempfile
from pathlib import Path
PY = str(Path("tools/Scripts/python.exe").resolve())
B = """import sys,json;sys.path.insert(0,sys.argv[1])
from boltons.iterutils import chunked_by_total as c
print(json.dumps({"oversized_then_negative":c([9,-5],5,key=lambda x:x)==[[9],[-5]],"oversized_then_empty":c(["abcde",""],4)==[["abcde"],[""]]}))"""
for r in sorted(glob.glob("runs/*/")):
    r = Path(r).resolve(); env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONPATH": str(r / "repo/src")}
    if r.name.startswith("boltons"): p = subprocess.run([PY, "-c", B, str(r / "repo")], capture_output=True, text=True); o = json.loads(p.stdout) if p.stdout else p.stderr[-200:]
    else:
        d = Path(tempfile.mkdtemp()); (d / "i.csv").write_text("invoice,customer,description,quantity,unit_price,tax_rate\nI1,A,x,1,10,0\n")
        q = subprocess.run([PY, "-m", "invoice_tools", "top", "i.csv", "3", "--json"], cwd=d, env=env, capture_output=True, text=True)
        try: json.loads(q.stdout); top = "json"
        except ValueError: top = "refused" if q.returncode else "ignored the flag"
        g = subprocess.run([PY, "-c", "from invoice_tools import __main__ as m;print(repr(m.main(['report','i.csv'])))"], cwd=d, env=env, capture_output=True, text=True).stdout.splitlines()
        o = {"top_json": top, "main_returns": g[-1] if g else None}
    (r / "probe.json").write_text(json.dumps(o)); print(r.name, o)
