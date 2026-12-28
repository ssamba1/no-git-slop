# C2 report: what the literature measures about context, retrieval and cost for coding agents, plus no-git-slop hook latency

Scope: academic papers (210 read, all arXiv ids resolved; see `context-cost-papers-coverage.md`) and a local latency measurement of the no-git-slop hooks on this Windows 11 machine. All paper numbers below are the authors' headline claims taken from abstracts; I did not read full texts or re-check tables. Most papers are 2025 to 2026 arXiv preprints, many not peer reviewed. Each cited id resolved through the arXiv API on 2026-11-27 with matching title and authors.

## 1. Literature findings

### 1.1 Repository context files (AGENTS.md, CLAUDE.md): the evidence conflicts, and the studies measure different things

- Gloaguen et al., "Evaluating AGENTS.md" ([2602.11988](https://arxiv.org/abs/2602.11988)): context files (LLM-generated and developer-written) did not generally improve task success on SWE-bench-style tasks and raised inference cost by over 20% on average. Instructions were followed; repository overviews were not helpful.
- Lulla et al. ([2601.20404](https://arxiv.org/abs/2601.20404)): on 124 PRs from 10 repos, AGENTS.md presence was associated with 28.64% lower median runtime and 16.58% lower output tokens, with comparable completion. Note this measures runtime and output tokens, not total or input cost, so it does not directly contradict the +20% inference-cost finding above.
- Khatri ([2607.27250](https://arxiv.org/abs/2607.27250)): 288 runs with Claude Code and Codex; context strategy did not measurably move correctness (bounded to at most 10 to 15 pp). Failures were implementation skill, not missing repository knowledge.
- Shepard and Albrecht ([2606.20512](https://arxiv.org/abs/2606.20512)): how guidance is produced matters. A probe-tuned guidance file reached 33.0% vs 28.3% (static) vs 25.5% (none) on SWE-bench Verified with one open model; the gain came from reaching the correct file.
- Staleness has a measurable cost: a stale test command cost about two extra tool calls per run, and agents never repaired the instruction file ([2611.09802](https://arxiv.org/abs/2611.09802)). Of 41,090 checked path claims in context files about 2.2% were real errors, but 18% of 184 dependency rules were broken on the day they were written ([2611.29916](https://arxiv.org/abs/2611.29916)).
- What people put in them: test procedures 75.9%, implementation details 70.8%, architecture 68.1% of 2,303 files ([2511.12884](https://arxiv.org/abs/2511.12884)).
- Loading a Skill body raised episode tokens by 50% on average, while rules that name a concrete command or path raised required-action rates by +0.23 ([2610.04832](https://arxiv.org/abs/2610.04832)).

Reading: short, concrete, correct rules help agents follow conventions; long overviews cost tokens without improving success. That is a synthesis of the above, not a claim any single paper makes.

### 1.2 Where tokens and money go

- Agentic coding uses about 1000x more tokens than code chat; input tokens drive cost; runs of the same task differ up to 30x; more tokens do not mean higher accuracy ([2604.22750](https://arxiv.org/abs/2604.22750)).
- Turn count explains 84% of the variance in log trajectory cost versus 4% for mean observation size; median observations are only 118 to 286 tokens; 98.6% of input tokens were served from a prefix cache ([2610.15093](https://arxiv.org/abs/2610.15093)).
- Three wasteful behaviors (subsumed retrieval, near-duplicate script generation, test re-execution) appear in 79% to 98% of tasks and account for up to 22.75% of task cost; developer-designed skills cut cost by up to 41.73% ([2609.30725](https://arxiv.org/abs/2609.30725)).
- Fixed turn limits at the 75th percentile cut cost 24% to 68% with small solve-rate impact ([2510.16786](https://arxiv.org/abs/2510.16786)); early termination cut cost 19% to 55% ([2601.05777](https://arxiv.org/abs/2601.05777)).
- Harness-side choices alone produced up to 2.6x cost differences on the same model ([2611.12122](https://arxiv.org/abs/2611.12122)).
- Average 8.8 test runs per task; prohibiting execution moved resolve rate by only 1.25 pp (not significant) ([2606.26978](https://arxiv.org/abs/2606.26978)).

### 1.3 Token reduction is not cost reduction once prompt caching is priced in

This is the most consistent and most recent finding, from several independent groups:

- Compression that cut tool-output tokens by 38.4% raised billed cost by 6.8%; token reduction correlated weakly with cost reduction (r = 0.15) ([2607.12161](https://arxiv.org/abs/2607.12161)).
- Under cache-aware pricing, zero of 42 trajectory-deletion configurations lowered cost, because deletion breaks the cached prefix and agents re-fetch what was deleted ([2610.35496](https://arxiv.org/abs/2610.35496)).
- Retrieved code cut read/search commands by 18% to 34% but raised cost by 33% to 42% with a 0.1x cache price; removing old observations raised cost by 38% to 116% with cache ([2611.22238](https://arxiv.org/abs/2611.22238)).
- Keeping only the last five observations cut prompt volume 33.3% but raised uncached prefill 608.5% ([2610.34763](https://arxiv.org/abs/2610.34763)).
- Prompt caching itself cut API cost 41% to 80% and time to first token 13% to 31%; dynamic content belongs at the end of the prompt ([2601.06007](https://arxiv.org/abs/2601.06007)). Most caching mis-integrations in 10 agent systems failed silently ([2610.34817](https://arxiv.org/abs/2610.34817)).

Counterpoint: methods evaluated without cache-aware pricing do report savings, e.g. AgentDiet input tokens -39.9% to -59.7% and cost -21.1% to -35.9% ([2509.23586](https://arxiv.org/abs/2509.23586)), SWE-Pruner 23% to 54% token reduction ([2601.16746](https://arxiv.org/abs/2601.16746)), CoACT -33.0% tokens ([2607.02911](https://arxiv.org/abs/2607.02911)). These are not necessarily wrong; they mostly measure tokens, the other group measures billed dollars with caching.

### 1.4 Long context degrades performance, including for code

- Lost in the middle: accuracy is highest when relevant information is at the start or end ([2307.03172](https://arxiv.org/abs/2307.03172)); the effect is strongest when input fills up to about 50% of the window, after which distance-from-end dominates ([2508.07479](https://arxiv.org/abs/2508.07479)).
- Length alone hurts: 13.9% to 85% drops as input grows even with perfect retrieval and even when padding is whitespace or masked ([2510.05381](https://arxiv.org/abs/2510.05381)).
- A small share of hard distractors causes most of the drop ([2605.10828](https://arxiv.org/abs/2605.10828)).
- Code specifically: LongCodeBench drops (Claude 3.5 Sonnet 29% to 3%) ([2505.07897](https://arxiv.org/abs/2505.07897)); LONGCODEU performance falls sharply beyond 32K tokens ([2503.04359](https://arxiv.org/abs/2503.04359)); successful mini-SWE-agent trajectories mostly stay under 20k to 30k tokens and longer accumulated context correlates with lower success ([2602.16069](https://arxiv.org/abs/2602.16069)); AI code review degraded monotonically from diff-only to full context in all 8 models ([2603.26130](https://arxiv.org/abs/2603.26130)).

### 1.5 Retrieval and repo maps versus full context

- Structural maps (AST, call graph, dependency, docs) cut tokens 25% to 39% on fault localization and 17% to 26% on SWE-bench Pro at similar resolution, but used more tokens on test generation; benefits are task-dependent ([2611.07286](https://arxiv.org/abs/2611.07286)).
- A tree-sitter graph over MCP reached 83% answer quality vs 92% for file exploration at about ten times fewer tokens ([2603.27277](https://arxiv.org/abs/2603.27277)). A structural index inside a fixed harness gave a localization gain at no cost penalty ([2606.22417](https://arxiv.org/abs/2606.22417)).
- On a file-retrieval benchmark no retriever dominated; RepoMap had the best context yield at an 8K budget; logged agent trajectories missed every gold file on 27% to 35% of samples ([2607.24882](https://arxiv.org/abs/2607.24882)).
- Plans using under 5% of a 128K window rivalled GPT-4o with the whole repo in context ([2502.15872](https://arxiv.org/abs/2502.15872)). For code RAG, BM25 with word splitting was the best quality-latency trade-off for code-to-code retrieval ([2510.20609](https://arxiv.org/abs/2510.20609)). Retrieved similar code can degrade results by up to 15% ([2503.20589](https://arxiv.org/abs/2503.20589)); stale retrieved snippets induced stale references on 15 of 17 samples ([2605.14478](https://arxiv.org/abs/2605.14478)).
- Pushing retrieved code into context is the case 1.3 warns about: fewer reads but higher cost under caching ([2611.22238](https://arxiv.org/abs/2611.22238)). Pull (agent queries an index) and push (preload) are different designs.

### 1.6 Trajectories: wasted reads

- Append-only file reads create stale snapshots and redundant re-reads; a synchronized file registry cut input tokens 9% to 50% ([2607.22711](https://arxiv.org/abs/2607.22711)).
- Agents spend about half their budget locating faults ([2606.24820](https://arxiv.org/abs/2606.24820)).
- The widely reported length-failure correlation reverses once task difficulty is controlled; gathering context before editing and validating predicts success ([2604.02547](https://arxiv.org/abs/2604.02547)).

### 1.7 Gap: repo clutter itself

I found no paper that measures how stray files, backup copies or root-level clutter change an agent's token cost or success. Agentic PRs do carry more corrective maintenance and vulnerabilities in one 182-repo study ([2607.09902](https://arxiv.org/abs/2607.09902)), and repos with no committed AI configuration showed about twice the cognitive-complexity increase after adoption (observational) ([2608.25241](https://arxiv.org/abs/2608.25241)). The link from clutter to agent cost is my inference from the distractor and length results in 1.4, not a measured result.

## 2. Hook latency on this machine

Setup: Windows 11, Python 3.11.9, Git Bash `sh`, throwaway repo under the scratchpad (`git init`, one staged file, no commits). 30 timed runs plus 1 warmup per cell, wall clock via `subprocess.run` in Python (includes process spawn). Scripts and raw output: `(local scratch folder)` (`bench.py`, `results.txt`, `results_run1_contended.txt`). The repo was not edited.

Caveats, stated plainly:
- The machine was noisy. Run 1 overlapped with my own import profiling and arXiv calls; run 2 had nothing of mine running, but medians for the same cell moved by up to about 190 ms between runs (bin/no-git-slop session-start: 363 vs 556 ms), so treat differences under about 100 ms as noise.
- The repo changed during the session: `hooks.py` `run()` moved from line 346 to 371, HEAD at profiling time was `81ec058` (2026-11-27 13:02). Runs 1 and 2 may be measuring different code.
- Run 1's `sh bin/run-hook` rows are invalid (rc=2). My harness passed a backslash-only Windows path, so `${0%/*}` found no `/` and `run-hook` looked for `./no-git-slop` in the cwd. Claude Code passes `${CLAUDE_PLUGIN_ROOT}/bin/run-hook`, which contains `/`, so this is a harness artifact, not a plugin bug. Run 2 used a forward-slash path and all rows returned rc=0.

### Run 2 (the valid one for all four entry points), median / p90 in ms

| Hook | `python -m no_git_slop` (PYTHONPATH=src) | `python -I -S bin/no-git-slop` | `sh bin/run-hook`, no interpreter cache | `sh bin/run-hook`, cached (CLAUDE_PLUGIN_DATA set) |
|---|---|---|---|---|
| session-start | 441 / 459 | 556 / 665 | 550 / 597 | 421 / 477 |
| prompt | 324 / 380 | 407 / 599 | 499 / 600 | 305 / 342 |
| write | 394 / 427 | 411 / 481 | 522 / 567 | 341 / 375 |
| bash | 356 / 516 | 267 / 389 | 446 / 478 | 293 / 306 |
| post | 485 / 531 | 277 / 301 | 462 / 562 | 348 / 461 |
| stop | 630 / 707 | 384 / 496 | 569 / 625 | 594 / 882 |

Run 1 (contended), python entry points only, median / p90 ms: `-m` session-start 408/433, prompt 308/332, write 359/386, bash 342/482, post 488/603, stop 442/490; `bin/no-git-slop` 363/389, 272/296, 337/461, 327/406, 375/527, 415/524.

Baselines (run 2, 30 runs): `python -c pass` 80 / 95; `python -I -S -c pass` 45 / 48; `sh -c true` 38 / 43; `git rev-parse --show-toplevel` 49 / 54; `git status --porcelain` 51 / 54.

What the numbers say:
- Every hook costs roughly 270 to 600 ms median on this machine. A Bash tool call fires PreToolUse `bash` and PostToolUse `post`, so each Bash call pays both, roughly 0.55 to 0.95 s by the medians above.
- With the interpreter cache, `sh run-hook` adds little over calling Python directly; without it, the probe runs a second Python process first (`run-hook` lines 12 to 13), roughly one extra `python -c` start (about 80 ms) plus `sh` (about 38 ms). In Claude Code the cache depends on `CLAUDE_PLUGIN_DATA` being set; I did not verify that Claude Code sets it on this machine.

### Where the time goes (bash hook, `bin/no-git-slop` path)

Import profile, `python -X importtime`, median of 5 runs, machine otherwise idle (importtime adds its own overhead, so these are upper bounds):

| Module (cumulative) | ms |
|---|---|
| `no_git_slop.hooks` total | 168 |
| `json` (mostly `json.decoder`, which imports `re`) | 39 |
| `no_git_slop.shell` | 38 |
| `dataclasses` (pulls in `inspect`, 24) | 31 |
| `re` | 30 |
| `pathlib` | 18 |
| `enum` | 17 |
| `no_git_slop.gitutil` | 14 |
| `no_git_slop.integrations` | 14 |
| `subprocess` | 13 |
| `shutil` | 13 |
| `hashlib` | 11 |
| `no_git_slop.commits` | 9 |

The `python -m no_git_slop` path imports `no_git_slop.cli` (170 ms cumulative) including `adapters` 81, `argparse` 25, and `site` 29 (no `-S`), which is why `bin/no-git-slop hook <name>` exists. These module timings overlap (nested), so they do not sum.

Handler time (cProfile, one run each): `bash` handler 61 ms, of which 58 ms is one `git` subprocess in `gitutil.repo_root` via `hooks._root_for`; `stop` handler 161 ms, of which 157 ms is three `git` subprocesses. Rough budget for one `bash` hook: interpreter start about 45 ms plus imports about 170 ms plus handler about 60 ms, about 275 ms, consistent with the measured medians.

## 3. Recommendations

For hook latency (from my measurements):
1. Cut imports on the hook path first; it is the largest single cost (about 170 ms of about 275 ms). Candidates: avoid `dataclasses` in modules the hooks import (about 31 ms with `inspect`), lazy-import `integrations`, `commits`, `gates` and `rules` inside the handlers that need them, avoid `pathlib` and `shutil` at import time. I have not tested these changes; the savings are the importtime numbers above and could be smaller in practice.
2. Replace the per-hook `git rev-parse` with a Python walk up from `cwd` looking for `.git` (stdlib `os.path`), or cache the root per session in the existing state dir. Each `git` spawn costs about 50 ms here; `stop` spawns three.
3. Keep `run-hook`'s interpreter cache working: without it every hook pays a second Python start. Confirm `CLAUDE_PLUGIN_DATA` is set in real sessions on Windows.
4. Consider whether `post` needs to run on every Bash call; it doubles the per-Bash-call overhead.

For token cost and agent behavior (from the literature):
5. Keep the SessionStart reminder short and rule-shaped. Concrete rules are followed and help; overviews add cost without success gains ([2602.11988](https://arxiv.org/abs/2602.11988), [2610.04832](https://arxiv.org/abs/2610.04832)).
6. Keep injected text stable across a session and put anything dynamic last, so it does not invalidate the cached prefix ([2601.06007](https://arxiv.org/abs/2601.06007), [2610.35496](https://arxiv.org/abs/2610.35496)).
7. Judge any context-saving feature by billed cost with caching and by turn count, not tokens removed ([2607.12161](https://arxiv.org/abs/2607.12161), [2610.15093](https://arxiv.org/abs/2610.15093)). A block that forces an extra turn may cost more than the tokens it saves; I did not find a paper measuring hook blocks specifically.
8. Offer `no-git-slop index` as something the agent pulls on demand, not as preloaded context ([2611.22238](https://arxiv.org/abs/2611.22238), [2611.07286](https://arxiv.org/abs/2611.07286)).
9. Flag stale paths and commands in CLAUDE.md/AGENTS.md; this has a measured per-session cost and agents do not fix it themselves ([2611.09802](https://arxiv.org/abs/2611.09802), [2611.29916](https://arxiv.org/abs/2611.29916)).
10. Do not claim repo cleanliness makes agents cheaper or better without measuring it; no paper I found measures it (section 1.7).

## Not done

- Full texts not read; numbers are from abstracts. DOIs listed for 2607.27250 and 2610.15093 not resolved. Semantic Scholar was not queried directly.
- Latency measured in a near-empty repo; a large repo will make the `git` calls and the `stop` sweep slower. Not measured under Claude Code itself.
