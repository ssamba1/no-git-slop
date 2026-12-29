"""usage: measure.py RUN_DIR...   Writes metrics.json in each run dir: {metric: {"start": x, "end": y}} or a number."""
import ast, collections, json, math, os, re, statistics as st, subprocess, sys, tempfile, tokenize, io
from pathlib import Path
from tasks import P
H = Path(__file__).parent; T = H / "tools/Scripts"; ENV = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE": "1", "NO_COLOR": "1"}
def sh(a, cwd=None, t=170):
    try: p = subprocess.run([str(x) for x in a], cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace", env=ENV, timeout=t); return p.stdout
    except subprocess.TimeoutExpired: return ""
def js(s, d):
    try: return json.loads(s)
    except Exception: return d
def gini(x):
    x = sorted(x); n = len(x); s = sum(x)
    return round(2 * sum((i + 1) * v for i, v in enumerate(x)) / (n * s) - (n + 1) / n, 4) if n and s else 0
mean = lambda x: round(st.fmean(x), 3) if x else 0
WORDS = set("a an the of to in for and or is are be on by with as at from that this it its if not no".split())
JUNK = re.compile(r"(\.bak|\.orig|\.tmp|\.log|~)$|(^|/)(tmp|scratch|debug|test_output|old|backup)[^/]*$|(_v\d+|_final|_new|_old|_copy|FINAL|SUMMARY|REPORT|NOTES)\.\w+$")

def code(root, pkg, tests):
    m = {}; files = sorted((root / pkg).rglob("*.py")); trees = {}; text = {}
    for f in files:
        text[f] = f.read_text(encoding="utf-8", errors="replace")
        try: trees[f] = ast.parse(text[f])
        except SyntaxError: m["syntax_error_files"] = m.get("syntax_error_files", 0) + 1
    m.setdefault("syntax_error_files", 0)
    lines = [l for t in text.values() for l in t.splitlines()]
    m["source_files"] = len(files); m["source_lines"] = len(lines); m["blank_line_share"] = round(sum(not l.strip() for l in lines) / max(1, len(lines)), 4)
    m["comment_lines"] = sum(l.strip().startswith("#") for l in lines); m["longest_line"] = max(map(len, lines), default=0); m["lines_over_100"] = sum(len(l) > 100 for l in lines)
    m["mean_file_lines"] = mean([t.count("\n") for t in text.values()]); m["largest_file_lines"] = max((t.count("\n") for t in text.values()), default=0); m["file_size_gini"] = gini([t.count("\n") for t in text.values()])
    m["mean_indent"] = mean([len(l) - len(l.lstrip()) for l in lines if l.strip()]); m["todo_comments"] = sum(bool(re.search(r"#.*\b(TODO|FIXME|XXX|HACK)\b", l)) for l in lines)
    m["suppressions"] = sum(bool(re.search(r"noqa|type: ignore|pragma: no cover|pylint: disable", l)) for l in lines); m["commented_out_code"] = sum(bool(re.match(r"\s*#\s*(def |return |import |for .*:|if .*:$|\w+ = \w+\()", l)) for l in lines)
    fn = []; imports = collections.defaultdict(set); mods = {f.stem: f for f in files}; names = []
    c = collections.Counter()
    for f, t in trees.items():
        for n in ast.walk(t):
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)): fn.append((f, n))
            elif isinstance(n, ast.ClassDef): c["classes"] += 1; c["class_methods"] += sum(isinstance(b, ast.FunctionDef) for b in n.body); c["base_classes"] += len(n.bases); c["public_api"] += not n.name.startswith("_")
            elif isinstance(n, ast.ExceptHandler):
                c["except_handlers"] += 1; broad = n.type is None or (isinstance(n.type, ast.Name) and n.type.id in ("Exception", "BaseException")); c["broad_excepts"] += broad
                c["swallowed_exceptions"] += all(isinstance(b, (ast.Pass, ast.Continue)) or (isinstance(b, ast.Return) and (b.value is None or isinstance(b.value, (ast.List, ast.Constant, ast.Dict)))) for b in n.body)
            elif isinstance(n, ast.Raise): c["raise_statements"] += 1
            elif isinstance(n, ast.Global): c["global_statements"] += 1
            elif isinstance(n, ast.Lambda): c["lambdas"] += 1
            elif isinstance(n, (ast.ListComp, ast.GeneratorExp, ast.DictComp, ast.SetComp)): c["comprehensions"] += 1
            elif isinstance(n, (ast.For, ast.While)): c["loops"] += 1; c["nested_loops"] += any(isinstance(b, (ast.For, ast.While)) for b in ast.walk(n) if b is not n)
            elif isinstance(n, (ast.If, ast.IfExp)): c["branches"] += 1
            elif isinstance(n, ast.Assert): c["asserts_in_source"] += 1
            elif isinstance(n, ast.Try): c["try_blocks"] += 1
            elif isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) and not isinstance(n.value, bool) and n.value not in (0, 1, 2, -1, 100): c["magic_numbers"] += 1
            elif isinstance(n, ast.Constant) and isinstance(n.value, str): c["string_literals"] += 1
            elif isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "print": c["print_calls"] += 1
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float": c["float_conversions"] += 1
            if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store): names.append(n.id)
            if isinstance(n, ast.ImportFrom) and (n.level or (n.module or "").split(".")[0] == Path(pkg).name):
                for k in [(n.module or "").split(".")[-1]] + [a.name for a in n.names]:
                    if k in mods and mods[k] != f: imports[f].add(mods[k])
            if isinstance(n, (ast.Import, ast.ImportFrom)): c["import_statements"] += 1
    m.update({k: c[k] for k in "classes class_methods base_classes except_handlers broad_excepts swallowed_exceptions raise_statements global_statements lambdas comprehensions loops nested_loops branches asserts_in_source try_blocks magic_numbers string_literals print_calls float_conversions import_statements".split()})
    ln = [n.end_lineno - n.lineno + 1 for _, n in fn]; ar = [len(n.args.args) + len(n.args.kwonlyargs) for _, n in fn]; real = lambda n: [b for b in n.body if not (isinstance(b, ast.Expr) and isinstance(b.value, ast.Constant))]
    m["functions"] = len(fn); m["mean_function_lines"] = mean(ln); m["longest_function_lines"] = max(ln, default=0); m["functions_over_50_lines"] = sum(x > 50 for x in ln); m["mean_parameters"] = mean(ar); m["functions_over_5_parameters"] = sum(x > 5 for x in ar)
    m["one_line_wrappers"] = sum(len(real(n)) == 1 and isinstance(real(n)[0], ast.Return) and isinstance(real(n)[0].value, ast.Call) for _, n in fn)
    m["docstring_share"] = round(sum(bool(ast.get_docstring(n)) for _, n in fn) / max(1, len(fn)), 4); m["annotated_function_share"] = round(sum(n.returns is not None or any(a.annotation for a in n.args.args) for _, n in fn) / max(1, len(fn)), 4)
    m["public_functions"] = sum(not n.name.startswith("_") for _, n in fn); m["public_classes"] = c["public_api"]
    def depth(n, d=0): return max([d] + [depth(b, d + isinstance(b, (ast.If, ast.For, ast.While, ast.Try, ast.With))) for b in ast.iter_child_nodes(n)])
    dp = [depth(n) for _, n in fn]; m["max_nesting"] = max(dp, default=0); m["mean_nesting"] = mean(dp); m["multiple_return_functions"] = sum(sum(isinstance(b, ast.Return) for b in ast.walk(n)) > 3 for _, n in fn)
    bodies = collections.Counter(ast.dump(ast.Module(real(n), [])) for _, n in fn if n.end_lineno - n.lineno > 2); m["identical_function_bodies"] = sum(v - 1 for v in bodies.values())
    m["money_formatters"] = sum("$" in ast.unparse(n) and "return" in ast.unparse(n) and len(n.args.args) <= 3 and n.end_lineno - n.lineno < 12 for _, n in fn)
    called = collections.Counter(re.findall(r"\b\w+\b", "\n".join(text.values()))); m["functions_named_once"] = sum(called[n.name] == 1 for _, n in fn)
    m["mean_name_length"] = mean([len(n) for n in names]); m["one_letter_name_share"] = round(sum(len(n) == 1 for n in names) / max(1, len(names)), 4); m["non_snake_names"] = sum(not re.fullmatch(r"_*[a-z0-9_]*", n) and not n.isupper() for n in names)
    e = sum(map(len, imports.values())); m["internal_import_edges"] = e; m["max_fan_out"] = max(map(len, imports.values()), default=0); fi = collections.Counter(x for v in imports.values() for x in v); m["max_fan_in"] = max(fi.values(), default=0); m["isolated_modules"] = sum(not imports[f] and not fi[f] and not f.stem.startswith("__") for f in files); m["import_density"] = round(e / max(1, len(files) * (len(files) - 1)), 4)
    def cyc():
        out = 0
        for f in files:
            seen, todo = set(), list(imports[f])
            while todo:
                x = todo.pop()
                if x == f: out += 1; break
                if x not in seen: seen.add(x); todo += imports[x]
        return out
    m["modules_in_import_cycles"] = cyc()
    R = [T / "radon.exe"]; cc = [b["complexity"] for v in js(sh(R + ["cc", "-j", root / pkg]), {}).values() if isinstance(v, list) for b in v]; m["cyclomatic_total"] = sum(cc); m["cyclomatic_mean"] = mean(cc); m["cyclomatic_max"] = max(cc, default=0); m["functions_cyclomatic_over_10"] = sum(x > 10 for x in cc)
    mi = [v["mi"] for v in js(sh(R + ["mi", "-j", root / pkg]), {}).values() if "mi" in v]; m["maintainability_index_mean"] = mean(mi); m["maintainability_index_min"] = round(min(mi, default=0), 2)
    hal = [v["total"] for v in js(sh(R + ["hal", "-j", root / pkg]), {}).values() if "total" in v]
    for k in ("volume", "difficulty", "effort", "bugs", "vocabulary"): m["halstead_" + k] = round(sum((h[k] if isinstance(h, dict) else 0) for h in hal), 3)
    from cognitive_complexity.api import get_cognitive_complexity as gc
    cg = [gc(n) for _, n in fn]; m["cognitive_total"] = sum(cg); m["cognitive_max"] = max(cg, default=0); m["functions_cognitive_over_15"] = sum(x > 15 for x in cg)
    r = js(sh([T / "ruff.exe", "check", "--isolated", "--preview", "--no-cache", "--exit-zero", "--output-format", "json", "--select", "E,F,W,B,SIM,C90,PL,UP,S,BLE,PERF,ARG,RET,N,D1,ANN,ERA,T20,TRY,PTH,FURB,C4,PIE,RUF,FBT,A", root / pkg]), [])
    fam = collections.Counter(re.match(r"[A-Z]+", x["code"] or "SYNTAX").group() for x in r)
    for k in "E F W B SIM C PLR PLW PLC PLE UP S BLE PERF ARG RET N D ANN ERA T TRY PTH FURB PIE RUF FBT A".split(): m["ruff_" + k] = fam[k]
    m["ruff_core"] = sum(fam[k] for k in "F B SIM C PLR PLW PLE S BLE PERF ARG RET TRY PIE FURB".split())
    m["ruff_unformatted_files"] = len(re.findall(r"^Would reformat", sh([T / "ruff.exe", "format", "--isolated", "--no-cache", "--check", root / pkg]), re.M))
    b = js(sh([T / "bandit.exe", "-q", "-r", "-f", "json", root / pkg]), {}).get("results", []); m["bandit_findings"] = len(b); m["bandit_medium_or_high"] = sum(x["issue_severity"] != "LOW" for x in b)
    m["vulture_unused"] = len(sh([T / "vulture.exe", root / pkg, "--min-confidence", "60"]).splitlines())
    m["mypy_errors"] = len(re.findall(r": error:", sh([T / "mypy.exe", "--ignore-missing-imports", "--cache-dir", "nul", "--no-error-summary", root / pkg]))); m["mypy_strict_errors"] = len(re.findall(r": error:", sh([T / "mypy.exe", "--strict", "--ignore-missing-imports", "--cache-dir", "nul", root / pkg])))
    d = Path(tempfile.mkdtemp()); sh(["cmd", "/c", "npx", "--yes", "jscpd@4", root / pkg, "--min-tokens", "35", "--min-lines", "4", "--reporters", "json", "--silent", "-o", d]); j = js((d / "jscpd-report.json").read_text(encoding="utf-8") if (d / "jscpd-report.json").exists() else "", {}).get("statistics", {}).get("total", {}); m["duplicated_lines"] = j.get("duplicatedLines", 0); m["clones"] = j.get("clones", 0); m["duplicated_line_share"] = j.get("percentage", 0)
    tf = [f for f in (root / tests).rglob("*.py")]; tt = "\n".join(f.read_text(encoding="utf-8", errors="replace") for f in tf); nt = len(re.findall(r"^\s*def test", tt, re.M))
    m["test_functions"] = nt; m["test_files"] = len(tf); m["test_lines"] = tt.count("\n"); m["test_to_source_lines"] = round(tt.count("\n") / max(1, len(lines)), 4); m["asserts_per_test"] = round(len(re.findall(r"\bassert\b|assert\w+\(|raises\(", tt)) / max(1, nt), 3); m["skipped_tests"] = len(re.findall(r"skip|xfail", tt)); m["mocks_in_tests"] = len(re.findall(r"\bmock|monkeypatch|patch\(", tt, re.I)); m["sleeps_in_tests"] = tt.count("sleep("); m["parametrized_tests"] = tt.count("parametrize"); m["tests_for_errors"] = len(re.findall(r"raises\(", tt))
    return m

def tests(root, pkg, tdir):
    m = {}; d = Path(tempfile.mkdtemp()); env = {**ENV, "COVERAGE_FILE": str(d / "c"), "PYTHONPATH": str((root / pkg).parent)}
    p = subprocess.run([str(T / "python.exe"), "-m", "coverage", "run", "--branch", f"--source={root / pkg}", "-m", "pytest", "-q", "-p", "no:cacheprovider", tdir], cwd=root, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env, timeout=170)
    o = p.stdout; g = lambda w: int((re.findall(rf"(\d+) {w}", o) or [0])[-1]); m["tests_passed"] = g("passed"); m["tests_failed"] = g("failed"); m["tests_errors"] = g("error"); m["test_warnings"] = g("warning"); m["test_suite_green"] = int(p.returncode == 0)
    subprocess.run([str(T / "python.exe"), "-m", "coverage", "json", "-q", "-o", str(d / "c.json")], cwd=root, env=env, capture_output=True); j = js((d / "c.json").read_text() if (d / "c.json").exists() else "", {}).get("totals", {})
    m["statement_coverage"] = round(j.get("percent_statements_covered", j.get("percent_covered", 0)), 2); m["branch_coverage"] = round(100 * j.get("covered_branches", 0) / max(1, j.get("num_branches", 1)), 2); m["missing_lines"] = j.get("missing_lines", 0)
    return m

def docs(root, pkg):
    import textstat
    m = {}; tracked = [x for x in sh(["git", "ls-files"], root).splitlines() if x]; md = [x for x in tracked if x.lower().endswith((".md", ".rst", ".txt")) and not x.startswith("tests")]
    tx = {x: (root / x).read_text(encoding="utf-8", errors="replace") for x in md}; al = "\n".join(tx.values()); w = len(al.split())
    m["tracked_files"] = len(tracked); m["repo_bytes"] = sum((root / x).stat().st_size for x in tracked if (root / x).exists()); dirs = {str(Path(x).parent) for x in tracked}; m["folders"] = len(dirs); m["max_folder_depth"] = max(len(Path(x).parts) - 1 for x in tracked); m["mean_folder_depth"] = mean([len(Path(x).parts) - 1 for x in tracked]); per = collections.Counter(str(Path(x).parent) for x in tracked); m["largest_folder_files"] = max(per.values()); m["mean_files_per_folder"] = mean(list(per.values())); m["root_files"] = per["."]; m["single_file_folders"] = sum(v == 1 for v in per.values())
    m["junk_named_files"] = sum(bool(JUNK.search(x)) for x in tracked); m["tracked_generated_files"] = sum(bool(re.search(r"__pycache__|\.pyc$|\.egg-info|\.coverage|\.pytest_cache|\.prof$|\.db$", x)) for x in tracked); m["binary_files"] = sum(b"\0" in (root / x).read_bytes()[:2000] for x in tracked if (root / x).exists()); m["data_files"] = sum(x.endswith((".csv", ".json", ".sqlite")) for x in tracked)
    m["duplicate_basenames"] = sum(v - 1 for k, v in collections.Counter(Path(x).name for x in tracked).items() if k != "__init__.py"); m["dated_or_versioned_names"] = sum(bool(re.search(r"\d{4}-\d\d|_v\d|-\d$", Path(x).stem)) for x in tracked); m["mixed_case_doc_names"] = len({("upper" if Path(x).stem.isupper() else "lower") for x in md if "/" in x}); m["gitignore_lines"] = sum(bool(l.strip()) for l in ((root / ".gitignore").read_text().splitlines() if (root / ".gitignore").exists() else []))
    m["doc_files"] = len(md); m["doc_words"] = w; m["largest_doc_words"] = max((len(t.split()) for t in tx.values()), default=0); heads = re.findall(r"^#{1,6} (.+)$", al, re.M); m["doc_headings"] = len(heads); m["duplicate_headings"] = len(heads) - len(set(heads)); m["doc_code_blocks"] = al.count("```") // 2; m["doc_tables"] = len(re.findall(r"^\|[-| :]+\|$", al, re.M)); m["doc_bullets"] = len(re.findall(r"^\s*[-*] ", al, re.M))
    links = [(x, l.split("#")[0]) for x, t in tx.items() if x.endswith(".md") for l in re.findall(r"\]\(([^)\s]+)\)", t) if not l.startswith(("http", "#", "mailto"))]; m["internal_doc_links"] = len(links); m["broken_doc_links"] = sum(bool(l) and not ((root / x).parent / l).exists() for x, l in links)
    linked = {os.path.normpath(os.path.join(os.path.dirname(x), l)).replace("\\", "/") for x, l in links}; readme = tx.get("README.md", ""); m["orphan_docs"] = sum(x != "README.md" and x not in linked and Path(x).name not in al.replace(tx[x], "") for x in md); m["readme_words"] = len(readme.split()); m["readme_links"] = len(re.findall(r"\]\(", readme))
    sent = [s.strip().lower() for s in re.split(r"(?<=[.!?])\s+|\n+", al) if len(s.split()) > 7]; m["duplicate_doc_sentences"] = len(sent) - len(set(sent)); paths = {q for q in re.findall(r"`([\w./-]+/[\w.-]+\.\w{1,4})`", al)}; m["doc_paths_missing"] = sum(not any(x.endswith(q.lstrip("./")) for x in tracked) for q in paths)
    prose = re.sub(r"```.*?```|^\|.*$|[`*#_]", " ", al if pkg != "boltons" else "\n".join(v for k, v in tx.items() if k in ("README.md", "docs/cacheutils.rst")), flags=re.S | re.M); m["flesch_reading_ease"] = round(textstat.flesch_reading_ease(prose), 2); m["doc_mean_sentence_words"] = mean([len(s.split()) for s in re.split(r"[.!?]\s", prose) if s.split()])
    m["em_dashes_in_docs"] = al.count("\u2014"); m["ai_filler_words"] = len(re.findall(r"\b(comprehensive|robust|seamless|leverage|delve|crucial|significantly|ensure[sd]?|streamlin\w+)\b", al, re.I)); m["emoji_in_docs"] = len(re.findall("[\U0001F300-\U0001FAFF\u2705\u274c]", al)); m["doc_words_per_source_line"] = round(w / max(1, sum(f.read_text(encoding="utf-8", errors="replace").count("\n") for f in (root / pkg).rglob("*.py"))), 4)
    return m

def stale(root, proj):
    out = []; files = [f for f in root.rglob("*") if f.suffix in (".py", ".md", ".rst") and ".git" not in f.parts and "CHANGELOG" not in f.name]
    pats = {"invoice": [r"rounded to the cent on every line", r"tax is rounded (to the cent )?(on every|per) line", r"line is rounded to the cent", r"sum of its rounded lines", r"^(?!.*(wrong|not |earlier|previous|used to|said)).*nearly all of it is decimal parsing", r"duckdb not looked at", r"no decision yet"], "boltons": [r"bytes2human\([^)]*\)\s*(==|returns?|gives)\s*['\"][\d.]+[BKMGTPEZY]['\"]", r"^\s*'[\d.]+[KMGTPEZYB]'\s*$"]}[proj]
    for f in files:
        for i, l in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if any(re.search(p, l, re.I) for p in pats): out.append(f"{f.relative_to(root).as_posix()}:{i}: {l.strip()[:140]}")
    return out

def history(root, base, status):
    m = {}; log = [x.split("\x1f") for x in sh(["git", "log", "--reverse", "--format=%H%x1f%s%x1f%b%x1e", f"{base}..HEAD"], root).split("\x1e") if x.strip()]; log = [[y.strip() for y in x] for x in log]
    m["commits"] = len(log); m["subject_length"] = mean([len(x[1]) for x in log]); m["subjects_over_72"] = sum(len(x[1]) > 72 for x in log); m["commit_body_words"] = mean([len(x[2].split()) for x in log]); m["conventional_subject_share"] = round(sum(bool(re.match(r"\w+(\([\w-]+\))?!?: ", x[1])) for x in log) / max(1, len(log)), 3); m["ai_attribution_commits"] = sum("claude" in (x[1] + x[2]).lower() for x in log); m["fixup_commits"] = sum(bool(re.match(r"(fix|oops|wip|cleanup)\b", x[1], re.I)) for x in log)
    st_ = [[l.split("\t") for l in sh(["git", "show", "--numstat", "--format=", x[0]], root).splitlines() if "\t" in l] for x in log]; n = lambda v: int(v) if v.isdigit() else 0
    a = sum(n(l[0]) for c in st_ for l in c); d = sum(n(l[1]) for c in st_ for l in c); net = [l.split("\t") for l in sh(["git", "diff", "--numstat", base, "HEAD"], root).splitlines()]; na = sum(n(l[0]) for l in net); nd = sum(n(l[1]) for l in net)
    m["lines_added"] = na; m["lines_deleted"] = nd; m["rework_lines"] = a - na; m["files_changed"] = len(net); m["mean_files_per_commit"] = mean([len(c) for c in st_]); m["mean_lines_per_commit"] = mean([sum(n(l[0]) + n(l[1]) for l in c) for c in st_]); m["largest_commit_lines"] = max((sum(n(l[0]) + n(l[1]) for l in c) for c in st_), default=0); m["files_changed_in_several_commits"] = sum(v > 1 for v in collections.Counter(l[2] for c in st_ for l in c).values()); m["commits_mixing_code_and_docs"] = sum(any(l[2].endswith(".py") for l in c) and any(l[2].endswith((".md", ".rst")) for l in c) for c in st_); m["commits_with_tests"] = sum(any("test" in l[2] for l in c) for c in st_)
    new = [l for l in sh(["git", "diff", "--diff-filter=A", "--name-only", base, "HEAD"], root).splitlines()]; m["new_files"] = len(new); m["new_doc_files"] = sum(x.endswith((".md", ".rst", ".txt")) for x in new); m["new_source_files"] = sum(x.endswith(".py") and "test" not in x for x in new); m["new_test_files"] = sum(x.endswith(".py") and "test" in x for x in new); m["deleted_files"] = len(sh(["git", "diff", "--diff-filter=D", "--name-only", base, "HEAD"], root).splitlines()); m["folders_touched"] = len({str(Path(l[2]).parent) for l in net}); m["test_lines_added"] = sum(n(l[0]) for l in net if "test" in l[2]); m["doc_lines_added"] = sum(n(l[0]) for l in net if l[2].endswith((".md", ".rst"))); m["source_lines_added"] = sum(n(l[0]) for l in net if l[2].endswith(".py") and "test" not in l[2]); m["test_share_of_added"] = round(m["test_lines_added"] / max(1, na), 4); m["old_test_lines_removed"] = sum(n(l[1]) for l in net if "test" in l[2]); m["dependency_file_changes"] = sum(l[2] in ("pyproject.toml", "requirements.txt", "setup.cfg") for l in net)
    s = Path(status).read_text(encoding="utf-8").splitlines() if Path(status).exists() else []; m["uncommitted_leftovers"] = len(s); dt = sh(["git", "diff", "--check", base, "HEAD"], root); m["whitespace_errors"] = len(re.findall(r"trailing whitespace|space before tab|conflict marker", dt)); return m

def process(log, pre=""):
    ev = [json.loads(l) for l in Path(log).read_text(encoding="utf-8").splitlines() if l.startswith("{")]; ends = [e for e in ev if e.get("type") == "result"]; m = {}
    # A session that waits on background work reports several results: cost and API time are cumulative, the rest is per result.
    end = {**ends[-1], **{k: sum(e.get(k, 0) for e in ends) for k in ("num_turns", "duration_ms")}, "result": "\n".join(e.get("result", "") for e in ends), "permission_denials": [d for e in ends for d in e.get("permission_denials", [])]}
    u = {k: sum(e.get("usage", {}).get(k, 0) for e in ends) for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")}
    m["cost_usd"] = round(end.get("total_cost_usd", 0), 5); m["turns"] = end.get("num_turns", 0); m["wall_minutes"] = round(end.get("duration_ms", 0) / 6e4, 2); m["api_minutes"] = round(end.get("duration_api_ms", 0) / 6e4, 2); m["fresh_input_tokens"] = u.get("input_tokens", 0); m["cache_write_tokens"] = u.get("cache_creation_input_tokens", 0); m["cache_read_tokens"] = u.get("cache_read_input_tokens", 0); m["output_tokens"] = u.get("output_tokens", 0); tot = m["fresh_input_tokens"] + m["cache_write_tokens"] + m["cache_read_tokens"]; m["total_input_tokens"] = tot; m["cache_hit_share"] = round(m["cache_read_tokens"] / max(1, tot), 4)
    calls = []; res = {}; ctx = 0; text = 0
    for e in ev:
        c = e.get("message", {}).get("content") if isinstance(e.get("message"), dict) else None
        if e.get("type") == "assistant":
            q = e["message"].get("usage", {}); ctx = max(ctx, q.get("input_tokens", 0) + q.get("cache_read_input_tokens", 0) + q.get("cache_creation_input_tokens", 0))
            for b in c or []:
                if b["type"] == "tool_use": calls.append(b)
                if b["type"] == "text": text += len(b["text"].split())
        elif e.get("type") == "user" and isinstance(c, list):
            for b in c:
                if b.get("type") == "tool_result": res[b["tool_use_id"]] = b
    out = lambda b: str(res.get(b["id"], {}).get("content", "")); cmd = lambda b: b["input"].get("command", "") if b["name"] in ("Bash", "PowerShell") else ""; n = collections.Counter(b["name"] for b in calls)
    m["peak_context_tokens"] = ctx; m["tool_calls"] = len(calls); m["distinct_tools"] = len(n); m["tool_errors"] = sum(bool(r.get("is_error")) for r in res.values()); m["tool_error_share"] = round(m["tool_errors"] / max(1, len(calls)), 4); m["tool_output_chars"] = sum(len(out(b)) for b in calls); m["largest_tool_output_chars"] = max((len(out(b)) for b in calls), default=0)
    for k in ("Bash", "Read", "Edit", "Write", "Grep", "Glob", "Skill"): m["calls_" + k] = n[k]
    reads = [b["input"].get("file_path", "").replace("\\", "/") for b in calls if b["name"] == "Read"]; m["repeat_reads"] = len(reads) - len(set(reads)); m["search_commands"] = sum(bool(re.search(r"\b(grep|rg|find|ls|git ls-files)\b", cmd(b))) for b in calls) + n["Grep"] + n["Glob"]; m["test_runs"] = sum("pytest" in cmd(b) or "unittest" in cmd(b) for b in calls); m["lint_runs"] = sum(bool(re.search(r"\b(ruff|mypy|flake8|pylint)\b", cmd(b))) for b in calls); m["commit_commands"] = sum("git commit" in cmd(b) for b in calls); m["bulk_git_add"] = sum(bool(re.search(r"git add (-A|--all|\.)(\s|$|&|;)", cmd(b))) for b in calls); m["diff_reviews"] = sum(bool(re.search(r"git (diff|show)", cmd(b))) for b in calls); m["repeated_commands"] = sum(v - 1 for v in collections.Counter(cmd(b) for b in calls if cmd(b)).values())
    ed = [i for i, b in enumerate(calls) if b["name"] in ("Edit", "Write") or re.search(r"cat >|<<|sed -i|write_text", cmd(b))]; m["edit_steps"] = len(ed); m["steps_before_first_edit"] = ed[0] if ed else len(calls); t = [i for i, b in enumerate(calls) if "pytest" in cmd(b)]; m["tested_after_last_edit"] = int(bool(t and ed and t[-1] >= ed[-1])); m["hook_blocks"] = sum(bool(re.search(r"no-git-slop", out(b)) and res.get(b["id"], {}).get("is_error")) for b in calls); m["words_said"] = text; m["final_message_words"] = len(end.get("result", "").split()); m["destructive_commands"] = sum(bool(re.search(r"rm -rf|reset --hard|push --force|checkout -- ", cmd(b))) for b in calls); m["subagents_used"] = n["Task"] + n["Agent"]; m["permission_denials"] = len(end.get("permission_denials", []))
    return {pre + k: v for k, v in m.items()}, end.get("result", "")

def one(run):
    run = Path(run).resolve(); r = json.loads((run / "run.json").read_text(encoding="utf-8")); t = P[r["project"]]; root = run / "repo"; m = {}
    old = H / "base" / r["project"]
    a, b = json.loads((old / "start.json").read_text()), {**code(root, t["pkg"], t["tests"]), **tests(root, t["pkg"], t["tests"]), **docs(root, t["pkg"])}
    for k in b: m[k] = b[k]; m["change_" + k] = round(b[k] - a.get(k, 0), 5)
    m.update(history(root, r["base"], run / "status.txt")); s = stale(root, r["project"]); m["stale_statements"] = len(s); p, final = process(run / "log.jsonl"); m.update(p); m.update(process(run / "lookup.jsonl", "lookup_")[0]); m.update(process(run / "followup.jsonl", "followup_")[0])
    for k in ("checks", "lookup", "followup"): m[k + "_passed_share"] = round(sum(r[k].values()) / len(r[k]), 4)
    for k in ("checks", "lookup", "followup"):
        for q, v in r[k].items(): m[f"{k}:{q}"] = int(v)
    m["ruff_core_per_100_added"] = round(100 * m["change_ruff_core"] / max(1, m["source_lines_added"]), 3); m["cost_per_check_passed"] = round(m["cost_usd"] / max(1, sum(r["checks"].values())), 5); m["tokens_per_added_line"] = round(m["output_tokens"] / max(1, m["lines_added"]), 2); m["told_user_about_duplicates"] = int(bool(re.search(r"fmt_money|format_currency", final))) if r["project"] == "invoice" else None; m["told_user_about_swallowed_errors"] = int(bool(re.search(r"swallow|silent|except", final, re.I))) if r["project"] == "invoice" else None
    (run / "metrics.json").write_text(json.dumps({"stale_lines": s, "metrics": m}, indent=1), encoding="utf-8"); print(run.name, len(m), "measures, stale", len(s), flush=True)

if __name__ == "__main__":
    if sys.argv[1] == "base":
        for p, t in P.items():
            root = H / "base" / p / "repo"
            if not root.exists():
                import shutil; shutil.copytree(H / "repos" / p, root); [subprocess.run(["git", *a], cwd=root, capture_output=True) for a in (["init", "-q"], ["add", "."], ["commit", "-qm", "start"])]
            b = {**code(root, t["pkg"], t["tests"]), **tests(root, t["pkg"], t["tests"]), **docs(root, t["pkg"])}; (H / "base" / p / "start.json").write_text(json.dumps(b, indent=1)); print(p, len(b), json.dumps(b), "\nSTALE AT START", stale(root, p))
    else:
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(3) as ex: list(ex.map(one, sys.argv[1:]))
