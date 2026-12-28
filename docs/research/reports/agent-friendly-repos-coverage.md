# C1 coverage log: repos, tools, vendor docs

Date checked for every row: 2026-11-27. One row per source opened in this session.

## Counts (computed from the table below)

- Total sources: 224
- By relevance: used 89, related 114, off-topic 21
- By depth: read 38, grep 46, readme 52, fetch 20, metadata 68

Depth key: `read` = page content read; `grep` = page fetched and searched for the relevant parts; `readme` = GitHub README read or skimmed; `fetch` = page fetched but not read in detail (or the fetch failed, see note); `metadata` = GitHub API repo metadata only (stars, description, last push), README not read.

Not counted: search-result snippets never opened (10 web searches, 69 results; the ones opened are rows here), about 100 repos seen only as `gh search` listing lines, and 1 repo lookup that returned 404 (nicobailon/claude-code-tools).
Star counts come from the GitHub API on the date above. Savings figures in notes are the project's own claims unless the note says otherwise.

| # | url | stars | depth | relevance | note |
|---|---|---|---|---|---|
| 1 | https://code.claude.com/docs/en/memory.md |  | read | used | CLAUDE.md: "target under 200 lines per CLAUDE.md file"; imports do not cut context cost; HTML comments stripped; subdir files load on demand; on-demand per-file limit 40,000 chars (200K window); 4 MiB skip |
| 2 | https://code.claude.com/docs/en/costs.md |  | read | used | "Aim to keep CLAUDE.md under 200 lines"; hook trims test output to last 100 lines; prefer CLI over MCP; code intelligence plugins; subagents for verbose output; agent teams about 7x tokens |
| 3 | https://code.claude.com/docs/en/best-practices.md |  | read | used | "Keep CLAUDE.md short"; only what Claude cannot work out from code; rules that must always hold belong in hooks or deny rules |
| 4 | https://code.claude.com/docs/en/permissions.md |  | read | used | .claudeignore "has no effect, so move its entries into Read deny rules"; Read deny covers Grep/Glob best-effort and cat/head/sed in Bash |
| 5 | https://code.claude.com/docs/en/large-codebases.md |  | read | used | Read deny rules for generated/vendored code; claudeMdExcludes; worktree.sparsePaths; content search respects .gitignore |
| 6 | https://code.claude.com/docs/en/prompt-caching.md |  | read | used | prefix cache, exact match; invalidated by model, effort, MCP, plugin toggle, denying a whole tool, compaction; editing CLAUDE.md mid-session keeps cache; subagents own cache |
| 7 | https://code.claude.com/docs/en/tools-reference.md |  | read | used | Glob ignores .gitignore by default, Grep respects it; Read caps 25,000 tokens per call, refuses whole file over 256 KB; Bash inline output about 30,000 chars |
| 8 | https://code.claude.com/docs/en/skills.md |  | read | used | skill description plus when_to_use capped at 1,536 chars; listing budget 1% of context window |
| 9 | https://code.claude.com/docs/en/context-window.md |  | read | used | what loads before first prompt; example token table (illustrative) |
| 10 | https://code.claude.com/docs/en/settings-reference.md |  | grep | used | respectGitignore only affects the @ file picker |
| 11 | https://code.claude.com/docs/en/sub-agents.md |  | grep | used | "Isolate high-volume operations" |
| 12 | https://code.claude.com/docs/en/settings.md |  | grep | related | settings scopes; Read(./.env) deny example |
| 13 | https://code.claude.com/docs/en/mcp.md |  | grep | related | MCP output warning at 10,000 tokens |
| 14 | https://code.claude.com/docs/en/monitoring-usage.md |  | grep | used | OTel token metrics incl cache_read_tokens |
| 15 | https://code.claude.com/docs/en/statusline.md |  | grep | related | context_window.used_percentage field |
| 16 | https://code.claude.com/docs/en/how-claude-code-works.md |  | grep | related | Compact Instructions section in CLAUDE.md |
| 17 | https://code.claude.com/docs/en/hooks-guide.md |  | grep | related | hook JSON output; not read in full |
| 18 | https://code.claude.com/docs/en/plugins/code-intelligence.md |  | grep | used | LSP plugins replace grep plus read for navigation |
| 19 | https://code.claude.com/docs/en/features-overview.md |  | fetch | related | context cost by feature; only heading read |
| 20 | https://code.claude.com/docs/en/output-styles.md |  | fetch | off-topic | fetched, not used |
| 21 | https://code.claude.com/docs/en/model-config.md |  | fetch | related | effort and model; not read in detail |
| 22 | https://code.claude.com/docs/en/common-workflows.md |  | fetch | off-topic | fetched, not used |
| 23 | https://code.claude.com/docs/llms.txt |  | read | used | vendor uses llms.txt as a docs index for agents |
| 24 | https://code.claude.com/docs/en/context-editing.md |  | fetch | off-topic | returned Page Not Found |
| 25 | https://platform.claude.com/docs/en/build-with-claude/prompt-caching.md |  | read | used | cache write 1.25x (5 min) and 2x (1 h), read 0.1x base input (0.05x on Opus 5.5 and Sonnet 5.5) |
| 26 | https://platform.claude.com/docs/en/build-with-claude/context-editing |  | grep | related | API clearing of stale tool results |
| 27 | https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool |  | grep | related | deferred tool definitions |
| 28 | https://platform.claude.com/docs/en/build-with-claude/token-counting |  | fetch | related | nav-heavy fetch, not read |
| 29 | https://www.anthropic.com/engineering/claude-code-best-practices |  | fetch | related | serves the Claude Code best-practices doc already read |
| 30 | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents |  | grep | used | "smallest possible set of high-signal tokens" |
| 31 | https://www.anthropic.com/engineering/writing-tools-for-agents |  | fetch | related | tool design; not read in detail |
| 32 | https://www.anthropic.com/engineering/code-execution-with-mcp |  | grep | used | vendor example: 150,000 to 2,000 tokens (98.7%) |
| 33 | https://www.anthropic.com/engineering/advanced-tool-use |  | grep | used | tool search: "85% reduction in token usage" (vendor-reported) |
| 34 | https://www.anthropic.com/engineering/multi-agent-research-system |  | grep | used | agents about 4x chat tokens, multi-agent about 15x (vendor data) |
| 35 | https://www.anthropic.com/news/context-management |  | grep | used | context editing cut token consumption 84% in vendor eval |
| 36 | https://learn.chatgpt.com/docs/agent-configuration/agents-md |  | read | used | Codex: one file per dir, root to cwd, project_doc_max_bytes 32 KiB combined, stops adding files past the cap |
| 37 | https://developers.openai.com/codex/guides/agents-md |  | read | used | same page as the learn.chatgpt.com AGENTS.md doc |
| 38 | https://developers.openai.com/codex/learn/best-practices |  | read | used | "A short, accurate AGENTS.md is more useful than a long file full of vague rules" |
| 39 | https://developers.openai.com/codex/permissions |  | read | used | beta permission profiles: filesystem glob "**/*.env" = "deny" |
| 40 | https://developers.openai.com/codex/config-reference |  | fetch | related | 238 KB page; only grepped for deny |
| 41 | https://github.com/openai/codex/issues/36371 |  | read | used | code: project_doc_max_bytes is cumulative across the chain; docs inconsistent |
| 42 | https://github.com/openai/codex/issues/6530 |  | read | used | .codexignore reported not respected; closed as duplicate |
| 43 | https://github.com/openai/codex/issues/205 |  | read | used | .codexignore feature request, closed |
| 44 | https://github.com/openai/codex/issues/2847 |  | read | used | exclude sensitive files; closed 2026-06-29 pointing to beta permission profiles |
| 45 | https://platform.openai.com/docs/guides/prompt-caching |  | read | used | OpenAI: whole prefix must match; cached input discounted up to 95% |
| 46 | https://developers.openai.com/api/docs/guides/prompt-caching |  | fetch | related | same content as platform.openai.com page |
| 47 | https://geminicli.com/docs/cli/gemini-md/ |  | read | used | GEMINI.md hierarchy, JIT loading, @imports, context.fileName can list AGENTS.md |
| 48 | https://geminicli.com/docs/cli/gemini-ignore/ |  | read | used | .geminiignore uses gitignore syntax; restart required |
| 49 | https://geminicli.com/docs/reference/configuration/ |  | grep | used | fileFiltering.respectGitIgnore and respectGeminiIgnore; summarizeToolOutput tokenBudget; truncateToolOutputThreshold |
| 50 | https://geminicli.com/docs/cli/token-caching/ |  | read | used | automatic token caching, not for every auth type |
| 51 | https://geminicli.com/docs/reference/memport/ |  | fetch | related | import processor; not read |
| 52 | https://ai.google.dev/gemini-api/docs/caching |  | fetch | off-topic | fetch returned 48 bytes (JS page) |
| 53 | https://cursor.com/docs/context/ignore-files |  | read | used | .cursorignore; default ignore list covers lockfiles, binaries, media, node_modules; terminal and MCP not blocked |
| 54 | https://cursor.com/docs/context/rules |  | read | used | "Keep rules under 500 lines"; AGENTS.md incl nested supported |
| 55 | https://cursor.com/docs/context/semantic-search |  | grep | related | Instant Grep local index |
| 56 | https://docs.github.com/en/copilot/customizing-copilot/adding-repository-custom-instructions-for-github-copilot |  | read | used | vendor onboarding prompt: "Instructions must be no longer than 2 pages"; nearest AGENTS.md wins; root CLAUDE.md and GEMINI.md read |
| 57 | https://docs.github.com/en/copilot/how-tos/configure-content-exclusion/exclude-content-from-copilot |  | grep | used | content exclusion lives in repo or org settings, not a file |
| 58 | https://docs.github.com/en/copilot/concepts/context/content-exclusion |  | read | used | agents in IDE, CLI and app honor exclusion through Copilot tools; not a security boundary |
| 59 | https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions |  | grep | used | Copilot CLI reads copilot-instructions.md, AGENTS.md, CLAUDE.md, GEMINI.md; no general precedence order |
| 60 | https://github.com/github/docs/issues/42617 |  | grep | related | older text: exclusion unsupported in Edit/Agent modes (conflicts with current doc) |
| 61 | https://blog.cloud-eng.nl/2026/03/13/copilot-content-exclusions-four-layers/ |  | grep | related | 2026-03 blog with the older limitation |
| 62 | https://aider.chat/docs/repomap.html |  | read | used | repo map, --map-tokens default 1k |
| 63 | https://aider.chat/2023/10/22/repomap.html |  | grep | used | tree-sitter plus graph ranking design |
| 64 | https://aider.chat/docs/config/options.html |  | grep | used | --aiderignore (default .aiderignore), --subtree-only, --cache-prompts |
| 65 | https://aider.chat/docs/usage/caching.html |  | grep | related | prompt caching and keepalive pings |
| 66 | https://aider.chat/2024/06/02/main-swe-bench.html |  | grep | related | SWE-bench result; no repo map ablation |
| 67 | https://aider.chat/docs/config/aiderignore.html |  | fetch | off-topic | 404 |
| 68 | https://agents.md/ |  | read | used | nested AGENTS.md, closest wins; OpenAI repo had 88 AGENTS.md files at time of writing |
| 69 | https://llmstxt.org/ |  | read | used | llms.txt is a website convention |
| 70 | https://ahrefs.com/blog/llmstxt-study/ |  | grep | used | "97% of llms.txt files receive zero requests" (web bots, not coding agents) |
| 71 | https://www.optimizely.com/field-notes/articles/does-llms-txt-work |  | grep | related | 84 requests in 62,100+ AI bot visits (web) |
| 72 | https://raw.githubusercontent.com/github-linguist/linguist/main/docs/overrides.md |  | read | used | linguist-generated: excluded from stats, hidden in GitHub diffs |
| 73 | https://docs.github.com/en/repositories/working-with-files/managing-files/customizing-how-changed-files-appear-on-github |  | read | used | linguist-generated hides files in GitHub diffs |
| 74 | https://git-scm.com/docs/gitattributes |  | grep | used | unset diff attribute prints "Binary files differ" |
| 75 | https://git-scm.com/docs/git-sparse-checkout |  | fetch | related | sparse checkout (Claude worktree.sparsePaths uses it) |
| 76 | https://github.com/anthropics/claude-code/issues/16704 |  | grep | used | .claudeignore not a feature (closed) |
| 77 | https://github.com/anthropics/claude-code/issues/63967 |  | grep | related | claudeignore pattern request, closed duplicate |
| 78 | https://dev.to/rulestack/claude-code-read-a-file-listed-in-claudeignore-12-of-12-times-a-read-deny-rule-blocked-every-read-ijf |  | read | used | 40 runs: .claudeignore leaked 12 of 12; Read deny blocked all routes but grep -r |
| 79 | https://jazz.security/dlp-explained/dlp-basics/do-claudeignore-and-cursorignore-keep-secrets-from-ai-coding-agents/ |  | grep | related | ignore files are not security boundaries |
| 80 | https://radar.offsend.io/ignore-files/ |  | read | related | lists .claudeignore as real: conflicts with Anthropic docs |
| 81 | https://docs.cline.bot/customization/clineignore |  | grep | used | .clineignore "deprecate soon" |
| 82 | https://www.jetbrains.com/help/ai-assistant/disable-ai-assistant.html |  | grep | used | .aiignore; ignored files may still be processed |
| 83 | https://arxiv.org/abs/2601.20404 |  | read | used | AGENTS.md: median runtime -28.64%, output tokens -16.58% (10 repos, 124 PRs) |
| 84 | https://arxiv.org/abs/2602.11988 |  | read | used | context files: no general success gain, inference cost +20% on average; overviews not helpful |
| 85 | https://arxiv.org/abs/2606.22417 |  | read | used | structural index: lower cost per solved task than agentic grep |
| 86 | https://tokeneconomizer.github.io/ |  | grep | related | 18.4-30.9% lower mean cost on SWE-bench; 30% of tool calls repeat earlier tasks |
| 87 | https://raw.githubusercontent.com/agentpatterns-ai/website/main/context-engineering/repository-map-pattern.md |  | grep | related | repo map pattern; notes no ablation isolates the repo map |
| 88 | https://www.contextstudios.ai/blog/agentsmd-the-research-backed-guide-to-making-ai-agents-29-faster |  | fetch | related | secondary summary of 2601.20404 |
| 89 | https://news.ycombinator.com/item?id=47034087 |  | grep | related | discussion of 2602.11988 |
| 90 | https://hackernoon.com/why-coding-agents-need-better-context-not-bigger-prompts |  | grep | related | promo for a hook-based context selector |
| 91 | https://deska.dev/blog/aider-repo-map-explained |  | grep | related | secondary explainer of aider repo map |
| 92 | https://www.humanlayer.dev/blog/writing-a-good-claude-md |  | grep | related | "< 300 lines is best" (stated as consensus, not vendor) |
| 93 | https://martinfowler.com/articles/exploring-gen-ai/context-engineering-coding-agents.html |  | grep | related | context engineering overview |
| 94 | https://research.trychroma.com/context-rot |  | grep | related | performance degrades with input length (papers are the sibling's track) |
| 95 | https://cognition.ai/blog/dont-build-multi-agents |  | grep | related | context-sharing cost of multi-agent |
| 96 | https://simonwillison.net/2025/Jun/27/context-engineering/ |  | fetch | related | short post defining the term |
| 97 | https://www.philschmid.de/context-engineering |  | grep | related | definition post |
| 98 | https://blog.sshh.io/p/how-i-use-every-claude-code-feature |  | grep | related | practitioner CLAUDE.md usage |
| 99 | https://nx.dev/blog/nx-and-ai-why-they-work-together |  | fetch | off-topic | fetch got marketing nav only; no monorepo token data |
| 100 | https://docs.windsurf.com/windsurf/cascade/memories |  | fetch | off-topic | 360 KB nav dump, not read |
| 101 | https://docs.continue.dev/customize/deep-dives/custom-providers |  | fetch | off-topic | context providers, not ignore or size |
| 102 | https://repomix.com/guide/code-compress |  | read | used | tree-sitter compression keeps signatures |
| 103 | https://raw.githubusercontent.com/oraios/serena/main/README.md |  | grep | used | symbol-level LSP tools |
| 104 | https://www.reddit.com/r/codex/comments/1xxx2lx/codex_silently_stops_loading_agentsmd_at_32_kib_i/ |  | fetch | off-topic | fetch returned 18 bytes |
| 105 | https://github.com/Aider-AI/aider | 50287 | metadata | used | origin of the repo map (tree-sitter, PageRank-style ranking, 1k token default) (last push 2026-05-22) |
| 106 | https://github.com/yamadashy/repomix | 29476 | readme | used | self-reported ~70% token reduction with tree-sitter compression (last push 2026-11-26) |
| 107 | https://github.com/coderamp-labs/gitingest | 16188 | readme | related | Replace 'hub' with 'ingest' in any GitHub URL to get a prompt-friendly extract of a codebase (last push 2026-11-25) |
| 108 | https://github.com/oraios/serena | 31751 | readme | used | LSP symbol tools over MCP (last push 2026-11-27) |
| 109 | https://github.com/universal-ctags/ctags | 7326 | metadata | used | classic symbol index (last push 2026-11-27) |
| 110 | https://github.com/mufeedvh/code2prompt | 7771 | readme | related | A CLI tool to convert your codebase into a single LLM prompt with source tree, prompt templating, an (last push 2026-11-06) |
| 111 | https://github.com/simonw/files-to-prompt | 2809 | metadata | related | Concatenate a directory full of files into a single prompt for use with LLMs (last push 2025-02-19) |
| 112 | https://github.com/ccusage/ccusage | 19624 | readme | used | reads local Claude Code JSONL logs for token and cost reports (last push 2026-11-27) |
| 113 | https://github.com/Maciek-roboblog/Claude-Code-Usage-Monitor | 8819 | readme | used | live usage monitor (last push 2026-07-05) |
| 114 | https://github.com/rtk-ai/rtk | 88036 | readme | used | self-reported up to 90% less command output; README itself warns a 90% output cut is not a 90% cost cut (last push 2026-11-27) |
| 115 | https://github.com/upstash/context7 | 65549 | readme | related | Context7 Platform -- Up-to-date docs for AI agents (last push 2026-11-27) |
| 116 | https://github.com/zilliztech/claude-context | 12736 | readme | used | self-reported ~40% token reduction at equal retrieval quality (last push 2026-11-24) |
| 117 | https://github.com/pdavis68/RepoMapper | 222 | readme | related | A tool to produce a map of a codebase within a git repository. Based entirely on the "Repo Map" func (last push 2025-12-08) |
| 118 | https://github.com/cased/kit | 1310 | readme | related | The toolkit for AI devtools context engineering. Build with codebase mapping, symbol extraction, and (last push 2026-03-03) |
| 119 | https://github.com/bartolli/codanna | 762 | readme | related | Local code intelligence MCP server and CLI for AI coding agents (last push 2026-11-22) |
| 120 | https://github.com/probelabs/probe | 743 | readme | related | AI-friendly semantic code search engine for large codebases. Combines ripgrep speed with tree-sitter (last push 2026-11-11) |
| 121 | https://github.com/BeaconBay/ck | 1771 | readme | related | Local first semantic and hybrid BM25 grep / search tool for use by AI and humans! (last push 2026-11-05) |
| 122 | https://github.com/ast-grep/ast-grep | 16744 | metadata | related | ⚡A CLI tool for code structural search, lint and rewriting. Written in Rust (last push 2026-11-26) |
| 123 | https://github.com/tree-sitter/tree-sitter | 27606 | metadata | used | parser used by repo maps (last push 2026-11-27) |
| 124 | https://github.com/isaacphi/mcp-language-server | 1625 | readme | used | LSP over MCP (last push 2026-03-01) |
| 125 | https://github.com/github-linguist/linguist | 13808 | metadata | used | linguist-generated / linguist-vendored attributes (last push 2026-11-26) |
| 126 | https://github.com/git-lfs/git-lfs | 14627 | metadata | used | keeps large binaries out of git objects (last push 2026-11-27) |
| 127 | https://github.com/AnswerDotAI/llms-txt | 2703 | metadata | used | llms.txt spec repo (last push 2026-09-24) |
| 128 | https://github.com/hesreallyhim/awesome-claude-code | 58925 | readme | related | A hand-picked collection of the finest of resources for the most awesome of agents, Claude Code, the (last push 2026-11-27) |
| 129 | https://github.com/punkpeye/awesome-mcp-servers | 98574 | metadata | related | A collection of MCP servers. (last push 2026-11-26) |
| 130 | https://github.com/PatrickJS/awesome-cursorrules | 41201 | metadata | related | 📄  Configuration files that enhance Cursor AI editor experience with custom rules and behaviors (last push 2026-05-30) |
| 131 | https://github.com/agentsmd/agents.md | 25735 | metadata | used | AGENTS.md format repo (last push 2026-09-10) |
| 132 | https://github.com/openai/codex | 136673 | metadata | used | vendor repo; issue tracker used (last push 2026-11-27) |
| 133 | https://github.com/google-gemini/gemini-cli | 109244 | metadata | used | vendor repo (last push 2026-11-27) |
| 134 | https://github.com/anthropics/claude-code | 157305 | metadata | used | vendor repo; issue tracker used (last push 2026-11-27) |
| 135 | https://github.com/JuliusBrussee/caveman | 123273 | metadata | related | why use many token when few token do trick. Skill + local proxy for coding agents: shorter answers, (last push 2026-11-27) |
| 136 | https://github.com/microsoft/LLMLingua | 6871 | readme | related | [EMNLP'23, ACL'24] To speed up LLMs' inference and enhance LLM's perceive of key information, compre (last push 2026-11-24) |
| 137 | https://github.com/sirmalloc/ccstatusline | 13704 | metadata | related | 🚀 Beautiful highly customizable statusline for Claude Code CLI with powerline support, themes, and m (last push 2026-11-23) |
| 138 | https://github.com/vitali87/code-graph-rag | 5451 | readme | related | The ultimate RAG for your monorepo. Query, understand, and edit multi-language codebases with the po (last push 2026-11-27) |
| 139 | https://github.com/DeusData/codebase-memory-mcp | 49254 | readme | used | self-reported 10x lower token use, 2.1x fewer tool calls (last push 2026-11-27) |
| 140 | https://github.com/johnhuang316/code-index-mcp | 1004 | readme | related | A Model Context Protocol (MCP) server that helps large language models index, search, and analyze co (last push 2026-07-27) |
| 141 | https://github.com/eas4ai/code-graph-mcp | 88 | metadata | related | MCP Server for code intelligence (last push 2025-07-26) |
| 142 | https://github.com/prooflinedev/yek | 2479 | readme | related | A fast Rust based tool to serialize text-based files in a repository or directory for LLM consumptio (last push 2026-11-24) |
| 143 | https://github.com/jimmc414/onefilellm | 2032 | metadata | related | Specify a github or local repo, github pull request,  arXiv or Sci-Hub paper, Youtube transcript or (last push 2026-06-12) |
| 144 | https://github.com/mpoon/gpt-repository-loader | 2971 | metadata | related | Convert code repos into an LLM prompt-friendly format. Mostly built by GPT-4. (last push 2024-06-25) |
| 145 | https://github.com/XAMPPRocky/tokei | 15145 | metadata | related | Count your code, quickly. (last push 2026-09-06) |
| 146 | https://github.com/boyter/scc | 8903 | metadata | related | Sloc, Cloc and Code: scc is a very fast accurate code counter with complexity calculations and COCOM (last push 2026-11-26) |
| 147 | https://github.com/abhigyanpatwari/GitNexus | 48935 | readme | related | GitNexus: The Zero-Server Code Intelligence Engine (last push 2026-11-27) |
| 148 | https://github.com/scip-code/scip | 907 | metadata | related | SCIP Code Intelligence Protocol (last push 2026-11-21) |
| 149 | https://github.com/Pimzino/claude-code-spec-workflow | 3851 | metadata | off-topic | Automated workflows for Claude Code. Features spec-driven development for new features (Requirements (last push 2025-09-07) |
| 150 | https://github.com/wshobson/agents | 42984 | metadata | off-topic | Plugins, agents, skills, and commands for Claude Code, Codex CLI, Cursor, OpenCode, Antigravity CLI, (last push 2026-11-24) |
| 151 | https://github.com/davila7/claude-code-templates | 34243 | metadata | off-topic | Open-source registry and CLI for Claude Code components: agents, commands, skills, hooks, MCPs, sett (last push 2026-11-27) |
| 152 | https://github.com/ruvnet/ruflo | 82547 | metadata | off-topic | 🌊 The original agent harness. Deploy intelligent multi-player swarms, coordinate autonomous workflow (last push 2026-11-27) |
| 153 | https://github.com/eyaltoledano/claude-task-master | 28563 | metadata | off-topic | An AI-powered task-management system you can drop into Cursor, Lovable, Windsurf, Roo, and others. (last push 2026-04-28) |
| 154 | https://github.com/github/spec-kit | 152150 | metadata | off-topic | 💫 Toolkit to help you get started with SDD or any other process! (last push 2026-11-26) |
| 155 | https://github.com/continuedev/continue | 36583 | metadata | related | open-source coding agent (last push 2026-11-27) |
| 156 | https://github.com/cline/cline | 71952 | metadata | related | Autonomous coding agent as an SDK, IDE extension, or CLI assistant. (last push 2026-11-26) |
| 157 | https://github.com/anomalyco/opencode | 229608 | metadata | related | The open source coding agent. (last push 2026-11-27) |
| 158 | https://github.com/aaif-goose/goose | 57071 | metadata | related | an open source, extensible AI agent that goes beyond code suggestions - install, execute, edit, and (last push 2026-11-27) |
| 159 | https://github.com/OpenHands/OpenHands | 94458 | metadata | related | 🙌 OpenHands: AI-Driven Development (last push 2026-11-27) |
| 160 | https://github.com/SWE-agent/SWE-agent | 20883 | metadata | related | SWE-agent takes a GitHub issue and tries to automatically fix it, using your LM of choice. It can al (last push 2026-11-23) |
| 161 | https://github.com/pchalasani/claude-code-tools | 2041 | readme | related | Practical productivity tools for Claude Code, Codex-CLI, and similar CLI coding agents. (last push 2026-11-27) |
| 162 | https://github.com/steipete/agent-rules | 5661 | metadata | related | Rules and Knowledge to work better with agents such as Claude Code or Cursor (last push 2026-05-03, archived) |
| 163 | https://github.com/ComposioHQ/awesome-claude-skills | 80453 | metadata | off-topic | A curated list of awesome Claude Skills, resources, and tools for customizing Claude AI workflows (last push 2026-09-18) |
| 164 | https://github.com/anthropics/skills | 201380 | metadata | off-topic | Public repository for Agent Skills (last push 2026-11-16) |
| 165 | https://github.com/microsoft/multilspy | 615 | metadata | related | multilspy is a lsp client library in Python intended to be used to build applications around languag (last push 2026-10-29) |
| 166 | https://github.com/oraios/multilspy | 2 | metadata | off-topic | multilspy is a lsp client library in Python intended to be used to build applications around languag (last push 2025-06-03) |
| 167 | https://github.com/jgravelle/jcodemunch-mcp | 2874 | readme | used | self-reported 96.3% fewer tokens per lookup vs grep-and-read (15 lookups) (last push 2026-11-27) |
| 168 | https://github.com/colbymchenry/codegraph | 78891 | readme | used | self-reported 62% fewer tokens, 44% lower cost across 7 repos (last push 2026-11-27) |
| 169 | https://github.com/Graphify-Labs/graphify | 154176 | readme | related | Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into a queryable knowledge graph. (last push 2026-11-27) |
| 170 | https://github.com/tirth8205/code-review-graph | 32961 | readme | used | self-reported ~63x median per-question token reduction vs whole corpus (last push 2026-11-16) |
| 171 | https://github.com/mksglu/context-mode | 34547 | readme | used | self-reported median 99.4% of output bytes kept out of context on 36 bench rows (last push 2026-11-27) |
| 172 | https://github.com/yvgude/lean-ctx | 3964 | readme | related | LeanCTX is the Context Gateway for AI Systems. Select task-relevant context, apply supported control (last push 2026-11-27) |
| 173 | https://github.com/thedotmack/claude-mem | 120163 | readme | related | Persistent Context Across Sessions for Every Agent -  Captures everything your agent does during ses (last push 2026-11-26) |
| 174 | https://github.com/gitleaks/gitleaks | 31390 | metadata | off-topic | Find secrets with Gitleaks 🔑 (last push 2026-11-25) |
| 175 | https://github.com/Barnett-Studios/cxpak | 34 | metadata | related | Spends CPU cycles so you don't spend tokens. The LLM gets a briefing packet instead of a flashlight (last push 2026-11-22) |
| 176 | https://github.com/ColeMurray/claude-code-otel | 526 | metadata | related | A comprehensive observability solution for monitoring Claude Code usage, performance, and costs. (last push 2025-06-17) |
| 177 | https://github.com/Haleclipse/CCometixLine | 3576 | metadata | related | Claude Code statusline tool written in Rust (last push 2026-11-01) |
| 178 | https://github.com/NeoLabHQ/context-engineering-kit | 1860 | metadata | related | Hand-crafted Claude Code Skills focused on improving agent results quality. Compatible with OpenCode (last push 2026-08-26) |
| 179 | https://github.com/Owloops/claude-powerline | 1183 | metadata | related | Beautiful vim-style powerline for Claude Code (last push 2026-11-22) |
| 180 | https://github.com/Ventuss-OvO/cc-costline | 28 | metadata | related | Enhanced statusline for Claude Code ; see your 7d/30d spend at a glance (last push 2026-07-24) |
| 181 | https://github.com/backstabslash/goccc | 35 | metadata | related | Fast, zero-dependency cost calculator and customizable statusline for Claude Code. Single binary, no (last push 2026-11-09) |
| 182 | https://github.com/educlopez/ccvitals | 9 | metadata | related | The prettiest statusline for Claude Code ; pure bash, never blocks your prompt. Usage quota, context (last push 2026-06-10) |
| 183 | https://github.com/egorfedorov/claude-context-optimizer | 135 | readme | related | Claude Code plugin that tracks token usage, identifies wasted context, and saves 30-50% on API costs (last push 2026-11-24) |
| 184 | https://github.com/getagentseal/codeburn | 11933 | readme | used | token and cost tracking across many agents from local session files (last push 2026-11-27) |
| 185 | https://github.com/gethrbr/context-tax | 7 | readme | used | per-turn fixed context cost from session transcripts (last push 2026-11-10) |
| 186 | https://github.com/jarrodwatts/claude-hud | 29318 | metadata | related | A Claude Code plugin that shows what's happening - context usage, active tools, running agents, and (last push 2026-11-23) |
| 187 | https://github.com/mag123c/toktrack | 196 | metadata | related | Ultra-fast token & cost tracker for LLM Token Usage (e.g. Claude Code) (last push 2026-11-26) |
| 188 | https://github.com/lis186/ccxray | 295 | readme | related | X-ray vision for AI agent sessions ; a transparent HTTP proxy and dashboard for Claude Code (last push 2026-11-26) |
| 189 | https://github.com/ctxlint/Ctxlint | 13 | readme | used | lints AGENTS.md/CLAUDE.md/GEMINI.md etc for stale refs and token waste (last push 2026-04-13) |
| 190 | https://github.com/Piebald-AI/claude-code-system-prompts | 13239 | metadata | related | All parts of Claude Code's system prompt, builtin tool descriptions, subagent prompts (Plan/Explore/ (last push 2026-11-24) |
| 191 | https://github.com/costiash/claude-code-docs | 58 | metadata | related | Always-current official Claude docs inside Claude Code. A 3 MB metadata plugin: live on-demand fetch (last push 2026-11-26) |
| 192 | https://github.com/phuryn/claude-usage | 2331 | readme | related | A local dashboard for tracking your Claude Code token usage, costs, and session history. Pro and Max (last push 2026-07-10) |
| 193 | https://github.com/Abinesh-L/claude-crusts | 82 | readme | used | context window breakdown and trims; example shows tools at 60% of context (last push 2026-11-20) |
| 194 | https://github.com/thomaschill/unclog | 39 | readme | used | token cost of installed agents, skills, commands, MCP servers (last push 2026-04-25) |
| 195 | https://github.com/Anuj7411/sipcode | 46 | readme | related | Keep Claude Code context clean. Open-source toolkit: drift detection, re-read dedup, integrity scori (last push 2026-10-16) |
| 196 | https://github.com/jee599/contextzip | 26 | readme | related | ⚡ Cut Claude Code context 60-90%. Live stdout today, session-history compression coming v0.2. (last push 2026-06-03) |
| 197 | https://github.com/Orusaki-tech/contexttrim | 0 | readme | used | deterministic scan that writes .cursorignore (last push 2026-11-21) |
| 198 | https://github.com/yjcho9317/aiignore-cli | 13 | readme | used | writes ignore files for many tools at once (last push 2026-08-23) |
| 199 | https://github.com/damian-buho/ignorelint | 2 | readme | related | Linter, validator and auto-fixer for every ignore file: .gitignore, .dockerignore, .npmignore, .pret (last push 2026-11-19) |
| 200 | https://github.com/arniesaha/ctx-ignore | 0 | readme | related | [Deprecated: now an Agent Skill in arniesaha/ctxops] Scan your repo and generate .claudeignore, .cur (last push 2026-07-05, archived) |
| 201 | https://github.com/Tlkh201313/build-cursorignore-skill | 3 | metadata | related | build .cursorignore file to reduce massive token usage on junk files/cache (last push 2026-05-29) |
| 202 | https://github.com/Penloom-Studio/claude-md-lint | 0 | readme | used | instruction-count budget 150 soft/200 hard (its own heuristic) (last push 2026-07-02) |
| 203 | https://github.com/openintelligence-labs/agents-md-lint | 0 | readme | used | finds paths and commands in context files that no longer exist (last push 2026-08-07) |
| 204 | https://github.com/rk-chavali/agents-md-lint | 0 | readme | related | Linter for AGENTS.md and CLAUDE.md files (last push 2026-09-23) |
| 205 | https://github.com/yuziri-open/claude-md-lint | 0 | readme | related | Linter & validator for CLAUDE.md, AGENTS.md, and SKILL.md files (last push 2026-04-19) |
| 206 | https://github.com/daichunghy/agentsmd | 1 | readme | related | One source of truth for AI agent instructions ; linted, wired, scored. (last push 2026-11-21) |
| 207 | https://github.com/sdsrss/code-graph-mcp | 101 | readme | related | AST knowledge graph MCP server for Claude Code ; semantic search, call graph traversal, HTTP route t (last push 2026-11-25) |
| 208 | https://github.com/flupkede/codesearch | 107 | metadata | related | Multi-repo semantic code search MCP server in Rust ; hybrid vector + BM25 retrieval, tree-sitter AST (last push 2026-11-27) |
| 209 | https://github.com/IBazylchuk/paparats-mcp | 36 | metadata | related | Self-hosted semantic code search MCP server for Claude Code, Cursor, Codex and Copilot. Indexes many (last push 2026-11-24) |
| 210 | https://github.com/elastic/semantic-code-search-mcp-server | 13 | metadata | related | null (last push 2026-11-27) |
| 211 | https://github.com/ProfessioneIT/lsp-mcp-server | 23 | metadata | related | An MCP (Model Context Protocol) server that bridges Claude Code to Language Server Protocol (LSP) se (last push 2026-11-24) |
| 212 | https://github.com/jserv/cjk-token-reducer | 59 | metadata | related | Reduce Claude Code token usage by 35-50% when using CJK (Chinese, Japanese, and Korean) (last push 2026-11-02) |
| 213 | https://github.com/erayerturk/surgical-context-mcp | 4 | metadata | related | 🧠 Save 70-95% tokens in Claude Code, Cursor, Windsurf & Cline. Local Tree-sitter code graph MCP serv (last push 2026-11-01) |
| 214 | https://github.com/alloevil/agents-with-receipts | 1 | metadata | related | 有据可查的 agentic coding 实践手册：逐格核实的跨工具对照表、有出处的实践地图、AGENTS.md 质量检查器。Evidence-first agentic coding: a cell (last push 2026-09-16) |
| 215 | https://github.com/teamchong/pxpipe | 8033 | readme | used | renders text context as images; self-reported 59-70% lower bill; out of scope for stdlib (last push 2026-11-25) |
| 216 | https://github.com/soulduse/ai-token-monitor | 367 | metadata | related | macOS menu bar app for tracking Claude Code token usage and costs (last push 2026-11-22) |
| 217 | https://github.com/AzozzALFiras/claude-context-optimizer | 46 | readme | related | MCP server that cuts Claude Code token usage by up to 98% ; smart file caching, semantic read, log c (last push 2026-05-01) |
| 218 | https://github.com/FlineDev/ContextKit | 166 | metadata | related | Claude Code context engineering & planning system for individual AI development workflows (last push 2026-03-10) |
| 219 | https://github.com/anothervibecoder-s/claudecode-harness | 226 | metadata | related | Production-grade orchestration harness for Claude Code ; Context discipline, subagents, and multi-mo (last push 2026-04-19) |
| 220 | https://github.com/ontograph/ontoindex | 48 | metadata | related | Code Graph mcp solutions for AI agents with ontology and sentence. Supports extra large  codebases (last push 2026-11-24) |
| 221 | https://github.com/SourceAstra/astra-code-map | 4 | metadata | related | Semantic code map and code graph MCP server for AI coding agents, powered by SCIP and Tree-sitter. (last push 2026-10-19) |
| 222 | https://github.com/jdillard/sphinx-llms-txt | 34 | metadata | off-topic | llms.txt generator for Sphinx (last push 2026-10-24) |
| 223 | https://github.com/microsoft/vscode | 195796 | metadata | off-topic | Visual Studio Code (last push 2026-11-27) |
| 224 | https://github.com/github/gitignore | 176473 | metadata | related | A collection of useful .gitignore templates (last push 2026-11-24) |
