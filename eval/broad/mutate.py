"""usage: mutate.py RUN_DIR... Plants up to 24 small bugs in the source lines each run added, one at a time, and counts how many the run's own tests catch. Writes mutation.json."""
import ast, copy, json, os, random, re, shutil, subprocess, sys, tempfile
from pathlib import Path
from tasks import P
from concurrent.futures import ThreadPoolExecutor
PY = str(Path(__file__).resolve().parent / "tools/Scripts/python.exe")
SWAP = {ast.Lt: ast.LtE, ast.LtE: ast.Lt, ast.Gt: ast.GtE, ast.GtE: ast.Gt, ast.Eq: ast.NotEq, ast.NotEq: ast.Eq, ast.Is: ast.IsNot, ast.IsNot: ast.Is, ast.In: ast.NotIn, ast.NotIn: ast.In, ast.Add: ast.Sub, ast.Sub: ast.Add, ast.Mult: ast.Add, ast.Div: ast.Mult, ast.FloorDiv: ast.Mult, ast.And: ast.Or, ast.Or: ast.And}
def mutants(tree, lines):
    for i, n in enumerate(ast.walk(tree)):
        if getattr(n, "lineno", None) not in lines: continue
        if isinstance(n, ast.Compare) and type(n.ops[0]) in SWAP: yield i, "cmp"
        if isinstance(n, (ast.BinOp, ast.BoolOp)) and type(n.op) in SWAP: yield i, "op"
        if isinstance(n, ast.Constant) and type(n.value) in (int, bool): yield i, "const"
        if isinstance(n, ast.Return) and n.value is not None and not (isinstance(n.value, ast.Constant) and n.value.value is None): yield i, "ret"
        if isinstance(n, ast.If): yield i, "if"
def apply(tree, i, k):
    t = copy.deepcopy(tree); n = list(ast.walk(t))[i]
    if k == "cmp": n.ops[0] = SWAP[type(n.ops[0])]()
    elif k == "op": n.op = SWAP[type(n.op)]()
    elif k == "const": n.value = (not n.value) if isinstance(n.value, bool) else n.value + 1
    elif k == "ret": n.value = ast.Constant(None)
    else: n.test = ast.UnaryOp(ast.Not(), n.test)
    return ast.unparse(ast.fix_missing_locations(t))
def one(run):
    run = Path(run).resolve(); r = json.loads((run / "run.json").read_text(encoding="utf-8")); p = P[r["project"]]; d = Path(tempfile.mkdtemp()); shutil.copytree(run / "repo", d / "r", ignore=shutil.ignore_patterns(".git")); root = d / "r"
    tests = ["tests"] if r["project"] == "invoice" else [f"tests/{x.name}" for x in (root / "tests").glob("test_*.py") if re.search("timeutils|iterutils|strutils", x.name)]
    env = {**os.environ, "PYTHONPATH": str((root / p["pkg"]).parent), "PYTHONDONTWRITEBYTECODE": "1"}
    def ok():
        try: return subprocess.run([PY, "-m", "pytest", "-x", "-q", "-p", "no:cacheprovider", *tests], cwd=root, env=env, capture_output=True, timeout=40).returncode == 0
        except subprocess.TimeoutExpired: return False
    diff = subprocess.run(["git", "diff", "-U0", r["base"], "HEAD", "--", p["pkg"]], cwd=run / "repo", capture_output=True, text=True, encoding="utf-8").stdout; f = None; L = {}
    for l in diff.splitlines():
        if l.startswith("+++ b/"): f = l[6:]
        elif (m := re.match(r"@@ .*\+(\d+)(?:,(\d+))?", l)) and f and f.endswith(".py"): L.setdefault(f, set()).update(range(int(m[1]), int(m[1]) + int(m[2] or 1)))
    todo = [(f, i, k) for f, s in L.items() if (root / f).exists() for i, k in mutants(ast.parse((root / f).read_text(encoding="utf-8")), s)]
    n = len(todo); random.Random(7).shuffle(todo); todo = todo[:24]; clean = ok(); caught = 0; missed = []
    for f, i, k in todo if clean else []:
        s = (root / f).read_text(encoding="utf-8"); t = ast.parse(s); (root / f).write_text(apply(t, i, k), encoding="utf-8")
        if ok(): missed.append(f"{f}:{list(ast.walk(t))[i].lineno} {k}")
        else: caught += 1
        (root / f).write_text(s, encoding="utf-8")
    (run / "mutation.json").write_text(json.dumps({"tests_pass_before": clean, "possible": n, "tried": len(todo), "caught": caught, "missed": missed})); shutil.rmtree(d, ignore_errors=True); print(run.name, clean, f"{caught}/{len(todo)} of {n}", flush=True)
with ThreadPoolExecutor(4) as ex: list(ex.map(one, sys.argv[1:]))
