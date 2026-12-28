# B2 report: code-level patterns typical of LLM/agent code (academic literature)

Date: 2026-11-27. Companion table: `ai-code-papers-coverage.md` (556 papers read, 64 cited here, all 64 arXiv ids verified against the arXiv record; see that file for method).

## Read this first: how strong is this evidence

- **Almost everything is an arXiv preprint, and most are from 2026.** I did not check peer-review status. Treat every number below as "reported by the preprint", not settled.
- **Many agent-PR studies share one dataset (AIDev, arXiv:2602.09185 / 2507.15003).** Ten AIDev papers agreeing is closer to one sample analyzed ten ways than to ten independent replications.
- **Lab vs field disagree.** Benchmark studies find large AI-vs-human gaps; the largest real-repository measurement I found says code-level differences are "rather small" (arXiv:2603.27130). Another reports LLM code with fewer bugs than human code (arXiv:2508.00700). The checker should not assume a big per-line signal.
- **AI-code detectors are weak in the wild.** Signature-free agent-commit detection reaches AUC 0.859 but precision 0.332 at real base rates, and most of the signal is message verbosity and change size, not code (arXiv:2610.36229). Agent attribution comes almost entirely from PR text, "code diffs contribute little" (arXiv:2608.00966). Modern models are detectable at AUC 0.68 to 0.80 only (arXiv:2409.01382). Conclusion: do not build an "is this AI?" score. Flag concrete hygiene problems that the literature says agents produce more often.
- **Gaps I could not fill:** I found no paper that quantifies broad `except` / catch-all frequency in LLM vs human code, and no abstract that gives a numeric comment-density gap. Those patterns below rest on qualitative statements.

## Patterns ranked by evidence

Evidence grade: A = several studies incl. field data with effect sizes; B = 2+ studies, some numbers; C = single study or qualitative only.

### 1. Oversized, over-scoped changes (grade A)
- APR systems on SWE-bench Verified: the median approach makes 121.78% more total changes and 43.99% higher cyclomatic complexity than developer patches, even when correct (arXiv:2608.13292).
- Agent code in iterative tasks is 2.3x more verbose than 473 human Python repos; verbosity rises in 75.5% of trajectories (arXiv:2603.24755).
- Agent IaC PRs are about 4x larger than human PRs (arXiv:2610.34613). Unmerged agent PRs are larger and touch more files (arXiv:2601.15195). Agentic PRs differ from human PRs in commit count, Cliff's delta 0.54 (arXiv:2601.17581).
- Over-editing (rewriting beyond the fix) is widespread across frontier models (arXiv:2609.04061); agents asked to keep refactoring rewrote up to 31x the codebase (arXiv:2610.36346).
- Caveat (important): when each patch unit is tested for necessity, agents' code is "at least as necessary as developers'"; most extra lines are tests (61%) and docs (13%) on SWE-bench Verified, and about 11% of agent code units are unneeded (arXiv:2611.34875). Agents also make fewer tangled refactorings than humans, 21.43% vs 36.72% (arXiv:2605.22526). So "big diff" is real, but much of it is tests and docs, not junk code.
- Deterministic on a diff: **yes** (lines/files changed, hunks outside the files the task names, reformat-only hunks).
- False positives: legitimate refactors, migrations, generated files, lockfiles.

### 2. Duplication and failure to reuse existing code (grade A-/B)
- Agent PRs ignore reuse opportunities and show higher redundancy than human PRs (arXiv:2601.21276).
- In multi-turn work, agents leave duplicated logic in 50.8% of task chains by turn 5 and stop exploring existing repo code (arXiv:2609.35357).
- Repetition is pervasive across 19 code LLMs at character, statement and block level, 20 patterns (arXiv:2504.12608). AI code is "more repetitive" over 500k samples (arXiv:2508.21634) and shows "repetitive boilerplate" (arXiv:2609.12708). Cursor-built projects list Code Duplication first among design issues (arXiv:2604.06373). Detector-flagged LLM code shows substantial intra-repo clones (arXiv:2607.01867).
- Industry lead, not peer reviewed, numbers unverified (read from a search snippet only): GitClear reports copy/pasted lines rising from 8.3% to 12.3% of changed lines and 2024 being the first year copy/paste exceeded moved code (gitclear.com/ai_assistant_code_quality_2025_research). Its attribution to AI is temporal correlation, not authorship.
- Deterministic: **yes** (normalized-line shingle hashing within added lines and against existing files).
- False positives: high base rate in human code. 18.5% of lines in 153 Apache projects are clone lines (arXiv:2309.01116). Use a minimum block size and compare to the repo's own baseline.

### 3. Complexity growth after agent adoption (grade A-, but direction depends on unit)
- Repo-level DiD on AIDev: static-analysis warnings +~18% and cognitive complexity +~39%, persisting after velocity gains fade (arXiv:2601.13597). Cursor adoption: persistent rise in warnings and complexity (arXiv:2511.04427). A later causal study finds a smaller effect, about +11% cognitive complexity per Python function, "a quarter of the prior estimate" (arXiv:2607.01810). Repos without committed AI config show +53% vs +27% (arXiv:2608.25241).
- Contradiction to state plainly: at function level, AI code is "roughly half the size and branching of human code" (arXiv:2609.12708) and "shorter yet more complicated" than canonical solutions (arXiv:2407.06153). Architectural smell counts did not change after adoption (+1.1%, p=0.82, arXiv:2606.13298). These measure different things (repo totals vs single functions vs architecture), so they are not direct contradictions, but they mean a per-function complexity threshold is a weak AI signal.
- Deterministic: **yes** for a delta on changed functions (AST nesting/branch count).
- False positives: high. Use "complexity of touched function increased by more than X vs before", not absolute thresholds.

### 4. Unused constructs, leftover debugging, hardcoded values (grade B)
- AI code is "more prone to unused constructs and hardcoded debugging" (arXiv:2508.21634, 500k+ samples; no effect size in abstract).
- In 1M LLM Python completions, Undefined Name and Unused Variable are the most common static errors (arXiv:2306.03203).
- 84% of 100 LLM files had a library error, including unused and missing imports (arXiv:2610.00622).
- Agent build-code PRs: hardcoded paths/URLs and lack of error handling among 364 smells (arXiv:2601.16839).
- A notable share of agent-generated functions is deleted during review; deletion predictable at AUC 87.1% (arXiv:2602.17091).
- Deterministic: **yes** (Python `ast`: unused imports, unused locals, functions added but never referenced; regex for `print(`/`console.log`/`debugger` in non-test added lines).
- False positives: low to moderate (CLI tools print legitimately; public API functions are unreferenced by design).

### 5. Weak tests: no oracle, prints instead of asserts, over-mocking (grade B+)
- 80.2% of 86,156 agent test-file patches have weak or no explicit oracle signals (arXiv:2606.18168).
- Agent test files contain more print statements than assertions (arXiv:2602.07900).
- 36% of coding-agent commits add mocks vs 26% of non-agent commits (arXiv:2602.00409).
- LLM tests show Assertion Roulette and Magic Number Test smells, overlapping with human test smells (arXiv:2410.10628). 8 to 17% of LLM regression tests assert buggy behavior (arXiv:2610.11835, not detectable statically).
- Counterpoint: within repos, agent-supported PRs add tests more often (OR 1.50 to 1.58) and their tests are structurally similar to human ones (arXiv:2610.35297).
- Deterministic: **yes** (test function with zero asserts; print count > assert count; mock/patch count per test).
- False positives: moderate (smoke tests, pytest fixtures, snapshot tests).

### 6. Short-lived code and follow-up fixes (grade B, not a single-diff check)
- Agent-introduced symbols are removed sooner (median 3 vs 34 days) and more often (symbol churn 7.33% vs 4.10%) (arXiv:2601.17627).
- Merged agent PRs attract verified follow-up fixes at 1.62x the odds of human PRs (arXiv:2609.26847); more corrective maintenance (arXiv:2607.09902; 49.1% vs 37.9% corrective in arXiv:2611.28153).
- Counter-evidence: agent lines are modified later than human lines (HR 0.83, arXiv:2601.16809); reverts are vendor-specific, Codex 6.1% vs human 11.5% vs Devin 14.5% (arXiv:2609.17598).
- Deterministic: only with git history (e.g. "this diff rewrites code added in the last N days"). Not a code-style check.

### 7. Verbose comments and documentation (grade C)
- Comment-to-Code Ratio is the "sole universal discriminator" in a SHAP analysis across four LLMs, but its magnitude "varies drastically across models" (arXiv:2409.01382).
- LLM code "tends toward excessive verbosity, with elaborate documentation and defensive patterns" (arXiv:2511.13972, N=160 programs, one task).
- About one fifth of comments from the best of three LLMs contained demonstrably inaccurate statements (arXiv:2406.14836).
- arXiv:2601.13597 measured comment density as an outcome but its abstract reports no number for it; I did not read the full text.
- Not found: a numeric human-vs-LLM comment-density gap. Unsupported as a quantified claim.
- Deterministic: **partly** (comment-line ratio of added lines vs the file's existing ratio; comments that restate the next line are not reliably detectable without semantics).
- False positives: high (documentation PRs, teaching repos, docstring-mandated projects). Human style is also drifting toward LLM style (Python snake_case functions 40.7% to 49.8%, arXiv:2506.12014).

### 8. Error handling: both too much and too little (grade C)
- Named LLM failure modes: incomplete handling, incorrect handling, and "abuse of try-catch" (arXiv:2309.15606, Java API tasks).
- "Defensive patterns" called out as a verbosity source (arXiv:2511.13972). Exception-handling issues listed among top design issues in Cursor projects (arXiv:2604.06373).
- Opposite direction: >90% of LLM robustness deficiencies are missing conditional checks (arXiv:2503.20197); build PRs lack error handling (arXiv:2601.16839).
- Human baseline: Catch Generic and Over-catch are among the few anti-patterns commonly found in human Java/C# projects (arXiv:1704.00778).
- No study found quantifies broad `except Exception` rates in LLM vs human code. Flag it as general hygiene, not as an AI marker.
- Deterministic: **yes** (`except:`, `except Exception: pass`, empty `catch {}`, re-raise-free handlers that only log).

### 9. Dependencies: hallucinated or unnecessary imports (grade B for chat LLMs, weak for agents)
- Hallucinated packages: at least 5.2% (commercial) and 21.7% (open-source) of package references over 576k samples (arXiv:2406.10279); 2026 frontier models 3.6 to 5.0% of mentions (arXiv:2605.17062).
- LLMs overuse popular libraries such as NumPy, unnecessary in up to 45% of cases (arXiv:2503.17181).
- Agents in PRs import libraries in 29.5% of PRs but add new dependencies in only 1.3%, and pin versions 75% of the time (arXiv:2512.11589). So in agent PRs this is rare.
- Deterministic: **yes offline** (new import not in stdlib list and not in the repo's manifest/lockfile). Registry existence needs network, out of scope for a no-network checker.

### 10. Security smells (grade B, mixed direction, not AI-specific)
- Copilot snippets in real projects: 29.5% (Python) and 24.2% (JS) have CWE weaknesses (arXiv:2310.02059); ~40% of 1,689 Copilot scenario programs vulnerable (arXiv:2108.09293), falling to 27.25% in a replication (arXiv:2311.11177).
- But agent code was less likely than human code to contain a security smell, OR 0.63, "driven by fewer hardcoded credentials and eval-style constructs" (arXiv:2609.17598). 87.9% of AI-attributed GitHub files had no CWE-mapped finding (arXiv:2510.26103).
- Deterministic: yes for a few patterns (hardcoded secrets, `eval`, `shell=True`), but this is not a style signal of AI authorship. Leave to existing scanners.

### Also supported, PR-level rather than code-level
- PR text claims changes the diff does not contain: 1.7% of agent PRs have high message-code inconsistency, 45.4% of those "claim unimplemented changes"; acceptance 28.3% vs 80.0% (arXiv:2601.04886). Checkable: files or symbols named in the PR/commit message that are absent from the diff.
- 63.2% of AI PRs change code without updating docs (arXiv:2610.27381).

## What is checkable deterministically on a diff (stdlib only)

| Check | Pattern # | Literature support | FP risk | Notes |
|---|---|---|---|---|
| Diff scope: changed lines, files, hunks outside task files, reformat-only hunks | 1 | A | medium | relative to repo median PR size |
| Duplicate blocks (added vs added, added vs existing) | 2 | A-/B | medium-high | >= 6 normalized lines; compare to repo baseline |
| Unused imports / locals, new never-referenced functions | 4 | B | low-medium | Python via `ast`; others regex-lite |
| Debug leftovers (`print`, `console.log`, `debugger`) outside tests/CLI | 4 | B | low-medium | allowlist CLI entry points |
| Tests with no assert, prints > asserts, mock-heavy tests | 5 | B+ | medium | test paths only |
| Swallowed / catch-all exception handlers | 8 | C | medium | hygiene, not AI marker |
| Complexity increase in touched functions | 3 | A- (repo), weak (function) | high | delta only |
| Comment ratio of added lines vs file baseline | 7 | C | high | outlier-only, warn level |
| New import not in stdlib or manifest | 9 | B (chat), weak (agents) | low | offline |
| Commit/PR message names files absent from diff | PR-level | B | low | cheap string check |
| Churn of recently added code | 6 | B | n/a | needs history, optional |

## False-positive concerns (patterns humans also write)

- Clones are common in human code (18.5% of lines, arXiv:2309.01116); generic catches are common human anti-patterns (arXiv:1704.00778); human tests share the same smells (arXiv:2410.10628); human style is converging on LLM style (arXiv:2506.12014). Every check needs a repo-relative baseline, not a global threshold.
- Whitespace, indentation and blank-line features drive academic detectors (arXiv:2601.19264, arXiv:2403.04013, arXiv:2401.06461) but formatters erase them and they are "gameable" (arXiv:2403.04013). Do not use them.
- Effect sizes come mostly from benchmarks and AIDev. Real-world per-line differences may be small (arXiv:2603.27130).

## Recommendations for the checker

1. **Name it hygiene, not detection.** Report "this diff has X", never "this looks AI-written". The literature does not support a reliable authorship verdict from code (arXiv:2610.36229, arXiv:2608.00966).
2. **Ship first the four checks with the best evidence-to-FP ratio:** (a) unused imports/locals and never-referenced new functions, (b) debug leftovers, (c) assertion-free tests, (d) duplicate blocks against the existing repo. All are `ast`/hashing, stdlib, deterministic.
3. **Second tier, warn-only, repo-relative:** diff scope outliers, complexity delta, comment-ratio outliers, catch-all handlers.
4. **Cheap PR-level check:** message-vs-diff consistency (names in the message that the diff never touches).
5. **Skip:** stylometric/whitespace signals, perplexity, security scanning (existing tools do it), package-registry lookups (needs network).
6. **Calibrate on the user's own history:** compute each metric's distribution on the repo's last N human commits and flag only above, say, the 90th percentile. This addresses the FP concerns above more than any fixed threshold.

## Not done / not verified

- I read abstracts, not full texts: the full abstract for about 20 of the 64 cited papers, and for the rest the results sentences of the abstract (every sentence carrying a number or a finding). Numbers are as stated in abstracts.
- No ACM DL / IEEE Xplore / Semantic Scholar direct queries; coverage is what the firecrawl research index (arXiv-heavy) returned for 25 of my queries, plus results saved by sibling searches in the same session folder that matched code topics.
- GitClear figures come from a search-result snippet, not the PDF.
- Peer-review status and retractions were not checked.
