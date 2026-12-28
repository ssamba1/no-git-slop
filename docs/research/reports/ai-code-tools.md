# B1 report: AI-styled code patterns a diff check could flag

Scope: GitHub repos, tools and practitioner sources (papers are covered by a sibling agent). Checked 2026-11-27. Source list and counts: [ai-code-tools-coverage.md](ai-code-tools-coverage.md) (220 sources opened, 211 of them GitHub repos, plus 837 agent rule files scanned in bulk).

## Bottom line

- The practitioner canon is consistent across independent tools: swallowed errors, narration and meta comments, placeholder stubs, type and lint escape hatches, debug prints, test gaming, hidden fallbacks, hallucinated imports, and an over-engineering cluster (defensive checks, single-use abstractions, thin wrappers, duplicate helpers).
- **Evidence is consensus, not measurement.** No source I opened publishes per-pattern prevalence or false-positive rates for AI vs human code. The only quantitative comparisons are two self-reported aggregate benchmarks (slop-scan, vibecop), and aislop's research-program FP table is an empty template. Per-pattern numbers belong to the sibling paper search.
- About two thirds of the canon can be caught on added diff lines with stdlib regex plus Python `ast`, at warn level. The rest (duplicate logic across files, hallucinated packages for non-Python languages, god functions) should stay delegated to aislop, ruff, jscpd, knip and vulture, which no-git-slop already calls through `check --deep` (`src/no_git_slop/integrations.py:21-26`).
- no-git-slop today has no code-content rules: `rules.py` judges new files by name, copy suffix, junk type and whole-file similarity only (`src/no_git_slop/rules.py:22-76`, `near_duplicate` at line 187).

## How evidence strength is graded

- **Strong**: implemented by 5 or more independent deterministic tools I read, and named by at least one practitioner source (issue, HN thread, or rule-file ban).
- **Moderate**: 2 to 4 tools, or practitioner sources only.
- **Weak**: one tool, or a claim with no checker behind it.

"Tools I read" means I read the rule table or rules doc (marked "read" in the coverage file). Keyword-mention counts over all 211 READMEs are given where useful but are noisy (a mention is not an implemented rule).

"Cheap deterministic check" is judged for no-git-slop's constraints: Python stdlib only, input is a diff (plus optional read of the full new file), no network, no LLM. **yes** = low false positives at warn level with the suggested check; **risky** = feasible but expect real false positives, ship as warn or info and allow suppression; **no** = needs cross-file semantics, type info or judgment, delegate.

## What agent rule files actually ban

Directive lines (negation word plus habit word on one line) in four corpora, counted by `rulefiles.py` regexes. These are lower bounds: the regex misses multi-line phrasings.

| Corpus | Files | Limits comments | Bans emoji | Swallowed/broad except | Placeholders/TODO | Over-engineering | Duplicate code / reuse |
|---|---:|---:|---:|---:|---:|---:|---:|
| [awesome-cursorrules](https://github.com/PatrickJS/awesome-cursorrules) `.mdc` | 257 | 12 (5%) | 1 (0%) | 3 (1%) | 14 (5%) | 3 (1%) | 21 (8%) |
| [awesome-copilot](https://github.com/github/awesome-copilot) `*.instructions.md` | 196 | 17 (9%) | 2 (1%) | 7 (4%) | 8 (4%) | 3 (2%) | 12 (6%) |
| CLAUDE.md sample (code search, first 200 hits) | 192 | 11 (6%) | 3 (2%) | 7 (4%) | 9 (5%) | 6 (3%) | 18 (9%) |
| AGENTS.md sample (code search, first 200 hits) | 192 | 15 (8%) | 2 (1%) | 3 (2%) | 10 (5%) | 10 (5%) | 29 (15%) |

Reading: explicit bans on these habits are rare in shared rule files (single digits per habit). The curated collections are mostly framework style guides. The code-search samples are biased (the query term was `code`, and GitHub ranks results) and are not a random sample of repos. GitHub code-search `total_count` for single phrases (for example `"no emojis" filename:AGENTS.md` = 3,464, `"do not add comments" filename:AGENTS.md` = 2,520) are approximate API totals and count mentions, not bans, so they are weak evidence. The strongest practitioner signal that rules alone fail is [anthropics/claude-code#65961](https://github.com/anthropics/claude-code/issues/65961) (open, 259 reactions on 2026-11-27): verbose redundant comments by default, and "a clear, mandatory rule in `CLAUDE.md` does not reliably suppress it".

## Ranked catalog

Ranked by evidence strength first, then by how cheaply and safely a diff check catches it. Each "suggested check" runs on **added lines only** (unified diff `+` lines) and skips test, fixture, vendored and generated paths unless the pattern is about tests.

### 1. Swallowed exceptions (empty catch, `except: pass`, log-and-continue)

- Example: `try: send(msg)` / `except Exception: pass`; `catch (e) {}`; `catch (e) { console.error(e) }` then continue.
- Sources: [aislop](https://github.com/scanaislop/aislop) `ai-slop/swallowed-exception`, `silent-recovery` ([rules doc](https://github.com/scanaislop/aislop/blob/main/docs/rules.md)); [slop-scan](https://github.com/modem-dev/slop-scan) log-and-continue and empty-catch rules; [AI-SLOP-Detector](https://github.com/flamehaven01/AI-SLOP-Detector) `bare_except`, `empty_except` ([PATTERNS.md](https://github.com/flamehaven01/AI-SLOP-Detector/blob/main/docs/PATTERNS.md)); [grain](https://github.com/mmartoccia/grain) `NAKED_EXCEPT`; [vibecheck](https://github.com/yuvrajangadsingh/vibecheck) `no-empty-catch`, `no-pass-except`, `no-console-error-only`; [code-humanizer](https://github.com/LeonardNJU/code-humanizer) pattern 8; existing linters: ruff `S110` try-except-pass, `S112` try-except-continue, `E722` bare-except, `BLE001` blind-except ([ruff rules](https://docs.astral.sh/ruff/rules/)); ESLint `no-empty` ([ESLint rules](https://eslint.org/docs/latest/rules/)). Practitioner: [HN Show HN aislop](https://news.ycombinator.com/item?id=48322956) (empty catch blocks named by the author).
- Evidence: **strong**. Languages: all; best covered in Python, JS/TS, Go (`_ = err`), Java, C#.
- Diff check: **yes**. Python: an added `except` line (bare, `Exception` or `BaseException`) whose next non-blank added line is only `pass`, `...` or `continue`. JS/TS/Java/C#: `catch\s*(\([^)]*\))?\s*\{\s*\}` on one line, or `catch (...) {` followed by `}`. Go: added `_ = <call>(` or `, _ := ` where the dropped value is named `err` in the callee is not knowable, so only flag literal `_ = err`. Log-only catch is **risky** (aislop exempts Python logging that attaches the traceback), keep it at info.

### 2. Comments that restate the next line

- Example: `# increment the counter` above `counter += 1`; `// Import React` above `import React`.
- Sources: aislop `ai-slop/trivial-comment`; [windbag](https://github.com/scale-venture-partners/windbag) `OBVIOUS_COMMENT`; grain `OBVIOUS_COMMENT`; [KarpeSlop](https://github.com/CodeDeficient/KarpeSlop) restating comments; [sloppylint](https://github.com/rsionnach/sloppylint) noise axis; code-humanizer pattern 12; [cursor deslop skill](https://github.com/cursor/plugins/blob/main/cursor-team-kit/skills/deslop/SKILL.md) "extra comments"; [stop-ai-slop](https://github.com/WhiteBite/stop-ai-slop) and [agent-slop](https://github.com/Arkptz/agent-slop) comment gates. Practitioner: [claude-code#65961](https://github.com/anthropics/claude-code/issues/65961); [HN aislop thread](https://news.ycombinator.com/item?id=48322956) ("Comments that add no context or simply restate the field name"). Rule files: comment limits in 5 to 9% of sampled files (table above).
- Evidence: **strong**. Languages: all.
- Diff check: **risky**. Suggested: for an added single-line comment directly followed by an added code line, split both into lowercase words (split identifiers on `_` and camelCase), drop stopwords; flag if the comment has 6 or fewer content words and at least 80% of them appear in the code line. Never flag comments containing `because`, `why`, `must`, `note`, a URL, an issue reference, or a number not present in the code. windbag's examples are a ready fixture set. Ship as warn; a deny here would fight users.

### 3. Meta, change-history and conversational comments

- Example: `# Updated to use the new API`; `// Now returns null instead of throwing`; `# Was missing (SCA-533)`; `# As requested, added validation`; `// Step 2: parse the input`; `# Here's the fixed version`.
- Sources: aislop `ai-slop/meta-comment`; windbag `HISTORY_NARRATION`, `TICKET_ID`, `CROSS_FILE_REF`; agent-slop rule families "change history, session meta, step narration"; stop-ai-slop changelog markers, numbered steps and "This function..." openers in five languages; [ai-slopcheck](https://github.com/Euraika-Labs/ai-slopcheck) "instruction comments, conversational bleed, identity refusals"; [vibecheck](https://github.com/yuvrajangadsingh/vibecheck) `no-ai-attribution`. Practitioner: HN aislop thread ("Meta references to previous code versions, to tasks or todos, or to instructions", and "unnecessarily describe before/after code state"); claude-code#65961 ("making references to the chat with Claude itself").
- Evidence: **strong**. Languages: all (comment syntax only).
- Diff check: **yes**, for a curated phrase list on added comment lines. Low-FP phrases: `as requested`, `per (your|the user'?s) request`, `you asked`, `I('ve| have) (added|updated|changed|fixed)`, `here'?s the (updated|fixed|new)`, `(updated|changed|modified|refactored) to (use|return|handle)`, `now (uses|returns|handles) .* instead of`, `previously,? (this|we|it)`, `used to (be|return)`, `was (missing|broken) (before|until)`, `generated by (chatgpt|claude|copilot|an? ai)`, `as an ai`. Higher-FP (info only): `no longer`, `^step \d+:`, `^(new|updated|fixed):`. A comment containing `TODO(` with an issue id stays exempt, as windbag does.

### 4. Placeholder stubs and elided code

- Example: `def parse(x): pass`; `raise NotImplementedError`; `todo!()`; `throw new Error("Not implemented")`; `// ... rest of the code remains the same`; `# TODO: implement this`.
- Sources: aislop `todo-stub`, `empty-function`, `rust-todo-stub`, `csharp-not-implemented`, `cpp-not-implemented`; AI-SLOP-Detector `pass_placeholder`, `ellipsis_placeholder` (skips `@abstractmethod`, `Protocol`, `@overload`), `not_implemented`, `todo_comment`, `fixme_comment`, `hack_comment`; KarpeSlop "elided-code comments" and "placeholder bodies"; grain `VAGUE_TODO`; vibecheck `no-ai-todo`; ai-slopcheck "stub functions"; ruff `FIX002`, `TD003` (TODO without issue link). Rule files: placeholder/TODO bans in 4 to 5% of sampled files. Practitioner: [justinmckelvey.com tells](https://justinmckelvey.com/blog/how-to-tell-if-code-was-written-by-ai) ("TODO blocks in production", search excerpt only).
- Evidence: **strong**. Languages: all.
- Diff check: **yes**. (a) Elision comments: added comment matching `\.\.\.\s*(rest|remaining|existing|other|previous)\b|(rest|remainder) of (the )?(code|file|implementation)|(code|implementation) (remains|stays) (the )?(same|unchanged)|implementation (goes )?here|your (code|logic) here`. Very low FP and directly harmful (the agent deleted code). Recommend **deny**. (b) Python via `ast` on the new file: added function whose body is only `pass`, `...`, or `raise NotImplementedError`, excluding abstract, Protocol, overload and test-double classes. (c) Added `TODO`/`FIXME` without an issue ref or owner: warn (TD003 semantics).

### 5. Type-checker and lint escape hatches

- Example: `value as any`; `x as unknown as User`; `// @ts-ignore`; `# type: ignore`; `# noqa` with no code; `/* eslint-disable */`; `cast(Any, v)`.
- Sources: aislop `unsafe-type-assertion`, `double-type-assertion`, `ts-directive`, `csharp-null-forgiving`, `csharp-suppressed-warning`; AI-SLOP-Detector `lint_escape` (bare `# noqa` high, `# type: ignore` medium); KarpeSlop (`any`, casts, `!`, blanket `eslint-disable`); [dmmulroy/anti-slop](https://github.com/dmmulroy/anti-slop) `no-chained-type-assertions`, `require-safety-comment-for-type-assertion`; Python ports [TinyFrontier/anti-slop-py](https://github.com/TinyFrontier/anti-slop-py), [infoslack/anti-slop-py](https://github.com/infoslack/anti-slop-py) `ASP001`, [zaterka/anti-slop-python](https://github.com/zaterka/anti-slop-python); [antfu/eslint-plugin-slop](https://github.com/antfu/eslint-plugin-slop) `no-chained-type-assertions`; cursor deslop ("Casts to `any` used only to bypass type issues"); ruff `PGH003` blanket-type-ignore, `PGH004` blanket-noqa. Practitioner: [HN thread 47446373](https://news.ycombinator.com/item?id=47446373) excerpt (use a linter and apply a "ratchet" in CI so that the LLM cannot use ignore comments; search excerpt only).
- Evidence: **strong**. Languages: TS/JS, Python, C#, Rust (`unwrap`), Go.
- Diff check: **yes**. Added lines matching `\bas any\b`, `as unknown as`, `@ts-(ignore|nocheck)`, `eslint-disable(?!-next-line \S)`, `#\s*type:\s*ignore(?!\[)`, `#\s*noqa(?!:)`, `#\s*pylint:\s*disable`. Warn unless the same or previous line has a justification comment (dmmulroy's `SAFETY:` convention). This is also the bypass an agent uses after a lint gate denies it, so it pairs well with no-git-slop's self-protection rules.

### 6. Test gaming (skips, tautologies, deleted asserts, test-aware production code)

- Example: adding `@pytest.mark.skip` to a failing test; `assert True`; `expect(true).toBe(true)`; replacing `assert total == 42` with `assert total`; wrapping asserts in `try/except: pass`; `if "pytest" in sys.modules: return expected`.
- Sources: [slopgate](https://github.com/Shinraya-Tech-Labs/slopgate) (Python AST: deleted asserts, tautologies, added skip/skipif(True)/xfail, try/except around asserts, test files that assert nothing); aislop `ai-slop/tautological-test`; code-humanizer patterns 15 and 16 (tests that assert the mock, trivial assertions); dmmulroy and Python ports `no-module-mocking`. Practitioner leads (titles only, not opened): claude-code issues [#8945](https://github.com/anthropics/claude-code/issues/8945) "prevent mocked integration tests", [#110483](https://github.com/anthropics/claude-code/issues/110483) "unflagged mock-data checks". Rule files: "make tests pass" style bans in only 0 to 2% of sampled files.
- Evidence: **moderate** (2 deterministic tools read plus the humanizer catalog; the strongest rationale is that it is exactly what a verify gate invites). Languages: Python, JS/TS (Jest/Vitest), any xUnit.
- Diff check: **yes**, and it is diff-native. (a) Added `@pytest.mark.skip`, `@pytest.mark.xfail`, `skipif(True`, `unittest.skip`, `\b(it|test|describe)\.skip\(`, `\bx(it|describe)\(`, `\.only\(`. (b) In test files: net removed `assert`/`expect(` lines with no added ones in the same hunk. (c) `assert True`, `expect\((true|1)\)\.toBe\(\1\)`. (d) Non-test file references `pytest`, `sys.modules`, `NODE_ENV === ['"]test`, `JEST_WORKER_ID`. Recommend deny for (a) and (b) when no-git-slop's `verify` command failed earlier in the session, warn otherwise.

### 7. Debug prints and console leftovers

- Example: `print("DEBUG:", resp)`; `console.log(data)`; `dbg!(x)`; `fmt.Println` in a library.
- Sources: aislop `console-leftover`, `python-print-debug`, `csharp-console-leftover`, `cpp-iostream-leftover`; AI-SLOP-Detector `js_console_log`, `go_fmt_print`, `rust_dbg_macro`; vibecheck `no-console-pollution`, `no-py-print`; KarpeSlop (`console.log` in app code); code-humanizer pattern 14; ruff `T201`, `T203`. Rule files: 1 to 2% ban them.
- Evidence: **strong** (many tools), though it is a generic hygiene habit as much as an AI tell. Languages: all.
- Diff check: **yes with path filters**. Added `print(`, `console.(log|debug)\(`, `dbg!\(`, `fmt.Print` in non-test files; skip files under `bin/`, `scripts/`, `cli`, `__main__.py`, files containing `if __name__ == "__main__"` or a shebang, and `examples/`. Treat strings starting with `DEBUG`, `>>>`, or a variable-dump shape (`print(f"{x=}")`, `print("x:", x)`) as the high-confidence subset.

### 8. Hidden fallbacks (failure turned into a plausible value)

- Example: `except Exception: return []`; `.catch(() => ({ items: [] }))`; `data.get("a", {}).get("b", {})`; `count ?? 0` where missing input should be an error.
- Sources: aislop `hidden-fallback`, `python-chained-dict-get`; slop-scan error-obscuring catch and promise `.catch()` default fallbacks; AI-SLOP-Detector `failure_as_success`; code-humanizer pattern 8 ("crashes converted into corruption"). Practitioner: HN aislop thread ("LLMs' desire to add layers of redundant safeguards with things like null coalescing operators and defensive fallbacks so that there's always some default value").
- Evidence: **moderate** (4 tools, one practitioner thread). Languages: Python, JS/TS.
- Diff check: **risky**. The narrow forms are reasonably safe: an added broad `except` whose body is a single `return` of a literal (`None`, `""`, `[]`, `{}`, `0`, `False`) or of the same value the success path returns; `.catch\(\s*\(\)\s*=>\s*(\[\]|\{\}|null|''|""|0)` ; two or more chained `.get(..., {})`. Generic `??` and `or {}` are **no** (too common in correct code).

### 9. Hallucinated imports and packages

- Example: `import fastjsonx` (no such dependency); `from requests_helpers import retry`; JS import of a package missing from `package.json`.
- Sources: aislop `hallucinated-import` (JS/TS manifest check); KarpeSlop (names a module does not export, files that do not exist, packages not on npm); AI-SLOP-Detector `phantom_import`, `phantom_member`; sloppylint; slopgate (stdlib methods such as `json.loads_async`); 98 repos whose name or description mentions slopsquatting appeared in search listings, not opened (for example [SlopSquatShield](https://github.com/agivanttechnologies/SlopSquatShield), [slopcheck](https://github.com/mattschaller/slopcheck)). sloppylint's README claim that 20% of AI package imports are non-existent has no source there (unverified here; the sibling paper search should confirm or reject it).
- Evidence: **strong** as a recognized failure. Languages: Python, JS/TS mainly.
- Diff check: **risky** for Python, **no** for others in stdlib-only form. Python: top-level module of each added import is not in `sys.stdlib_module_names` (3.10+), not a local package/module in the repo, and not declared in `pyproject.toml`/`requirements*.txt`. False positives come from import name vs distribution name (`yaml`/PyYAML, `cv2`/opencv-python, `PIL`/Pillow), so the check must say "not declared" rather than "does not exist", and needs a small alias map. JS: missing from `package.json` dependencies is cheap and fairly safe (aislop does exactly this). Never call a registry at hook time.

### 10. Needless defensive checks and excess error handling

- Example: `if x is not None and isinstance(x, dict) and "id" in x:` on a value just built two lines above; `try/except` around every call in a trusted internal path; `typeof cb === "function"` guards on a typed parameter.
- Sources: cursor deslop ("Defensive checks or try/catch blocks that are abnormal for trusted code paths"); [moyu linter](https://github.com/uucz/moyu/blob/main/linter/README.md) `error-handling` (try/catch/raise/throw lines over 25% of added code lines, minimum 3) and `type-checks` (3 or more added `isinstance`/`typeof`/`Array.isArray`); aislop `python-isinstance-ladder`; dmmulroy `no-runtime-typeof`; infoslack `ASP002`; code-humanizer patterns 10 and 11; [HERO](https://github.com/wanshuiyin/HERO-Anti-OverDefense/blob/main/RULES.md) "Edge cases: defending inputs that do not occur here"; [karpathy CLAUDE.md](https://github.com/multica-ai/andrej-karpathy-skills) "No error handling for impossible scenarios". Practitioner: justinmckelvey.com excerpt ("Beautiful try/catch blocks on every function").
- Evidence: **moderate** (strong practitioner agreement, few deterministic implementations, all threshold-based). Languages: all.
- Diff check: **risky**. Borrow moyu's ratio and count thresholds as a single warn finding per diff, not per line. Judging "trusted path" is not deterministic.

### 11. Single-use abstraction and speculative structure

- Example: `class StorageBackend(ABC)` with one implementation; `PaymentStrategyFactory` with one strategy; a class with only static methods; a new config flag read in one place.
- Sources: grain `SINGLE_IMPL_ABC`; AI-SLOP-Detector `interface_only_class`; antfu `no-static-only-class`; moyu `abstractions` (Factory/Strategy/Builder names, or 3+ classes/interfaces in one file); code-humanizer patterns 4, 5, 7; karpathy ("No abstractions for single-use code", "No flexibility or configurability that wasn't requested"); HERO "Overbuild"; moyu README problem list (Chinese: interface + factory + strategy for a simple feature). Rule files: over-engineering bans in 1 to 5%.
- Evidence: **moderate**. Languages: OO languages, Python, TS.
- Diff check: **risky**. Python via `ast`: an added class that subclasses `ABC`/`Protocol` and has exactly one subclass in the repo; an added class with only `@staticmethod` members. Name-based (`(Factory|Strategy|Builder|Provider|Manager)$` on a new class) is info only.

### 12. Reimplemented or duplicated helpers

- Example: a new `_slugify()` next to an existing `utils.slugify`; `parse_date_v2` alongside `parse_date`; the same block pasted into several scripts.
- Sources: code-humanizer pattern 1 ("the signature tell") and 2 (`_v2`/`_new` clones), with its own anecdote of a helper pasted into 20 of 22 scripts that drifted; AI-SLOP-Detector `exact_duplicate_pair`, `function_clone_cluster`; aislop `duplicate-type-declaration`; [deslop-js](https://github.com/millionco/deslop-js) duplicate blocks; [jscpd](https://github.com/kucherenko/jscpd). Most-mentioned concept in the README tally (100 of 211 READMEs mention duplication, noisy). Rule files: "reuse / don't duplicate" is the most common ban in every corpus (6 to 15%).
- Evidence: **strong** consensus. Languages: all.
- Diff check: **risky** in general, **yes** for one narrow case. Python via `ast`: a new function whose body, after renaming locals and dropping docstrings, hashes equal to an existing function in the repo (exact clone). Near-clones need jscpd (already integrated). no-git-slop's `index` command and whole-file `near_duplicate` already cover the file-level half.

### 13. Thin pass-through wrappers

- Example: `def get_user(id): return fetch_user(id)`.
- Sources: aislop `thin-wrapper` (only forwards its own parameters unchanged); slop-scan pass-through wrappers; antfu `no-trivial-functions` (low-use forwarding functions, not exported); code-humanizer pattern 6.
- Evidence: **moderate** (4 sources). Languages: all.
- Diff check: **yes** for Python via `ast`: added function whose body (minus docstring) is one `return call(...)` with exactly its own parameters in the same order and no transformation. Skip methods overriding a base, decorated functions, and public API modules (`__init__.py` exports). Warn.

### 14. Unused parameters and unused imports in new code

- Example: `def handler(event, context, retries=3):` where `retries` is never read; an import left over from a deleted attempt.
- Sources: AI-SLOP-Detector `ignored_parameter`; aislop `unused-import`; code-humanizer pattern 14; karpathy ("Remove imports/variables/functions that YOUR changes made unused"); ruff `F401`, `F841`, `ARG001`, `ARG002`; vulture; knip.
- Evidence: **moderate** as an AI tell, strong as a lint. Languages: all.
- Diff check: **yes** for Python new files via `ast` (names imported but never loaded; parameters with defaults never read). Delegate everything else to ruff, vulture, knip.

### 15. Verbose or restated docstrings

- Example: `def get_user_name(user): """Get the user name."""`; a 15-line Args/Returns block on a three-line helper; docstrings added to untouched existing functions.
- Sources: grain `RESTATED_DOCSTRING`; aislop `narrative-comment` (JSDoc preambles), `csharp-redundant-doc-comment`; moyu `docstrings` (added to existing functions, or over 12 lines per function); slopgate docstring-to-code ratio; code-humanizer pattern 13; jantimon `max-comment-lines`; antfu `max-comment-length` (default 50 words).
- Evidence: **moderate**. Languages: Python, JS/TS, C#.
- Diff check: **risky**. Restated docstring: first line's content words are a subset of the function name's words. Size: docstring lines over 12, or docstring lines exceeding body lines for a function under 10 lines. Docstrings added to existing functions in a diff whose task did not touch them: needs the diff context, info only.

### 16. Decorative banner and separator comments

- Example: `# ==================== HELPERS ====================`; `// -----------------`.
- Sources: aislop `narrative-comment` (decorative separators, section headers); [jantimon/eslint-plugin-no-comment-slop](https://github.com/jantimon/eslint-plugin-no-comment-slop) `no-banner-comment`; [agent-slop-lint](https://github.com/JordanGunn/agent-slop-lint) section-divider comments; code-humanizer pattern 14.
- Evidence: **moderate**. Languages: all.
- Diff check: **yes**: added comment line containing a run of 5 or more of the same character from `=-*#~/` (excluding Markdown files, license headers and RST). Warn, since some teams use banners deliberately; skip when the file already contained banners before the diff.

### 17. Em dashes and inflated vocabulary in comments

- Example: `// Robust, seamless handling of edge cases`; comment prose containing U+2014.
- Sources: antfu `no-em-dash` (any U+2014 literal) and `no-jargon`; jantimon `no-em-dash`, `no-jargon`, `no-prose-semicolon`; grain `HEDGE_WORD`; windbag `HEDGE_LANGUAGE` ("should work", "hopefully"); KarpeSlop hedging comments.
- Evidence: **moderate** (5 tools, all comment-prose rules). Languages: all.
- Diff check: **yes** for U+2014 in added comment lines (and in strings if the owner wants a global ban, as this project's owner does). Jargon and hedge lists are **risky**; keep them at info and configurable.

### 18. Emoji in code, comments and log messages

- Example: `logger.info("<U+2705> Done!")`; `# <U+1F680> Fast path` (emoji shown as code points).
- Sources: Reddit r/AskProgramming thread excerpt ("emojis in comments", search excerpt only, [link](https://www.reddit.com/r/AskProgramming/comments/1svp5rb/what_are_some_telltale_signs_of_ai_generated_code/)); [mdxabu.com](https://mdxabu.com/techlog/ai-patterns/) excerpt (rocket ships and sparkles); rule files ban emoji in 0 to 2% of sampled files; approximate code-search total of 3,464 AGENTS.md files containing "no emojis". Among checkers I read, none had a dedicated emoji-in-code rule (peakoss/anti-slop caps emoji in PR text, already covered in no-git-slop's survey).
- Evidence: **moderate** (practitioner only, no tool). Languages: all.
- Diff check: **yes**: added lines in code files containing code points in U+1F300 to U+1FAFF, U+2600 to U+27BF, or U+2705/U+274C/U+2728, outside test fixtures, i18n/locale files and UI copy directories. Low cost; FP mainly in intentional UI strings, so warn. Related and cheaper still: stop-ai-slop flags zero-width characters (U+200B, U+200C, U+2060, U+FEFF) and BiDi controls on raw lines while sparing ZWJ inside emoji sequences, a near-zero-FP check worth copying.

### 19. Generic or numbered names

- Example: `data2`, `temp1`, `helper_1`, `result_final`, `process_data()`.
- Sources: aislop `generic-naming` (info); grain `GENERIC_VARNAME`; AI-SLOP-Detector `placeholder_variable_naming`; justinmckelvey.com excerpt (`data2`, `result_final`).
- Evidence: **moderate**. Languages: all.
- Diff check: **yes** for the numbered form only: added definitions matching `\b(data|temp|tmp|result|res|val|item|obj|helper|func)_?\d+\b` or `_(final|new|fixed|v\d)\b` on identifiers (the code-level twin of no-git-slop's file-copy suffix rule). `process_data`-style names are **risky**.

### 20. Try/except around imports (unjustified optional-dependency fallback)

- Example: `try: import ujson as json` / `except ImportError: import json`.
- Sources: code-humanizer pattern 9 ("with no benchmark, no extras entry, no fallback test"); AI-SLOP-Detector `undeclared_optional_dependency` (ImportError-guarded import not listed in optional dependencies) and `empty_except` (low for an import guard).
- Evidence: **weak to moderate** (2 sources). Languages: Python.
- Diff check: **yes**: added `try:` whose body is only imports and whose handler catches `ImportError`/`ModuleNotFoundError`; downgrade to info when the guarded package is listed under `[project.optional-dependencies]`.

### 21. AI attribution and chat residue inside code

- Example: `// Generated by ChatGPT`; `# As an AI language model...`; `# I hope this helps!`.
- Sources: vibecheck `no-ai-attribution` (autofixable); ai-slopcheck "conversational bleed, identity refusals". no-git-slop already blocks chat-paste phrases in PR text (README, "Bad pushes and PRs").
- Evidence: **weak to moderate** (2 tools). Languages: all.
- Diff check: **yes**: reuse the existing PR-text phrase list on added comment and string lines. Near-zero FP.

### 22. Hardcoded URLs, IDs and secrets

- Example: `API = "http://localhost:3000"`; a project ID literal; an API key.
- Sources: aislop `hardcoded-url`, `hardcoded-id`; vibecheck `no-hardcoded-secrets`. Rule files: "hardcode" bans are the single most common directive in awesome-copilot (33 of 196, 17%) and 7 to 8% elsewhere, but these mix secrets with magic values.
- Evidence: **moderate**, and not AI-specific. Languages: all.
- Diff check: **risky**. Secrets belong to dedicated scanners. `localhost`/`127.0.0.1` URLs in non-test, non-config source files is a cheap info check.

### 23. Cross-language leakage and Python footguns

- Example: `items.push(x)` on a Python list; `s.length`; `def f(x=[])`.
- Sources: AI-SLOP-Detector `js_push`, `java_equals`, `csharp_length`, `mutable_default_arg`; sloppylint "100+ patterns" of cross-language leakage; aislop `python-mutable-default`; ruff `B006`.
- Evidence: **weak to moderate** for leakage (2 tools), mutable defaults are a generic Python bug already in ruff.
- Diff check: **yes** for `.push(`/`.equals(` on names bound to list/str literals via `ast` (AI-SLOP-Detector requires proof the receiver is a builtin, which is the right bar). Leave `B006` to ruff.

### 24. Size, nesting and complexity

- Example: 120-line functions, 5-level nesting.
- Sources: nearly every tool (aislop, AI-SLOP-Detector `god_function`, `deep_nesting`; vibecheck `no-god-function`, `no-deep-nesting`; ruff `C901`, `PLR0913`).
- Evidence: strong as a general smell, **weak** as an AI-specific tell.
- Diff check: **no** for no-git-slop (needs parsers per language and is generic). no-git-slop's existing `diffBudget`/`commitLineBudget` cover the diff-size side.

## Quantitative claims found (all self-reported, none independently verified)

- [slop-scan](https://github.com/modem-dev/slop-scan) README: pinned benchmark of AI-generated repos vs mature OSS (mature cohort pinned to commits on or before 2025-01-01). Cohort medians: findings per KLOC 3.04 vs 0.56 (5.39x), blended score 6.91x. JS/TS only, 9 rules, cohort chosen by the author.
- [vibecop](https://github.com/bhvbhushan/vibecop) README: finding density 1.7 to 5.8 per kLOC on four established repos vs 8.0 to 49.6 per kLOC on four vibe-coded repos. Same caveats.
- [moyu](https://github.com/uucz/moyu) README: claims 1,460 controlled experiments showing systematic over-engineering. I did not find the data in the README; unverified.
- [sloppylint](https://github.com/rsionnach/sloppylint) README: "20% of AI package imports reference non-existent libraries", no citation; unverified here.
- aislop's [research program](https://github.com/scanaislop/aislop/blob/main/docs/research-program.md) defines a TP/FP sampling protocol, but its rule-level results table is an empty template. No published FP rates.
- Practitioner false-positive reports exist: the [HN aislop thread](https://news.ycombinator.com/item?id=48322956) includes users reporting "a lot of false positives" (SQLModel's `exec` flagged as Python `exec`) and comment removal mangling multi-line comments. This argues for warn-level defaults and line-scoped checks.

## Existing tools to reuse or integrate rather than rebuild

Licenses are from the GitHub API on 2026-11-27. "none" means the API reported no license, which means no reuse rights by default.

| Tool | License | What to take | How |
|---|---|---|---|
| [scanaislop/aislop](https://github.com/scanaislop/aislop) | MIT | Broadest deterministic canon (50+ rules, 12 languages), `--changes` mode | Already integrated (`aislop scan --changes`). Keep it the main content backstop; map its rule IDs into no-git-slop findings |
| [astral-sh/ruff](https://github.com/astral-sh/ruff) | MIT | `S110`, `S112`, `E722`, `BLE001`, `T201`, `ERA001`, `ARG001`, `F401`, `F841`, `PGH003`, `PGH004`, `TD003`, `TRY203`, `SIM105` | Add as an optional integration: `ruff check --select ... --diff`-style run on changed `.py` files |
| [kucherenko/jscpd](https://github.com/kucherenko/jscpd) | MIT | Clone detection for pattern 12 | Already integrated |
| [jendrikseipp/vulture](https://github.com/jendrikseipp/vulture), [webpro-nl/knip](https://github.com/webpro-nl/knip) | MIT, ISC | Dead code and unused exports | Already integrated |
| [scale-venture-partners/windbag](https://github.com/scale-venture-partners/windbag) | MIT | Comment rules with clear good/bad examples (`HISTORY_NARRATION`, `OBVIOUS_COMMENT`, `HEDGE_LANGUAGE`, `TICKET_ID`) | Borrow phrase lists and examples as test fixtures (MIT, attribute); optional integration |
| [WhiteBite/stop-ai-slop](https://github.com/WhiteBite/stop-ai-slop) | MIT | Added-lines-only comment gate, multilingual phrase lists, baseline | Borrow the "scan only `+` lines" design and the RU/DE/FR/ES markers |
| [Arkptz/agent-slop](https://github.com/Arkptz/agent-slop) | Apache-2.0 | Ratchet baseline per session; suppression only with a checkable referent | Borrow the suppression rule (`allow <rule> -- <reason>` must cite URL/issue/path/date) |
| [mmartoccia/grain](https://github.com/mmartoccia/grain) | MIT | `OBVIOUS_COMMENT`, `RESTATED_DOCSTRING`, `VAGUE_TODO`, `SINGLE_IMPL_ABC` | Python, borrow heuristics |
| [flamehaven01/AI-SLOP-Detector](https://github.com/flamehaven01/AI-SLOP-Detector) | MIT | Python AST rules for stubs, `failure_as_success`, `ignored_parameter`, cross-language leakage; "fixes that only hide a finding are forbidden" policy | Borrow rule definitions for the `ast` checks |
| [uucz/moyu](https://github.com/uucz/moyu) | MIT | Diff-level over-engineering thresholds | Borrow thresholds for pattern 10 and 11 as one aggregate warn |
| [Shinraya-Tech-Labs/slopgate](https://github.com/Shinraya-Tech-Labs/slopgate) | Apache-2.0 | Test-tamper detection definitions | Borrow for pattern 6 |
| [modem-dev/slop-scan](https://github.com/modem-dev/slop-scan) | MIT | JS/TS error-obscuring rules and a benchmark method | Reference; optional JS integration |
| [antfu/eslint-plugin-slop](https://github.com/antfu/eslint-plugin-slop), [jantimon/eslint-plugin-no-comment-slop](https://github.com/jantimon/eslint-plugin-no-comment-slop) | MIT, MIT | JS comment rules; antfu's diff-aware `uncommitted` mode | Recommend to JS users in docs; do not reimplement |
| [dmmulroy/anti-slop](https://github.com/dmmulroy/anti-slop), [cloudflare/oxlint-config](https://github.com/cloudflare/oxlint-config) | MIT, Apache-2.0 | TS type-escape rules | Recommend; dmmulroy says to prefer the Cloudflare config |
| [CodeDeficient/KarpeSlop](https://github.com/CodeDeficient/KarpeSlop) | MIT | TS elided-code and fake-package checks | Reference |
| [pylint-dev/pylint](https://github.com/pylint-dev/pylint) | GPL-2.0 | `broad-exception-caught` and similar | Call as a tool only; do not vendor code into an MIT project |
| [peteromallet/desloppify](https://github.com/peteromallet/desloppify), [semgrep/semgrep-rules](https://github.com/semgrep/semgrep-rules), [yuvrajangadsingh/vibecheck](https://github.com/yuvrajangadsingh/vibecheck) | NOASSERTION (all three) | Rule ideas | Check the license file before copying anything |
| [rsionnach/sloppylint](https://github.com/rsionnach/sloppylint), [skew202/antislop](https://github.com/skew202/antislop) | none | Rule ideas only | Do not copy code |
| [peakoss/anti-slop](https://github.com/peakoss/anti-slop) | AGPL-3.0 | PR-side thresholds (already used by `ngs pr`) | Keep reimplementing thresholds, not code |

## Recommended first cut for no-git-slop

A new `code-slop` rule group, warn by default, added-lines-only, stdlib `re` plus `ast` for `.py`, each finding naming the line and a one-line fix:

1. Elided-code comments (pattern 4a), **deny**: it means code was deleted.
2. Swallowed exceptions (pattern 1), warn.
3. Meta and conversational comments from the low-FP phrase list (pattern 3), warn.
4. Escape hatches without a justification comment (pattern 5), warn.
5. Test gaming (pattern 6), deny when the session's verify command failed, else warn.
6. Debug prints with path filters (pattern 7), warn.
7. Em dash and emoji in added code lines (patterns 17, 18), off by default, one config switch.
8. Python `ast` extras: stub bodies, exact-clone functions, thin wrappers, unused imports in new files (patterns 4b, 12, 13, 14), warn.

Everything ranked risky stays at info or is delegated, and every rule needs a fixture corpus of true and false positives before it ships (windbag, grain and AI-SLOP-Detector examples are permissively licensed starting points).

## Limits of this survey

- 26 of the repos marked "used" were read in depth (rule sections or rules docs); 165 related repos were only keyword-scanned, so a rule they implement may be missing from the source lists above.
- Star counts measure attention only; several are implausible for repo age (for example multica-ai/andrej-karpathy-skills at 236,130) and were not investigated.
- Blog and Reddit sources were seen only as search excerpts; they are leads, not verified content.
- claude-code issues other than #65961 were seen by title only.
- No tool's false-positive rate was measured here, and no tool was run.
- Rule-file counts use same-line regexes and a biased code-search sample; they are lower bounds on how often rule files ban these habits.
