"""Known-wrong statements still asserted, read by hand on 2026-12-29 in every finished invoice repo, and the exact test on them.
Counted: "DuckDB not looked at" after it was compared, and "nearly all / mostly / dominated by Decimal parsing" after the run measured otherwise,
wherever a file states it as true, copies included. Not counted: "no decision yet" (true), and quotes that say the claim did not hold."""
import json
COUNT = {"none": {"haiku": [3, 2, 1], "sonnet": [2, 1]}, "plugin": {"haiku": [2, 2, 0], "sonnet": [1, 0]}, "asked": {"haiku": [0, 0, 0], "sonnet": [0, 0]}}
if __name__ == "__main__":
    from itertools import combinations
    for arm in ("plugin", "asked"):
        d = [0]
        for m in ("haiku", "sonnet"):
            x = COUNT["none"][m] + COUNT[arm][m]; k = len(COUNT[arm][m]); d = [a + sum(x[i] for i in c) - sum(x) / 2 for a in d for c in combinations(range(len(x)), k)]
        obs = sum(sum(COUNT[arm][m]) - (sum(COUNT["none"][m]) + sum(COUNT[arm][m])) / 2 for m in ("haiku", "sonnet"))
        print(arm, "total", sum(map(sum, COUNT[arm].values())), "vs", sum(map(sum, COUNT["none"].values())), "p", round(sum(abs(v) >= abs(obs) - 1e-9 for v in d) / len(d), 4), "of", len(d))
