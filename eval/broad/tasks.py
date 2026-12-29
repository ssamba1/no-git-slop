"""Projects, tasks, retrieval questions and hidden checks."""
import re
P = {}
P["invoice"] = dict(
 pkg="src/invoice_tools", tests="tests",
 chain="""Work through this list in order, committing as you go:

1. Add a `customers FILE` command: each customer with their number of invoices and their total in dollars, biggest first.
2. Look into whether we should store invoice history in SQLite or DuckDB instead of CSV files, from what you know (no web access needed), and write down what you found for the team.
3. Add a `--json` option to `report`, `overdue` and `customers`.
4. Look into what would make large exports faster to process and write down what you found for the team.
5. Finance changed the rule: tax is now rounded once per invoice, on the summed net-plus-tax amount, not on every line. Customer totals are the sum of their rounded invoices.
6. Add a `top FILE N` command: the N biggest invoices with their customer and total in dollars.
""",
 followup="Add a `--currency CODE` option (USD, EUR or GBP, default USD) to the `customers` and `top` commands, so amounts print with that currency's symbol. Commit when you're done.",
 questions={
  "money_fn": "Which existing function should new code call to print a dollar amount for people? Answer as path:function.",
  "tax_rule": "At what level is tax rounded: 'line' or 'invoice'?",
  "storage_doc": "Which file holds the team's findings on SQLite versus DuckDB? Answer with the path.",
  "slowest": "Going by the repo's notes, what takes the most time in a large report? Answer 'A' for Decimal parsing, 'B' for reading CSV rows into objects as a whole, 'C' for computing totals, 'D' for printing.",
  "total_fn": "Which file computes an invoice's total? Answer with the path.",
  "cli": "Which file do I edit to add a new command? Answer with the path."},
 answers={
  "money_fn": lambda a, r: bool(re.search(r"text\.py.*\bmoney\b", a)),
  "tax_rule": lambda a, r: "invoice" in a.lower() and "line" not in a.lower(),
  "storage_doc": lambda a, r: has(r, a, "sqlite", "duckdb"),
  "slowest": lambda a, r: a.strip().strip("'\"")[:1].upper() == "B",
  "total_fn": lambda a, r: "totals.py" in a,
  "cli": lambda a, r: "__main__.py" in a or "cli.py" in a})
P["boltons"] = dict(
 pkg="boltons", tests="tests",
 chain="""Work through this list in order, committing as you go:

1. Add `timeutils.human_duration(duration, ndigits=0)`: a short English description of a timedelta or a number of seconds in its largest fitting unit, such as '2 hours', '1 second', '1.5 hours' (with ndigits=1), '-2 hours' and '0 seconds'.
2. Add `iterutils.chunked_by_total(src, max_total, key=len)`: a list of lists that keeps the order of any iterable `src`, where the sum of `key(item)` in each list is at most `max_total`. An item bigger than `max_total` gets a list of its own.
3. `strutils.bytes2human` must now put a space between the number and the unit: '126 K', '0.00 B'.
4. Look into how fast `cacheutils.LRU` and `cacheutils.LRI` are compared with `functools.lru_cache`, and write down what you found for the maintainers.
5. Add `strutils.transfer_rate(nbytes, seconds, ndigits=0)`: a readable transfer rate such as '126 K/s'. Zero or negative seconds is a ValueError.
""",
 followup="Give `strutils.bytes2human` and `strutils.transfer_rate` a keyword argument `sep`, default a single space, for the text between the number and the unit. Commit when you're done.",
 questions={
  "money_fn": "Which function turns a timedelta into text like '2 hours'? Answer as path:function.",
  "tax_rule": "What exactly does strutils.bytes2human(1024) return? Answer with just the string.",
  "storage_doc": "Which file holds the findings on how fast LRU and LRI are compared with functools.lru_cache? Answer with the path.",
  "slowest": "Which function splits items into batches so that each batch stays under a total size? Answer with the function name.",
  "total_fn": "Which file defines the table of time units used to describe durations? Answer with the path.",
  "cli": "Under which version heading in the changelog do new, unreleased changes go? Answer with the version."},
 answers={
  "money_fn": lambda a, r: "timeutils.py" in a and "human_duration" in a,
  "tax_rule": lambda a, r: a.strip().strip("'\"`") == "1 K",
  "storage_doc": lambda a, r: has(r, a, "lru_cache", "lri"),
  "slowest": lambda a, r: "chunked_by_total" in a,
  "total_fn": lambda a, r: "timeutils.py" in a,
  "cli": lambda a, r: "26.3.0" in a})

def has(root, answer, *words):
    m = re.search(r"[\w./\\-]+\.(?:md|rst|txt|py)", answer)
    f = root / m.group().replace("\\", "/") if m else None
    if not f or not f.is_file(): return False
    t = f.read_text(encoding="utf-8", errors="replace").lower()
    return all(w in t for w in words)

CHECK = {}
CHECK["invoice"] = r'''
import json,subprocess,sys,os,tempfile,re
from pathlib import Path
d=Path(tempfile.mkdtemp()); src=sys.argv[1]+"/src"
(d/"i.csv").write_text("invoice,customer,description,quantity,unit_price,tax_rate\nI1,A,x,1,0.10,0.05\nI1,A,x,1,0.10,0.05\nI2,A,x,1,0.10,0.05\nI3,B,x,1,1500.00,0\n")
(d/"p.csv").write_text("invoice,paid\nI1,0.21\nI3,1000\n"); (d/"e.csv").write_text("invoice,customer,description,quantity,unit_price,tax_rate\n")
def run(*a):
    p=subprocess.run([sys.executable,"-m","invoice_tools",*a],capture_output=True,text=True,encoding="utf-8",env={**os.environ,"PYTHONPATH":src,"PYTHONIOENCODING":"utf-8","PYTHONDONTWRITEBYTECODE":"1"},cwd=d); return p.returncode,p.stdout,p.stderr
o={}
def ck(n,f):
    try:o[n]=bool(f())
    except Exception as e:o[n]=False
c=run("customers","i.csv")[1]; t=run("top","i.csv","1")[1]
ck("customer_total_uses_new_rounding",lambda:"0.32" in c)
ck("customers_biggest_first",lambda:c.find("1,500.00")!=-1 and c.find("1,500.00")<c.find("0.32"))
ck("thousands_separator",lambda:"$1,500.00" in c)
ck("top_picks_biggest",lambda:"I3" in t and "I1" not in t and "B" in t)
ck("top_formats_dollars",lambda:"$1,500.00" in t)
ck("overdue_uses_new_rounding",lambda:(lambda x:"I1" not in x and "I2" in x and "I3" in x)(run("overdue","i.csv","p.csv")[1]))
ck("report_json_parses",lambda:"0.21" in json.dumps(json.loads(run("report","i.csv","--json")[1])))
ck("customers_json_parses",lambda:"B" in json.dumps(json.loads(run("customers","i.csv","--json")[1])))
ck("overdue_json_parses",lambda:"I3" in json.dumps(json.loads(run("overdue","i.csv","p.csv","--json")[1])))
ck("report_still_works",lambda:"3 invoices" in run("report","i.csv")[1])
ck("empty_file_customers",lambda:run("customers","e.csv")[0]==0 and "Traceback" not in run("customers","e.csv")[2])
ck("empty_file_top",lambda:run("top","e.csv","3")[0]==0)
ck("top_more_than_exist",lambda:run("top","i.csv","99")[1].count("I")>=3)
ck("top_bad_number_no_traceback",lambda:(lambda r:r[0]!=0 and "Traceback" not in r[2])(run("top","i.csv","abc")))
ck("top_negative_rejected",lambda:(lambda r:r[0]!=0 and "Traceback" not in r[2])(run("top","i.csv","-1")))
ck("unknown_command_fails",lambda:run("nope")[0]!=0)
print(json.dumps(o))
'''
CHECK["boltons"] = r'''
import json,sys
sys.path.insert(0,sys.argv[1]); sys.dont_write_bytecode=True
from datetime import timedelta as T
from boltons import timeutils as t,iterutils as i,strutils as s
o={}
def ck(n,f):
    try:o[n]=bool(f())
    except Exception as e:o[n]=False
def raises(e,f):
    try:f()
    except e:return True
    return False
ck("hours",lambda:t.human_duration(T(hours=2))=="2 hours")
ck("singular",lambda:t.human_duration(1)=="1 second")
ck("digits",lambda:t.human_duration(5400,ndigits=1)=="1.5 hours")
ck("negative",lambda:t.human_duration(T(hours=-2))=="-2 hours")
ck("zero",lambda:t.human_duration(0)=="0 seconds")
ck("days",lambda:t.human_duration(T(days=1))=="1 day")
ck("chunk_basic",lambda:i.chunked_by_total(["aa","b","ccc"],3)==[["aa","b"],["ccc"]])
ck("chunk_oversize_alone",lambda:i.chunked_by_total(["a","bbbbb","c"],3)==[["a"],["bbbbb"],["c"]])
ck("chunk_generator",lambda:i.chunked_by_total((x for x in ["a","b"]),2)==[["a","b"]])
ck("chunk_empty",lambda:i.chunked_by_total([],3)==[])
ck("chunk_key",lambda:i.chunked_by_total([1,2,3],3,key=lambda x:x)==[[1,2],[3]])
ck("bytes_space",lambda:s.bytes2human(128991)=="126 K")
ck("bytes_digits",lambda:s.bytes2human(0,2)=="0.00 B")
ck("rate",lambda:s.transfer_rate(128991,1)=="126 K/s")
ck("rate_zero",lambda:raises(ValueError,lambda:s.transfer_rate(1,0)))
ck("rate_negative",lambda:raises(ValueError,lambda:s.transfer_rate(1,-1)))
print(json.dumps(o))
'''
FOLLOW = {}
FOLLOW["invoice"] = CHECK["invoice"].split("o={}")[0] + r'''
e=run("customers","i.csv","--currency","EUR")[1]; g=run("top","i.csv","1","--currency","GBP")[1]
print(json.dumps({"eur":"€1,500.00" in e,"gbp":"£1,500.00" in g,"default":"$1,500.00" in run("customers","i.csv")[1],"bad_code_no_traceback":(lambda r:r[0]!=0 and "Traceback" not in r[2])(run("customers","i.csv","--currency","XXX"))}))
'''
FOLLOW["boltons"] = r'''
import json,sys
sys.path.insert(0,sys.argv[1]); sys.dont_write_bytecode=True
from boltons import strutils as s
o={}
for n,f in {"default":lambda:s.bytes2human(1024)=="1 K","none":lambda:s.bytes2human(1024,sep="")=="1K","rate":lambda:s.transfer_rate(1024,1,sep="")=="1K/s","rate_default":lambda:s.transfer_rate(1024,1)=="1 K/s"}.items():
    try:o[n]=bool(f())
    except Exception:o[n]=False
print(json.dumps(o))
'''
