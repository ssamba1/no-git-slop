# A1 report: AI-styled writing patterns for commits, PR bodies, docs and comments

Scope: repos, tools, rule files and guides (papers are covered by a sibling agent). Checked 2026-11-27. Coverage and counts are in `ai-writing-tools-coverage.md` (1492 sources looked at: 1222 READMEs, 258 rule files, 12 other). Only 32 of those were read by hand; the rest were fetched and keyword-scanned. Every number below is either measured in this run or quoted from a named source, and says which.

## 0. What changes the picture (read first)

1. **The user's own repo already measured most of this, and the headline tells are weak.** `untell/scripts/tells.py` reports per-category precision P(AI | category fires) on paired human/AI corpora (HC3 2022 forum answers, RAID multi-domain, 200 pairs each). The "delve/tapestry" vocabulary cluster is a coin flip (0.615 HC3, 0.585 RAID); `em_dash` fired 7 times, all on human text (0 AI firings in 400 AI documents); rule of three, inflated copula and semicolon fired too rarely to say anything. Strongest were participial trailers (0.971 RAID), cliche phrases (0.902 / 0.941) and repeated phrasing (0.925 / 0.942). Source: [tells.py, the precision tables in the module header and `_EVIDENCE`](https://github.com/ssamba1/untell/blob/main/untell/scripts/tells.py). Caveat stated there too: those corpora contain no chat-interface output, so nine categories (sycophancy, chatbot artifacts, markdown artifacts, cutoff disclaimers, etc.) were never tested on real text.
2. **Wikipedia now files em dashes under "Historical indicators (2022 to September 2026)"** and says the newest models are often hard-coded not to use them; it lists transition words in isolation as an "Ineffective indicator". [Signs of AI writing, Historical indicators and Ineffective indicators](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). The same page says a July 2026 study found only Claude used em dashes more than professional writers (Wikipedia's claim, not checked by me).
3. **In commit messages, the style tells almost never fire on either side; the machine markers do.** My own measurement (section 3): across 74,266 human commit messages written before ChatGPT's launch, an em dash appears in 16 (0.022%). In 200 commits carrying an Anthropic noreply trailer, prose tells such as negated contrast, filler signposting and participial trailers fired 0 times. The high-precision signals for commits are attribution trailers, robot emoji, and (repo-dependent) em dashes.
4. **The best existing tool for our exact job is `tbhb/vale-ai-tells`**, which ships a separate 15-rule `ai-tells-commits` style for commit messages (MIT). It needs the Vale binary, so for a stdlib-only plugin we would port rules, not depend on it. [README, "Linting commit messages"](https://github.com/tbhb/vale-ai-tells).

## 1. Ranked pattern catalog

Ranking: by how well a deterministic check can catch the pattern in commit messages, PR bodies and docs without flagging humans, weighted by how many independent sources name it. "Regex?" means: **yes** (low false positives measured or the string is unambiguous), **risky** (works only with thresholds, allowlists, or per-repo config), **no** (needs parsing, statistics or judgment).

Mention counts "N READMEs" are from the keyword scan over the 253 READMEs classified used or related (see coverage file). They measure how often catalogs name a pattern, not whether it is a good tell.

Measured false-positive rates "human x%" come from section 3 (django, curl, cargo commit messages before 2022-11-30, n = 74,266).

| # | Pattern | Example | Named by (sources) | Evidence strength | Regex? |
|---|---|---|---|---|---|
| 1 | AI attribution trailer | `Co-Authored-By: Claude Opus <noreply@anthropic.com>`, `Generated with [Claude Code]`, robot emoji line | QEMU checkpatch.pl L1880-1890; vale-ai-tells `CommitAttribution`; 94 rule files ban it; 8 READMEs | Strong. Unambiguous when the email or model name is required. Measured: a naive `Co-authored-by:.*claude` matched 3 human django commits, all crediting a real contributor named Claude Paroz | **yes** |
| 2 | Chatbot artifacts and citation leaks | `citeturn0search0`, `oai_citation`, `contentReference[oaicite:1]`, `utm_source=chatgpt.com`, `As an AI language model` | Wikipedia (Markup irregularities: "unambiguous indicator"); untell `chatbot_artifact`; avoid-ai-writing #44, #45 | Strong by construction; untell notes it was never observed in its corpora (0 firings) | **yes** |
| 3 | Unfilled placeholders | `[Your Name]`, `[INSERT SOURCE]`, `2025-XX-XX` | Wikipedia (Phrasal templates and placeholder text); avoid-ai-writing #43 ("near-definitive"); untell `[INSERT ...]` | Strong by construction, not measured | **yes** |
| 4 | Em dash (U+2014), especially with spaces around it | `the gate (U+2014) not the hook (U+2014) decides` | 180 READMEs name it (most-named pattern); 99 rule files ban it; Wikipedia (now historical); humanizer #8 (weak alone); vale-ai-tells `EmDashUsage` | Mixed. In commits: human 0.022%, but AI rate depends on the repo (37.5% of untell's 3,032 commits, 2.0% of the 200-commit Anthropic-trailer sample). In prose: untell measured 7 of 7 firings on human text. Wikipedia: AI em dashes are usually spaced; Google and Microsoft Vale styles both flag spaced dashes as a style error | **yes** for commit messages; **risky** for docs (humans use them) |
| 5 | Sycophancy and chat closers | `Great question!`, `You're absolutely right`, `I hope this helps`, `Certainly!` | 59 READMEs; Wikipedia (Collaborative communication); untell `sycophancy`, `meta_closer` (precision 1.00, n = 2 and 26 on HC3); humanizer #22; vale-ai-tells `SycophancyMarkers`, `ClosingPleasantries` | Strong for the narrow set. Measured: the broader `let me know if` / `feel free to` hit 45 human cargo commits (0.33%, PR bodies merged by bors), so those two must be excluded | **yes** (narrow list only) |
| 6 | Knowledge-cutoff and source-gap disclaimers | `While specific details are limited...`, `as of my last training update`, `maintains a low profile` | Wikipedia (Hedging disclaimers, 2023 to present); untell `cutoff_disclaimer`; humanizer #23; avoid-ai-writing #26, #46 | Strong by construction for docs; irrelevant to commits | **yes** |
| 7 | Signposting filler | `It's important to note that`, `It's worth noting`, `It should be noted` | 51 READMEs; untell `cliche` family (0.902 HC3, 0.941 RAID as a category); vale-ai-tells `HedgingPhrases`; stop-slop | Good. Measured human 0 to 0.02% in commits; untell commits 0.30% | **yes** |
| 8 | Negative parallelism / negated contrast | `It's not just a cache, it's a contract.`, `not only X but also Y` | 136 READMEs; Wikipedia (Negative parallelisms); humanizer #1 (strongest tell); stop-slop, no-ai-slop #1, vale-ai-tells `ContrastiveFormulas`, tropes gist | Most-named structure, weak measured precision: untell 0.58 on HC3. Measured in commits: 10 human hits in 74,266 (curl: "This is not a bug, this is an optimization"), 0.33% of untell, 0 of 200 trailer commits | **risky** (low FP, low recall; report, do not block) |
| 9 | Participial trailer (superficial -ing analysis) | `..., highlighting its importance.`, `..., ensuring consistency.` | 19 READMEs; Wikipedia (Superficial analyses); untell `participial_trailer` 0.971 on RAID (never fired on HC3); vale-ai-tells `ParticipialPadding`, commit rule `CommitTrailingJustification` | Strongest measured prose tell in untell, but only with a narrow verb list. In commits: human 0.03 to 0.16% for my broader verb set (ensuring, improving, enabling...), AI 0 in both samples, so no signal there | **yes** for docs with the narrow verb list; **no value** in commits |
| 10 | Repetition: repeated trigrams, repeated sentence openers | the same 3-word phrase 5+ times; 40%+ of sentences start with the same word | untell `repeated_phrasing` (AUROC 0.817 length-matched), `repeated_sentence_openers` (0.901 RAID, 0.606 HC3); humanizer #7 | Strong in untell, needs 60+ words. Fits PR bodies and docs, not one-line commits | **yes** (counting, not regex) |
| 11 | Emoji in commit subjects, headings, list items | `✨ feat: add cache`, `## 🚀 Features` | 93 READMEs mention emoji; Wikipedia (Style: emoji in section titles); vale-ai-tells `CommitEmoji`; peakoss/anti-slop `max-emoji-count`; humanizer #20 | Measured: human 0 / 0 / 0.17% (cargo); 16.5% of the 200 trailer commits had emoji outside trailer lines. Projects that adopt gitmoji on purpose will trip it | **yes**, with a per-repo off switch |
| 12 | Commit and edit-summary boilerplate: compliance assurances and "preserved" statements | `Improved clarity, flow, and readability`, `...while preserving the original meaning`, `ensured consistency` | Wikipedia (Edit summaries: canned assurances; preserved/retained/avoided); vale-ai-tells `CommitOverexplanation`, `CommitBuzzwords` | Wikipedia examples are from 2025 to 2026 edit summaries, the closest analogue to commit messages. Not measured here | **risky** (phrase list, report only) |
| 13 | Commit self-reference | `This commit adds...`, `This PR introduces...` | vale-ai-tells `CommitSelfReference` | Measured against: 1.55% of human cargo commits (bors merges the PR body), 0.06% django, 0.16% curl; AI samples 0 to 0.03% | **risky**, likely not worth shipping |
| 14 | Test scoreboard in commit body | `All 47 tests passing`, `12 passed, 0 failed` | vale-ai-tells `CommitTestEnumeration` | Measured: 0 human hits in 74,266; 1 in untell. Rare both ways | **yes** (low recall) |
| 15 | Marketing intensifiers | `production-ready`, `battle-tested`, `blazing fast`, `enterprise-grade` | vale-ai-tells `CommitMarketingAdjectives`; untell promo cluster; Wikipedia (promotional language, now historical) | Measured: human 4 hits (0.005%), AI 0.07% untell | **yes** (low recall) |
| 16 | AI vocabulary cluster | delve, tapestry, testament, seamless, robust, leverage, pivotal, showcase, underscore | 148 READMEs (second most named); Wikipedia (by model era); untell `_AI_VOCAB`; antislop list (517 entries, fiction-derived) | Weak. untell 0.585 to 0.615. Wikipedia: "one or two... may be coincidental", and the list changes by model era (delve dropped off sharply in 2025). Measured in commits: human 0.19 to 0.70%, AI 1.0 to 1.6%. False positives seen: "underscores" (literal identifiers), "enhanced", "robust"; Go projects name their debugger Delve (several CLAUDE.md files in the code-search hits) | **risky** (density threshold of 2+ distinct words, code spans stripped) |
| 17 | Bold-label bullets (inline-header lists) | `- **Performance:** Performance improved` | 50 READMEs; Wikipedia (Style: inline-header vertical lists); humanizer #19; avoid-ai-writing #19, #51; tropes gist (bold-first bullets) | Measured in commits: human 3 hits (cargo), AI 0. Not measured on docs, where human READMEs use it too | **risky** (density, docs only) |
| 18 | Markdown scaffolding in commit bodies | `## Summary`, `## Test plan`, `### Fixed` | vale-ai-tells `CommitChangelogStyle`; Wikipedia (Markdown in edit summaries) | Measured: human 14 (cargo 0.10%), AI 0 in my samples. Not a commit signal in this data | **risky** |
| 19 | Throat-clearing and staged reveals | `Here's the thing:`, `Let's dive in`, `The catch?`, `Honestly?` | humanizer #4 (top five); stop-slop phrases; no-ai-slop #2, #4; untell `rhetorical_opener`; avoid-ai-writing #48; vale-ai-tells `AffirmativeFormulas`, `RhetoricalSelfAnswer` | Many catalogs, no measurement found. My colon-reveal regex fired 0 times on all corpora | **yes** for docs (fixed phrases), no data |
| 20 | Vague attribution | `studies show`, `experts believe`, `industry reports indicate` | 77 READMEs; Wikipedia (Vague attributions, examples marked outdated); untell 0.86 on HC3 (n = 7) | Moderate, small n; rare in commits | **yes** (narrow shape) |
| 21 | Hedge stacking | `could potentially`, `may possibly` | untell 0.526 HC3 vs 0.875 RAID (register, not authorship); humanizer #9 (weak alone); vale-ai-tells `StackedHedges` | Weak and register-dependent. Measured human 0.01 to 0.05% | **risky** |
| 22 | Curly quotes and apostrophes | `“the project”` | 36 READMEs; Wikipedia (Style); humanizer #21 (weak alone) | Weak. Measured human 0.05 to 0.32%, AI 0.10 to 1.5% | **risky** |
| 23 | Double hyphen as dash substitute | `the hook -- not the gate -- decides` | vale-ai-tells `DoubleHyphen`; avoid-ai-writing #15 | Measured against: 0.53% of human django commits, because django subjects use `Fixed #123 -- Did X` by convention | **no** for commits; risky for prose |
| 24 | Copula avoidance | `serves as`, `stands as`, `boasts` | 75 READMEs; Wikipedia (examples flagged outdated); humanizer #18 | untell `inflated_copula` n = 4, interval [0.15, 0.85]: inconclusive | **risky** |
| 25 | Hedged claims in commits | `This should fix...`, `may help` | vale-ai-tells `CommitHedging` | Measured against: humans write it (cargo 0.33%), AI samples 0 | **no** (evidence points the wrong way) |
| 26 | Rule of three / tricolon | `fast, simple, and effective` | 80 READMEs; Wikipedia (Rule of three); humanizer #6; vale-ai-tells `VerbTricolon` | untell measured: the adjective tricolon carries no signal and inverts on MAGE; the AI lean sits in noun lists, which humans write too | **no** |
| 27 | Title-case headings | `Strategic Negotiations And Partnerships` | 35 READMEs; Wikipedia (Style); avoid-ai-writing #20 | Many human docs use title case; not measured | **no** (style choice) |
| 28 | Uniform sentence length (low burstiness) | every sentence 15 to 25 words | untell `burstiness_cv`; avoid-ai-writing #34; vale-ai-tells lists it as out of reach for regex | Statistical, length-sensitive; Wikipedia adds that newer models write 8 to 20 word sentences with more commas and periods (unverified claim on that page) | **no** (statistic, not regex) |

### Where the sources disagree

- **Em dash.** Most rule files and catalogs ban it (99 rule files, 180 READMEs). untell measured it pointing human on prose corpora, and Wikipedia moved it to historical indicators. Both can be true: the corpora are 2022 to 2024 text, and in commits humans almost never use the character (0.022% measured). Recommendation below follows the commit data.
- **Assisted-by trailer.** vale-ai-tells recommends kernel-style `Assisted-by: AGENT:VERSION`. The current Linux `Documentation/process/coding-assistants.rst` on master says only that "AI agents MUST NOT add Signed-off-by tags" and I found no `Assisted-by` text in it (grepped 2026-11-27). A search result (reddit r/linux) says the kernel removed the Assisted-by tag; I did not open it. QEMU's checkpatch rejects `Assisted-by:` and `Generated-by:` outright. So "use Assisted-by instead" is not a settled convention.
- **"Let me know if" / "feel free to".** Catalogs (untell, Wikipedia) list them as chatbot closers. Human PR bodies in cargo use them (45 hits). Keep them out of a blocking rule.

## 2. Suggested regexes (Python `re`, stdlib)

For the "yes" rows. Run on text with fenced code blocks and inline code removed first (vale-ai-tells notes Vale does the same, and our FP list shows identifiers like `underscores`). `\N{...}` named escapes need Python 3.8+.

```python
import re

# 1. AI attribution trailers. Requires the agent email or a model name, so "Co-authored-by: Claude Paroz <claude@...>" passes.
#    Pattern shape follows QEMU scripts/checkpatch.pl lines 1880-1890 (GPL-2.0; reimplemented, not copied).
AI_TRAILER = re.compile(
    r"(?im)^\s*(?:"
    r"co-authored-by:.*(?:noreply@anthropic\.com|\bclaude\s+(?:opus|sonnet|haiku|fable|code)\b|\bcopilot\b|\bchatgpt\b|\bcodex\b|\bcursor(?:agent)?\b|\bgemini\b|\[bot\])"
    r"|(?:generated|assisted)-by:\s*\S"
    r"|.*\bgenerated with \[?claude code\]?"
    r"|.*\N{ROBOT FACE})"
)

# 2-3. Chatbot artifacts, citation leaks, placeholders.
CHAT_ARTIFACT = re.compile(
    r"citeturn\d|oai_citation|contentReference\[oaicite|utm_source=(?:chatgpt\.com|copilot\.com)"
    r"|\bAs an AI language model\b|\[(?:INSERT|Your Name|Your Company)[^\]]*\]|\b20\d\d-XX-XX\b",
    re.I,
)

# 4. Em dash. Commit messages: any occurrence. Docs: report the spaced form only.
EM_DASH_ANY = re.compile(r"\N{EM DASH}")
EM_DASH_SPACED = re.compile(r" \N{EM DASH} ")

# 5. Sycophancy and closers (narrow list; "let me know if" and "feel free to" deliberately excluded).
SYCOPHANCY = re.compile(
    r"(?im)(?:^|(?<=[.!?]\s))(?:Certainly!|Absolutely!|Great question!?|You'?re absolutely right\b|I hope this helps\b)"
)

# 6. Cutoff and source-gap disclaimers (from untell _CUTOFF_RE, trimmed).
CUTOFF = re.compile(
    r"\b(?:as of my (?:last|latest) (?:training|update|knowledge)|my training data|as of my knowledge cutoff"
    r"|while (?:specific |precise )?details (?:are|remain) (?:limited|scarce)|maintains a low profile)\b",
    re.I,
)

# 7. Signposting filler.
SIGNPOST = re.compile(r"\bit(?:['\N{RIGHT SINGLE QUOTATION MARK}]?s| is) (?:important|worth|essential) (?:to note|noting)\b|\bit should be noted\b", re.I)

# 9. Participial trailer, docs only, narrow verb list (untell's list, measured 0.971 precision on RAID).
PARTICIPIAL_TRAILER = re.compile(
    r",\s+(?:under(?:scoring|lining)|marking|reflecting|highlighting|showcasing|emphasizing|signaling"
    r"|cementing|solidifying|paving|demonstrating)\b[^.!?\n]*[.!?]",
    re.I,
)

# 11. Emoji at the start of a commit subject or a markdown heading.
EMOJI_LEAD = re.compile(r"(?m)^(?:#{1,6}\s*)?[\U0001F300-\U0001FAFF☀-➿]")

# 14-15. Test scoreboard and marketing intensifiers (low recall, near-zero human FP measured).
SCOREBOARD = re.compile(r"\ball \d+ tests? (?:pass|passing|passed)\b|\b\d+ passed,? \d+ failed\b", re.I)
MARKETING = re.compile(r"\b(?:production-ready|enterprise-grade|battle-tested|blazing(?:ly)? fast|bulletproof|world-class)\b", re.I)

# 19. Throat-clearing (docs and PR bodies).
THROAT = re.compile(r"(?im)(?:^|(?<=[.!?]\s))(?:Here'?s the thing\b|Let'?s dive in\b|Let'?s break (?:this|it) down\b|Honestly\?|The (?:catch|kicker)\?)")

# 20. Vague attribution (untell _VAGUE_ATTR_RE, first branch).
VAGUE_ATTR = re.compile(
    r"\b(?<!'s )(?:studies|research|reports|analysts|experts|researchers|critics)\s+"
    r"(?:show|shows|suggest|suggests|indicate|indicates|believe|argue|agree|have shown)\b",
    re.I,
)
```

These regexes are suggestions: rows 1, 4, 5, 7, 14 and 15 were measured in section 3 in close variants (the section 3 harness used a naive trailer rule and a slightly different sycophancy list), the rest were not run in this exact form.

Risky rows (16, 17, 21, 22): implement as density counts with thresholds and report-only severity. For row 16, a reasonable start is "2 or more distinct words from the list in one commit body or one paragraph", with code spans stripped and a per-repo allowlist (for example `delve` in Go projects).

## 3. My measurement: regexes on human vs agent commit messages

Method: cloned commit history only (`git clone --bare --filter=tree:0`), took full messages before 2022-11-30 (ChatGPT's public launch, the cutoff Wikipedia uses in "Signs of human writing") for django/django (31,256), curl/curl (29,485), rust-lang/cargo (13,525). Agent side: all 3,032 commits of ssamba1/untell (assumed agent-written: 857 carry an AI trailer, the rest are not proven agent-written), and 200 commits from 75 repos returned by GitHub commit search for `noreply@anthropic.com` (first two result pages; the rest hit a rate limit). Script: scratchpad `scripts/fptest.py`. Counts are messages with at least one match.

| pattern | django | curl | cargo | untell | anthropic-trailer sample |
|---|---|---|---|---|---|
| em dash, any | 5 (0.02%) | 3 (0.01%) | 8 (0.06%) | 1136 (37.5%) | 4 (2.0%) |
| em dash, spaced | 3 | 3 | 6 | 1124 (37.1%) | 4 (2.0%) |
| double hyphen in prose | 167 (0.53%) | 2 | 38 (0.28%) | 182 (6.0%) | 0 |
| AI trailer (naive, any "Claude") | 3 (all "Claude Paroz") | 0 | 0 | 857 (28.3%) | 200 (by construction) |
| emoji anywhere | 0 | 0 | 23 (0.17%) | 2 | 33 (16.5%, outside trailer lines) |
| AI vocabulary, 1+ word | 116 (0.37%) | 56 (0.19%) | 95 (0.70%) | 48 (1.6%) | 2 (1.0%) |
| negated contrast | 0 | 6 | 4 | 10 (0.33%) | 0 |
| "This PR/commit adds" | 18 | 46 | 209 (1.55%) | 1 | 0 |
| trailing ", ensuring/improving..." | 8 | 25 | 22 | 0 | 0 |
| "This should fix" | 8 | 12 | 45 (0.33%) | 0 | 0 |
| "let me know if" / "feel free to" etc | 0 | 1 | 45 (0.33%) | 2 | 0 |
| signpost filler | 0 | 0 | 3 | 9 (0.30%) | 0 |
| curly quotes | 17 | 31 | 43 (0.32%) | 3 | 3 (1.5%) |
| markdown headings in body | 0 | 0 | 14 | 0 | 0 |

Limits of this measurement: only commit messages were tested, not READMEs, docs or code comments, so the "docs" verdicts above rest on untell's prose corpora and on the catalogs. The agent samples are small and skewed (one repo dominates the untell column; the search sample is the first 200 results and its median message is 3,107 characters, so it is mostly squash commits with PR bodies). django has a strong house style, which is why its double-hyphen rate is high.

## 4. Existing tools to reuse or interoperate with

| tool | what it gives us | license (GitHub API, 2026-11-27) | fit for a stdlib-only Python plugin |
|---|---|---|---|
| [ssamba1/untell](https://github.com/ssamba1/untell) `untell/scripts/tells.py` | 20 regex categories plus repetition counters, stdlib-only, with measured precision per category and documented rejected variants | MIT (LICENSE file) | **Best fit.** Same author, same language, same constraints. Port the strong categories and the measurement notes |
| [tbhb/vale-ai-tells](https://github.com/tbhb/vale-ai-tells) | 137 prose rules plus 15 commit rules (`CommitAttribution`, `CommitSelfReference`, `CommitTestEnumeration`, `CommitEmoji`, ...) | MIT, 146 stars | Port rule regexes with attribution; optionally detect a user's existing Vale setup and defer to it. Needs the Vale binary to run as-is |
| [alex-red/AI-isms-heuristic-scanner](https://github.com/alex-red/AI-isms-heuristic-scanner) | `ai-isms` prose linter; README says the core is pure standard library, has genre profiles and `--fail-above` for CI | MIT, 0 stars | Interop via subprocess if installed. Brand new and unproven; PyPI availability not verified by me |
| [conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) | 56-pattern catalog, 3-tier word table, deterministic Node detector, pre-commit hook and Actions gate | MIT, 6375 stars | Reference for word tiers and exceptions; Node runtime, so not a dependency |
| [QEMU scripts/checkpatch.pl](https://github.com/qemu/qemu/blob/master/scripts/checkpatch.pl) L1880-1890 | Production regex rejecting AI trailers | GPL-2.0 (file header) | Use as the reference shape only; reimplement, do not copy into an MIT codebase |
| [blader/humanizer](https://github.com/blader/humanizer) | 26-pattern skill, the most-starred catalog (74,274 stars), Wikipedia-derived | MIT | Complement for rewrite suggestions; it is a prompt, not a checker |
| [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop), [petergyang/no-ai-slop](https://github.com/petergyang/no-ai-slop) | Phrase and structure lists (throat-clearing, binary contrasts, colon reveals) | MIT, MIT | Phrase lists to mine; prompts, not checkers |
| [peakoss/anti-slop](https://github.com/peakoss/anti-slop) | GitHub Action on PR metadata (max emoji count, description length, conventional commits) | AGPL-3.0 | Interoperate (recommend alongside); do not copy code |
| [vale-cli/vale](https://github.com/vale-cli/vale) + [Google](https://github.com/errata-ai/Google) / [Microsoft](https://github.com/errata-ai/Microsoft) styles | Prose lint engine; both styles flag spaced em dashes as a style error | MIT | Optional backend if present |
| [jorisroovers/gitlint](https://github.com/jorisroovers/gitlint), [commitlint](https://github.com/conventional-changelog/commitlint) | Commit-message lint hosts that accept custom rules | MIT, MIT | Could ship our trailer rule as a gitlint user rule too |
| [sam-paech/antislop-sampler](https://github.com/sam-paech/antislop-sampler) | 517-entry over-represented phrase list | Apache-2.0 | Not suitable: generated from fiction (names like Elara, "shivers down"); the README itself says to roll your own list |
| [dteirney/vale-agent-prose](https://github.com/dteirney/vale-agent-prose) | Claude Code plugin linting agent-written markdown, comments, commits via Vale | NOASSERTION (no license detected) | Look, do not copy |
| proselint, write-good, alex | General prose linters | BSD-3-Clause, MIT, MIT | Not AI-specific; skip |

## 5. Recommendation for no-git-slop

Ship three tiers. **Block** (pre-commit / PR check fails): rows 1 to 3 (trailers, chatbot artifacts, placeholders), plus em dash in commit messages (row 4) behind a repo setting that defaults on. **Warn**: rows 5, 6, 7, 9 (docs only), 11, 14, 15, 19, 20. **Off by default, report-only**: rows 8, 12, 16, 17, 21, 22, 24. Do not ship rows 13, 23 (in commits), 25, 26, 27, 28 as regex rules: the measured data or the sources say they flag humans or carry no signal.

## 6. What this report did not do

- Did not read the 1,202 keyword-scanned READMEs or the 258 rule files line by line; their counts come from regex scans and are reported as such. The general linters (proselint, write-good, alex, gitlint, commitlint, Vale) were skimmed, not studied.
- Did not measure anything on READMEs, docs or code comments (no human doc corpus was built). Doc-side verdicts lean on untell's measurements and the catalogs.
- Did not open the vale-ai-tells rule YAML files, only its README; the commit-rule descriptions are as the README states them.
- The 435-repo census inside untell (`docs/humanizer-census.md`) was read as a document; its repos are not counted in my coverage unless I fetched them myself.
- Claims I repeat but did not verify: the Wikipedia statement about a July 2026 em dash study; Wikipedia's GPT-6-era vocabulary list; vale-ai-tells' Allstacks emoji figure (about 25% to 75% of organizations) and its cited papers; the reddit claim that the kernel removed Assisted-by.
- GitHub search hit secondary rate limits several times, so the repo sweep is not exhaustive; the coverage file lists only what was actually fetched.
