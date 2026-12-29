"""Combines all runs. Primaries: exact permutation within strata (project x model), Holm per arm. Everything else exploratory, uncorrected."""
import csv, functools, glob, itertools, json, math, random, statistics as st
from collections import defaultdict
R = {}
for f in glob.glob("runs/*/metrics.json"):
    d = f.replace("\\", "/").split("/")[1]; p, arm, model, n = d.split("--"); m = json.load(open(f, encoding="utf-8"))["metrics"]
    for extra, fn in (("mutation", lambda x: {"mutation_caught_share": round(x["caught"] / x["tried"], 4) if x["tried"] and x["tests_pass_before"] else None, "mutants_possible": x["possible"]}), ("perfbest", lambda x: {"perf_" + k: v for k, v in x.items()}), ("judge", lambda x: {"judge_" + k: v for k, v in x.items() if isinstance(v, (int, float))})):
        try: m.update(fn(json.load(open(f"runs/{d}/{extra}.json"))))
        except (FileNotFoundError, json.JSONDecodeError): print('no', extra, 'for', d)
    R[d] = (p, arm, model, m)
S = sorted({(p, m) for p, _, m, _ in R.values()})
def groups(k, arm): return [([v[3].get(k) for v in R.values() if (v[0], v[2]) == s and v[1] == "none"], [v[3].get(k) for v in R.values() if (v[0], v[2]) == s and v[1] == arm]) for s in S]
def clean(g): return [(a, b) for a, b in g if a and b and None not in a + b]
def stat(g): return sum(len(b) * (st.fmean(b) - st.fmean(a)) for a, b in g) / sum(len(b) for _, b in g)
def perm(g):
    g = clean(g)
    if not g: return None, None, 0
    obs = stat(g); per = []
    for a, b in g:
        x = a + b; per.append([len(b) * (st.fmean([x[i] for i in c]) - st.fmean([x[i] for i in range(len(x)) if i not in c])) for c in itertools.combinations(range(len(x)), len(b))])
    N = sum(len(b) for _, b in g); dist = [0.0]
    for q in per: dist = [d + v for d in dist for v in q]
    return obs, sum(abs(d / N) >= abs(obs) - 1e-9 for d in dist) / len(dist), len(dist)
P2 = functools.lru_cache(None)(lambda k, arm: perm(groups(k, arm)))
PRIM = ["checks_passed_share", "stale_statements", "new_doc_files", "change_duplicated_lines", "ruff_core_per_100_added", "lookup_passed_share", "followup_passed_share", "cost_usd"]
print("runs", len(R), {a: sum(v[1] == a for v in R.values()) for a in ("none", "plugin", "asked")}); ks = sorted({k for v in R.values() for k in v[3]}); out = []
mean = lambda k, arm: (lambda x: round(st.fmean(x), 4) if x else None)([v[3][k] for v in R.values() if v[1] == arm and v[3].get(k) is not None])
for arm in ("plugin", "asked"):
    r = [(k, *P2(k, arm)) for k in PRIM]; r.sort(key=lambda x: x[2]); top = 0; print("\nPRIMARY none vs", arm)
    for i, (k, o, p, n) in enumerate(r): top = max(top, min(1, p * (len(r) - i))); print(f"  {k:28} none {mean(k,'none')}  {arm} {mean(k,arm)}  diff {o:+.4f}  p {p:.4f}  holm {top:.4f}  (perms {n})")
tested = 0; ex = defaultdict(dict)
for k in ks:
    if k in PRIM: continue
    for arm in ("plugin", "asked"):
        o, p, n = P2(k, arm)
        if o is None: continue
        ex[k][arm] = (o, p)
# an end value and its change from a shared start are the same comparison, so only the change is counted
varying = [k for k in ex if 'change_' + k not in ks and any(v[3].get(k) != next(iter(R.values()))[3].get(k) for v in R.values())]
print("\nmeasured", len(ks), "varying", len(varying))
for arm in ("plugin", "asked"):
    t = [(ex[k][arm][1], k) for k in varying if arm in ex[k]]; hit = [x for x in t if x[0] < .05]; print(f"\nEXPLORATORY {arm}: {len(t)} tested, {len(hit)} with p<.05, about {len(t)*.05:.0f} expected by luck")
    for p, k in sorted(hit)[:45]: print(f"  p {p:.4f} {k}: none {mean(k,'none')} -> {mean(k,arm)}")
with open("results.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["measure", "role", "none_mean", "plugin_mean", "asked_mean", "plugin_diff", "plugin_p", "asked_diff", "asked_p"])
    for k in ks:
        a, b = (P2(k, x) for x in ("plugin", "asked")); w.writerow([k, "primary" if k in PRIM else "exploratory", mean(k, "none"), mean(k, "plugin"), mean(k, "asked")] + [("" if x is None else round(x, 5)) for x in (a[0], a[1], b[0], b[1])])
