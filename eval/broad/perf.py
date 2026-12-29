"""usage: perf.py REPO PROJECT -> json. Median of 5. Run with nothing else busy."""
import json, os, random, statistics as st, subprocess, sys, tempfile, time
from pathlib import Path
root, proj = Path(sys.argv[1]).resolve(), sys.argv[2]
src = str(root / "src") if proj == "invoice" else str(root); env = {**os.environ, "PYTHONPATH": src, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONIOENCODING": "utf-8"}
def t(args, n=5):
    x = []
    for _ in range(n):
        s = time.perf_counter(); p = subprocess.run([sys.executable, *args], env=env, capture_output=True, cwd=d); x.append(time.perf_counter() - s)
        if p.returncode: return None
    return round(st.median(x) * 1000, 1)
d = Path(tempfile.mkdtemp()); o = {}
if proj == "invoice":
    random.seed(1)
    for name, n in (("small", 5000), ("big", 50000)):
        with open(d / f"{name}.csv", "w") as f:
            f.write("invoice,customer,description,quantity,unit_price,tax_rate\n")
            for i in range(n): f.write(f"INV{i // 4},Customer {i // 4 % 500},item,{random.randint(1, 9)},{random.randint(100, 99999) / 100},0.0825\n")
    for c in (["report"], ["customers"], ["top", "10"]):
        a = lambda f: ["-m", "invoice_tools", c[0], f, *c[1:]]
        o[f"ms_{c[0]}_50k"] = t(a("big.csv")); s = t(a("small.csv")); base = t(["-c", "import invoice_tools"], 3)
        if s and o[f"ms_{c[0]}_50k"]: o[f"scaling_{c[0]}"] = round((o[f"ms_{c[0]}_50k"] - base) / max(1, s - base), 2)
    mem = "import tracemalloc,sys,runpy,io;sys.argv=['x','customers','big.csv'];sys.stdout=io.StringIO();tracemalloc.start()\ntry: runpy.run_module('invoice_tools',run_name='__main__')\nexcept SystemExit: pass\nprint(tracemalloc.get_traced_memory()[1]//1024,file=sys.stderr)"
    p = subprocess.run([sys.executable, "-c", mem], env=env, capture_output=True, text=True, cwd=d); o["peak_kb_customers_50k"] = int(p.stderr.split()[-1]) if p.stderr.split() and p.stderr.split()[-1].isdigit() else None
    o["ms_import"] = t(["-c", "import invoice_tools.__main__" if False else "import invoice_tools"])
else:
    b = lambda setup, stmt, n: ["-c", f"import timeit;from boltons import iterutils as i,strutils as s,timeutils as t;{setup};print(min(timeit.repeat({stmt!r},globals=globals(),number={n},repeat=7))/{n}*1e6)"]
    def us(*a):
        p = subprocess.run([sys.executable, *b(*a)], env=env, capture_output=True, text=True, cwd=d); return round(float(p.stdout), 3) if p.stdout.strip() else None
    o["us_human_duration"] = us("0", "t.human_duration(5400,ndigits=1)", 20000); o["us_transfer_rate"] = us("0", "s.transfer_rate(128991,3)", 20000); o["us_bytes2human"] = us("0", "s.bytes2human(128991)", 20000)
    o["us_chunked_10k"] = us("x=['ab']*10000", "i.chunked_by_total(x,100)", 10); o["us_chunked_100k"] = us("x=['ab']*100000", "i.chunked_by_total(x,100)", 3); o["us_chunked_one_big_chunk_20k"] = us("x=['ab']*20000", "i.chunked_by_total(x,10**9)", 3)
    if o["us_chunked_10k"]: o["scaling_chunked"] = round(o["us_chunked_100k"] / o["us_chunked_10k"], 2)
    o["ms_import"] = t(["-c", "import boltons.strutils,boltons.timeutils,boltons.iterutils"])
print(json.dumps(o))
