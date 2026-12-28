# C1 report: making repos fast and token-cheap for coding agents

Scope: GitHub repos, tools and vendor docs (papers and latency are the sibling track). Checked 2026-11-27. Every source is a row in `agent-friendly-repos-coverage.md` (224 rows: 89 used, 114 related, 21 off-topic). Savings numbers marked "self-reported" come from a tool's own README and were not reproduced here.

What no-git-slop already has (read from `no-git-slop/README.md` and `src/no_git_slop/index.py`): PreToolUse/Stop/git-hook checks for stray files, `no-git-slop index` (one line per function or class signature, stdlib `ast` for Python, regex for JS/TS/Go/Rust/Ruby/Java/Kotlin/C#/Swift/PHP, skips files over 500 KB, stops at 400 lines), and adapters for Codex, Gemini CLI and Cursor hooks.

## The size question: what vendors actually state

| Agent | File | Stated guidance | Hard limit | Source |
|---|---|---|---|---|
| Claude Code | CLAUDE.md | "target under 200 lines per CLAUDE.md file" | Launch-time file over 4 MiB is skipped. On-demand files (subdirectory CLAUDE.md, path-scoped rules) are cut at 40,000 characters on a 200K window, 150,000 on later 1M-window models. Startup warning when a file, or the combined set, is over the recommended length | https://code.claude.com/docs/en/memory (Write effective instructions; troubleshooting) |
| Claude Code | CLAUDE.md | "Aim to keep CLAUDE.md under 200 lines by including only essentials" | | https://code.claude.com/docs/en/costs |
| Codex | AGENTS.md chain | "A short, accurate AGENTS.md is more useful than a long file" (no number) | `project_doc_max_bytes`, 32 KiB by default; Codex "stops adding files once the combined size reaches the limit" | https://developers.openai.com/codex/learn/best-practices ; https://learn.chatgpt.com/docs/agent-configuration/agents-md |
| Cursor | `.cursor/rules` | "Keep rules under 500 lines" | none stated | https://cursor.com/docs/context/rules |
| GitHub Copilot | `.github/copilot-instructions.md` | "Instructions must be no longer than 2 pages." This line sits inside GitHub's sample prompt for generating the file, not in a stated product limit | none stated | https://docs.github.com/en/copilot/customizing-copilot/adding-repository-custom-instructions-for-github-copilot |
| Gemini CLI | GEMINI.md | none stated in the pages read | none stated | https://geminicli.com/docs/cli/gemini-md/ |

Notes:
- The Codex budget is shared across every AGENTS.md from repo root to the working directory, so a large root file can push a nested file out entirely. The docs were inconsistent on this; issue https://github.com/openai/codex/issues/36371 reads the code (`codex-rs/core/src/agents_md.rs`) as cumulative. I did not read the source myself.
- Claude: `@path` imports "don't reduce its context cost" (memory doc), so splitting a file with imports does not shrink it. Block-level HTML comments are stripped before injection, so maintainer notes in `<!-- -->` cost nothing.
- Third-party numbers (not vendor): HumanLayer says "< 300 lines is best" as a consensus claim (https://www.humanlayer.dev/blog/writing-a-good-claude-md); claude-md-lint uses a 150/200 instruction budget of its own (https://github.com/Penloom-Studio/claude-md-lint).

Measured effect of context files at all (two studies, they disagree, and they measure different things):
- https://arxiv.org/abs/2601.20404: with AGENTS.md present, median runtime fell 28.64% and output tokens fell 16.58%, task completion comparable (10 repos, 124 PRs). Measures efficiency on PR tasks.
- https://arxiv.org/abs/2602.11988: context files did not generally raise success and raised inference cost by over 20% on average; repository overviews were not helpful; specific non-standard practices were followed. Measures success on SWE-bench and on repos with developer-written files.
- Reading both together: short files with non-obvious rules look cheap or helpful; overview and architecture prose looks like pure cost. That matches Claude's own advice that the file should hold only what Claude could not work out from the code (https://code.claude.com/docs/en/best-practices).

## Ranked changes for no-git-slop

Ranking weighs size of the likely saving, strength of evidence, and fit for a light stdlib plugin. "Fit: yes" means plain file reads and string checks, no new dependency.

### 1. Warn when always-loaded instruction files pass vendor thresholds
- What: on `doctor`, on commit, and when the agent writes one of these files, measure CLAUDE.md, CLAUDE.local.md, `.claude/rules/*.md` without `paths:`, AGENTS.md chain, GEMINI.md, `.cursor/rules/*`, `.github/copilot-instructions.md`. Warn above 200 lines (Claude), 500 lines (Cursor rules), and when the root-to-leaf AGENTS.md chain passes 32,768 bytes (Codex default). Report lines and bytes, not tokens, so no tokenizer is needed.
- Mechanism: these files are sent on every request (Claude context-window doc lists them under "Before you type anything"); Codex silently drops files past its byte budget.
- Measured saving: none directly for trimming. Related: +20% cost from context files (2602.11988) vs -16.58% output tokens with AGENTS.md (2601.20404).
- Vendor support: thresholds above; Claude also warns at startup itself, so the plugin adds most value for Codex (silent drop) and for commit-time checks across agents.
- Fit: yes. This is PLAN.md workstream 3; the open decision on the starting number can now use the vendor numbers instead of a guess.

### 2. Replace dead ignore files with ones the agent actually honors
- What: detect `.claudeignore` (and `.codexignore`) and say plainly that it does nothing; offer the working equivalent per agent.
- Mechanism and support:
  - Claude Code: "If your project has a `.claudeignore` file, it has no effect, so move its entries into `Read` deny rules" (https://code.claude.com/docs/en/permissions). Deny rules go in `.claude/settings.json` `permissions.deny`, e.g. `Read(./**/vendor/**/*)` (https://code.claude.com/docs/en/large-codebases). Coverage gap: a Bash `grep -r` or `find` over a denied directory still prints matches.
  - Codex: no ignore file. `.codexignore` issues closed (https://github.com/openai/codex/issues/6530, /205); the exclusion request (https://github.com/openai/codex/issues/2847) was closed pointing to beta permission profiles with globs such as `"**/*.env" = "deny"` (https://developers.openai.com/codex/permissions).
  - Cursor: `.cursorignore`, gitignore syntax; terminal and MCP tools are not blocked (https://cursor.com/docs/context/ignore-files).
  - Gemini CLI: `.geminiignore`, restart to apply (https://geminicli.com/docs/cli/gemini-ignore/); `context.fileFiltering.respectGitIgnore` and `respectGeminiIgnore` settings (https://geminicli.com/docs/reference/configuration/).
  - Copilot: content exclusion is configured in repo or org settings, not a file; current docs say agents in the IDE, CLI and app honor it through Copilot tools (https://docs.github.com/en/copilot/concepts/context/content-exclusion). Older sources say agent modes are not covered (https://github.com/github/docs/issues/42617, 2026-03 blog); the current GitHub doc is newer and is the primary source.
  - Aider: `.aiderignore` in git root (https://aider.chat/docs/config/options.html). Cline: `.clineignore`, marked "deprecate soon" (https://docs.cline.bot/customization/clineignore). JetBrains: `.aiignore`.
- Measured: not for tokens. One 40-run test found a `.claudeignore`-listed file was read 12 of 12 times, while a Read deny rule blocked every route except `grep -r` (https://dev.to/rulestack/claude-code-read-a-file-listed-in-claudeignore-12-of-12-times-a-read-deny-rule-blocked-every-read-ijf). Conflict: offsend radar lists `.claudeignore` as a real file (https://radar.offsend.io/ignore-files/); Anthropic's doc says otherwise.
- Fit: yes (write or suggest JSON/text entries; must ask before editing `.claude/settings.json`, which the plugin already treats as protected config).

### 3. Suggest exclusions for checked-in generated code, vendored code, lockfiles and large binaries
- What: scan `git ls-files` with sizes; list tracked lockfiles, minified bundles, generated dirs, vendored trees and files over a byte threshold; suggest the per-agent exclusion from change 2, Git LFS for binaries, or moving generated output out of git.
- Mechanism: one Claude Read call returns up to 25,000 tokens and refuses a whole file over 256 KB (https://code.claude.com/docs/en/tools-reference), so a big lockfile or bundle costs up to a full page per read. Claude's Grep skips gitignored files but Glob does not by default ("Glob doesn't respect `.gitignore` by default", same page; `CLAUDE_CODE_GLOB_NO_IGNORE=false` changes it), and Glob results cap at 100 files sorted by mtime, so build output can crowd out source in listings. Cursor already ignores lockfiles, archives, media and `node_modules/` by default (https://cursor.com/docs/context/ignore-files), so this matters most for Claude, Codex and Gemini.
- Measured: none found that isolates lockfile or binary waste. Not stated by any source I opened.
- Fit: yes.

### 4. Keep agent leftovers out of the tracked tree (existing core, now with a token reason)
- What: the current stray-file, report-file and plan-file checks. Add transcripts, memory dumps and finished plans to the commit checks (PLAN.md workstream 3).
- Mechanism: content search hits everything tracked; old summaries and plans come back as search noise and can contradict current code. Claude's docs note contradictory instructions get picked "arbitrarily" (memory doc, Consistency).
- Measured: none.
- Fit: yes, already built.

### 5. Flag stale references in instruction files
- What: extract backticked paths and commands from CLAUDE.md/AGENTS.md/GEMINI.md and check that the paths exist and the script names exist in package.json, Makefile or pyproject.
- Mechanism: a wrong path sends the agent on a search; existing tools do exactly this (https://github.com/openintelligence-labs/agents-md-lint, https://github.com/ctxlint/Ctxlint).
- Measured: none (both tools cite 2602.11988 for motivation, not their own measurement).
- Fit: yes, cheap.

### 6. Flag content that should not be always-loaded
- What: warn on sections that describe architecture or file layout, and on long multi-step procedures. Suggest skills (load on demand) or path-scoped `.claude/rules/` with `paths:` frontmatter; suggest `<!-- -->` for notes meant for humans.
- Mechanism and support: Claude docs say procedures and part-of-codebase rules belong in skills or path-scoped rules (memory doc) and that describing "architecture and file layout" is outdated advice because "Claude reads the repo itself" (best-practices doc). 2602.11988 found repo overviews unhelpful. Cursor supports scoped rules via `globs`; Copilot via `applyTo` in `.github/instructions`; Gemini via GEMINI.md files it loads just in time when a tool touches a directory; Codex via nested AGENTS.md, but Codex loads the root-to-working-directory chain at start and every file in it counts against the 32 KiB budget.
- Measured: skill bodies are not loaded until used; descriptions are capped at 1,536 chars each (https://code.claude.com/docs/en/skills). No saving figure.
- Fit: partly. Heading-based detection ("Architecture", "Project structure", long numbered lists) is easy; judging content is not. Warn only.

### 7. One instruction file, not four copies
- What: detect duplicated text across CLAUDE.md, AGENTS.md, GEMINI.md and copilot-instructions.md; recommend AGENTS.md as the shared file with a CLAUDE.md containing `@AGENTS.md` (and Gemini `context.fileName` including AGENTS.md). Flag a CLAUDE.md that only says in words to read AGENTS.md.
- Support: Claude reads AGENTS.md directly from v2.1.277 and skips one it already loaded via import; a sentence telling Claude to read AGENTS.md means "Claude sees `AGENTS.md` only if it decides to open the file" (memory doc). On Windows, prefer the import over a symlink (same doc). Copilot CLI discovers copilot-instructions.md, AGENTS.md, CLAUDE.md and GEMINI.md and "does not define a general precedence order" (https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions). Gemini can load AGENTS.md via `context.fileName` (https://geminicli.com/docs/cli/gemini-md/). Cursor and Codex read AGENTS.md natively.
- Measured: none. I did not verify that Copilot CLI sends duplicated files twice.
- Fit: yes.

### 8. Optional output trimming for noisy commands
- What: an opt-in PreToolUse rewrite for test runners, e.g. append `2>&1 | tail -n 100`, as in Anthropic's own example hook (https://code.claude.com/docs/en/costs, "Offload processing to hooks and skills").
- Support: Claude via `updatedInput`; Gemini has built-in `summarizeToolOutput` per-tool `tokenBudget` and `truncateToolOutputThreshold` (configuration reference). Codex and Cursor: not checked in this track.
- Measured (self-reported): rtk "up to 90% less command output", and its README warns that is not a 90% cost cut (https://github.com/rtk-ai/rtk); context-mode median 99.4% of output bytes kept out of context on 36 rows (https://github.com/mksglu/context-mode). TokenEconomizer reports 18.4 to 30.9% lower mean cost on SWE-bench with its own method (https://tokeneconomizer.github.io/). Anthropic's doc gives no number beyond "tens of thousands of tokens to hundreds" for a grep-ERROR hook.
- Fit: yes, but off by default: rewriting commands hides failures at the top of long output, and no-git-slop's identity is a guard, not a proxy.

### 9. Be cache-friendly as a plugin
- What: keep session-start text small and byte-identical between sessions (no timestamps or git status in it); tell users that enabling or disabling the plugin mid-session costs a cache rebuild; never recommend model or effort switches mid-task.
- Mechanism: caching is an exact prefix match; system prompt and tool definitions come first, then CLAUDE.md and memory, then conversation. Invalidators include switching model or effort, connecting an MCP server, enabling or disabling a plugin, denying a whole tool, compaction. Editing CLAUDE.md mid-session keeps the cache because it is read at start (https://code.claude.com/docs/en/prompt-caching). Cache reads bill at 0.1x base input (0.05x on Opus 5.5 and Sonnet 5.5), 5-minute writes at 1.25x, 1-hour at 2x (https://platform.claude.com/docs/en/build-with-claude/prompt-caching). OpenAI: whole prefix must match, cached input discounted up to 95% (https://platform.openai.com/docs/guides/prompt-caching). Gemini CLI caches automatically on some auth types (https://geminicli.com/docs/cli/token-caching/).
- Not verified: where Claude places SessionStart hook output in the request. If it sits in the conversation layer, its bytes cost once per session and are then cached.
- Measured: none for plugin behavior.
- Fit: yes (PLAN.md workstream 4 test on injected size already covers the size half).

### 10. Point agents at symbols instead of whole files
- What: keep `no-git-slop index` but add a token budget and ranking (aider-style), and mention it in the session-start text only when the repo is large. Recommend LSP code-intelligence plugins for typed languages.
- Support: Claude recommends code intelligence plugins to cut file reads (costs doc; https://code.claude.com/docs/en/plugins/code-intelligence). Aider's repo map defaults to 1k tokens (https://aider.chat/docs/repomap.html). Serena exposes LSP symbol tools to any MCP client.
- Measured: https://arxiv.org/abs/2606.22417 found a structural index gave a localization and resolve gain with lower cost per solved task than agentic grep (Claude Opus 4.7). Self-reported: codegraph 62% fewer tokens and 44% lower cost on 7 repos; jcodemunch 96.3% fewer tokens per lookup; code-review-graph about 63x per question vs whole corpus; claude-context about 40%; repomix compression about 70%. No source isolated aider's repo map in an ablation (https://raw.githubusercontent.com/agentpatterns-ai/website/main/context-engineering/repository-map-pattern.md).
- Fit: the signature list fits stdlib; a graph or embeddings index does not and should stay a pointer to other tools.

### 11. Measure instead of guessing
- What: `no-git-slop doctor` prints always-loaded bytes per agent and the largest tracked files, and points to `/usage`, `/context`, ccusage or OTel for real token numbers.
- Support: `/usage` shows a cache hit line and recommendations such as trimming a CLAUDE.md with its tokens per request (costs doc); OTel exports `cache_read_tokens` (https://code.claude.com/docs/en/monitoring-usage). Tools: https://github.com/ccusage/ccusage, https://github.com/getagentseal/codeburn, https://github.com/gethrbr/context-tax, https://github.com/thomaschill/unclog.
- Fit: yes. This also gives PLAN.md the measurement it says is missing.

### 12. Smaller `git diff` output for lockfiles (optional)
- What: suggest `.gitattributes` lines such as `package-lock.json -diff`.
- Mechanism: an unset `diff` attribute makes git print "Binary files differ" instead of the patch (https://git-scm.com/docs/gitattributes), so an agent running `git diff` or `git show` does not read thousands of lockfile lines.
- Trade-off: humans lose the local textual diff too. `linguist-generated` only hides files in GitHub's web diffs and stats (https://raw.githubusercontent.com/github-linguist/linguist/main/docs/overrides.md); no agent doc I read says agents honor it.
- Measured: none.
- Fit: yes, suggest only.

## Lower priority or skip

- Subagents for verbose work: vendor-recommended for keeping test and log output out of the main context (https://code.claude.com/docs/en/sub-agents, costs doc), but they cost their own tokens: Anthropic reports multi-agent systems at about 15x chat tokens (https://www.anthropic.com/engineering/multi-agent-research-system) and agent teams at about 7x in plan mode (costs doc). The plugin should not spawn agents by default.
- Monorepo vs split: no source I opened measured it. Vendor tools for monorepos: Claude `claudeMdExcludes`, on-demand nested CLAUDE.md, `worktree.sparsePaths` (https://code.claude.com/docs/en/large-codebases); nested AGENTS.md, closest wins (https://agents.md/); Codex nested files share one byte budget. Answer: unmeasured.
- llms.txt: a website convention (https://llmstxt.org/). Claude Code's own docs use it as an index for agents fetching docs. I found no vendor doc saying a coding agent loads `llms.txt` from a repo, and web studies show crawlers rarely fetch it (Ahrefs: 97% of files got zero requests, https://ahrefs.com/blog/llmstxt-study/). Skip for repos.
- Context compression tools (pxpipe images, caveman, LLMLingua, context-mode sandbox, lean-ctx): real projects with large star counts but proxies, models or MCP servers, not a stdlib guard. Point to them, do not build them.
- MCP overhead: Claude defers MCP tool definitions by default and says CLI tools like `gh` stay cheaper than MCP servers (costs doc). Not a repo-layout issue, so out of scope except as a `doctor` hint.

## What this track did not answer

- No source measured tokens wasted by lockfiles, binaries or generated files specifically.
- No source measured monorepo vs split repos for agents.
- Codex and Cursor output-trimming controls were not checked.
- Where Claude places SessionStart hook text relative to the cache prefix was not verified.
- Gemini CLI states no size guidance for GEMINI.md in the pages read; I did not read its full source or every docs page.
- All tool savings above are the tools' own claims; none were reproduced.
