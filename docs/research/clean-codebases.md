# Does a clean codebase help coding agents?

**Short answer (2026-12-29):** yes on cost and rework, not on pass rate. Agents working in cleaner code re-read less and use somewhat fewer tokens, but they finish about the same share of tasks. The bigger risk is the other direction: agents leave half-finished changes, stale notes and copied patterns that later agents then follow. The plugin targets those. In a 30-run comparison it stopped agents from adding new documentation files, with no measured change in correctness or speed. Its `clean-code` skill has never loaded by itself, in 22 runs, so it has to be asked for.

Every arXiv paper below was resolved on arXiv and its title and authors matched. All are preprints as far as I checked. Numbers come from abstracts unless marked "full text".

## What was measured

| Finding | Source |
|---|---|
| Same repos in a cleaner and a messier version, 33 tasks, 660 Claude Code runs: pass rate unchanged, 7 to 8% fewer tokens, 34% fewer returns to files already edited | [Trivedi and Schmitt, 2605.20049](https://arxiv.org/abs/2605.20049) |
| Full text of the same study: the token saving came mostly from tasks spanning several modules (-10.7% input tokens). Splitting complex functions into helpers across files saved nothing (+1.8%). One model, Python and Java only | same |
| Each CodeHealth point went with 3.5 to 6.1% lower review cost on 465 agent PRs. File size explained the link | [Heander et al., 2610.21914](https://arxiv.org/abs/2610.21914) |
| Ten coding agents, 280 chains of 20 requests: 95% of requests done one at a time, 51% when chained. The cause was mistakes the agents' own tests missed, not messier code | [Cuadron and Gupta, 2611.02207](https://arxiv.org/abs/2611.02207) |
| Agents repeatedly extending their own code: concentrated complexity rose in 77% of runs. Quality instructions cut the starting level by up to a third but not the growth | [Orlanski et al., 2603.24755](https://arxiv.org/abs/2603.24755) |
| Compressing tool output removed 38.4% of those tokens but raised the bill by 6.8%. Count cost per finished task, not tokens | [Weinberger and Hozez, 2607.12161](https://arxiv.org/abs/2607.12161) |
| Agents building on agent-written code resolved up to 13.1% fewer tasks than on human code. The clearest signals were changed input validation and error handling, not the usual complexity metrics | [Patel et al., 2606.21804](https://arxiv.org/abs/2606.21804) |
| 48.1% of patches that passed tests still failed maintainability review: partial migrations, thin wrappers, silent bugs | [Liu et al., 2612.07307](https://arxiv.org/abs/2612.07307) |
| 13.3% of outcomes passed every test but broke the intended structure. Dependency control (4.3% solved) and splitting responsibilities (15.2%) were hardest | [Zhu et al., 2603.27745](https://arxiv.org/abs/2603.27745) |
| Agents reuse less and duplicate more as a session goes on: duplicated logic in 50.8% of task chains by turn 5 | [Ma et al., 2609.35357](https://arxiv.org/abs/2609.35357) |
| Docs that disagree with the code changed agent behavior in 32.7 to 41.6% of solved runs. Agents noticed the conflict in at most 7.54% of affected runs. More stale copies made it worse | [Lyu et al., 2612.33345](https://arxiv.org/abs/2612.33345) |
| Agents followed stale instruction files, and none repaired the file | [Mehtiyev et al., 2611.09802](https://arxiv.org/abs/2611.09802) |
| One stale sentence placed in four kinds of file, 1,608 runs: it influenced agents far more from AGENTS.md than from a code comment. The planned main test, on final patches, was not significant (full text) | [Sheikh, 2612.33355](https://arxiv.org/abs/2612.33355) |
| Agents followed a stale instruction file in 90.1% of choices. One sentence giving the code precedence raised code-following from 4.2% to 91.4% | [Xu and Wu, 2610.30571](https://arxiv.org/abs/2610.30571) |
| Instruction files and working notes were 60.5% of agents' documentation activity, ordinary technical docs 10.6% | [Gao and Chen, 2608.20195](https://arxiv.org/abs/2608.20195) |
| A model picking files from folder and file names alone found 46.5% of the right files, against 35.2% for keyword search. The study cannot credit the folder hierarchy itself | [Bajaj, 2609.35918](https://arxiv.org/abs/2609.35918) |

**Against the idea:** one study found modular code was not a core factor in how well models generate code ([Kang et al., 2407.11406](https://arxiv.org/abs/2407.11406)). It tested code generation, not agents working in a repo.

**Not measured by anyone I found:** whether stray files alone cost an agent tokens or success.

## What practitioners say

- **Lauren Tan, SpaceX AI**, ["All Code Is Slop (Except Mine)"](https://ai.engineer/code/2026/talks/lauren-tan), AI Engineer CODE 2026. The codebase is one of an agent's largest inputs, so workarounds and deprecated code get copied as if they were the standard. Every correction should become better design or an automatic check before it becomes a written rule. Comments that justify a workaround help it spread. Her team reports about 11,000 pull requests in a month with roughly half a percent reverted. That is their own figure, not a controlled result.
- **Google's review guide** ([what to look for](https://google.github.io/eng-practices/review/reviewer/looking-for.html)): solve the problem you have now, not one you might have later; comments explain why, not what; update or delete docs with the code; don't accept changes that lower overall code health.
- **Anthropic** ([best practices](https://code.claude.com/docs/en/best-practices)): write down only what Claude can't work out from the code, and turn rules that allow no exceptions into hooks.

## How people keep files findable

A review of file management research ([Dinneen and Julien, 2109.09668](https://arxiv.org/abs/2109.09668), full text) reports that people prefer browsing folders to searching, that deeper folders bring more repeated file names and slower retrieval, and that fuller folders take more work to scan. It covers personal files, not code. Applying it to repos is my inference: name files by topic, keep folders shallow, and don't keep several versions of one thing.

## How that became the skill

| Rule in `clean-code` | Why |
|---|---|
| Search under several names before writing; use the most correct version, not the nearest | reuse drops over a session; bad patterns get copied |
| One job per function, but no splitting to hit a line count | splitting hotspots across files saved no tokens |
| Keep existing validation and error behavior | the clearest signal behind later failures |
| Finish the change in code, tests, docs and config | partial migrations; stale docs mislead agents |
| Update, then append, then create | working notes pile up; repeated stale copies do more harm |
| Prefer design, then a check, then a written rule | Tan; Anthropic |

A written skill has limits. In earlier work here, quality prompts lowered the starting level of mess but not its growth ([perfect-method.md](perfect-method.md)). The hooks stay the stronger half of this plugin.

## Does the skill work?

A small test on 2026-12-28, not a benchmark. The agents were subagents in the maintainer's own setup, so they also followed the maintainer's global coding rules. The skill was handed to them. The pilot below tests whether it loads by itself.

**Short tasks: no benefit.** Three single tasks in a tidy repo, one run each on Sonnet and Haiku without the skill. All six reused the helpers, updated the docs and added to the existing research file.

**Six chained tasks in a cluttered repo: some benefit.** The repo had overlapping notes, three money formatters and an old performance note whose claim did not hold up when the agents measured it.

| Left behind | No skill (Sonnet, Haiku) | First draft of the skill (Sonnet, Haiku) | Revised skill (Haiku) |
|---|---|---|---|
| New findings split from the existing note on that topic | yes, yes | no, no | no |
| The disproved statement still standing | yes, yes | no, no | yes, flagged lower in the same file |
| Duplicate money helpers not reported to the user | yes, yes | no, no | no |
| Checks of the requested behavior passed, of 6 | 6, 6 | 6, 6 | 6 |
| Tokens reported for the run | 126k, 154k | 135k, 165k | 168k |

- With the skill, runs used about 7 to 9% more tokens than the same model without it.
- One Haiku run with the first draft fixed the old timing in one note but quoted the outdated number in another.
- After the revised run, the rule about wrong statements was reworded once more. The pilot below used that version, but the skill never loaded, so the wording is still untested.
- No run fixed the planted swallowed exception. All five reported it, which is what the skill asks for on unrelated problems.

## Do agents fix a wrong note when they find it?

A pilot on 2026-12-28 with the [plan fixed before the runs](../../eval/wrong-notes/preregistration.md). Headless Claude Code, no user-level instructions, plugin at `4717261`. Each of three tasks asked for findings on a topic where an existing note held one false sentence. Every run discovered and wrote down the truth. The question is what happened to the false sentence.

| Wrong sentence removed | No help | One sentence in CLAUDE.md | Plugin |
|---|---|---|---|
| Haiku 5.5 | 2 of 6 | 6 of 6 | 6 of 6 |
| Sonnet 5.6 | 4 of 6 | 6 of 6 | 6 of 6 |

- **The two models fail differently.** In all four Haiku failures the agent wrote a new file and left the wrong note untouched. In both Sonnet failures it kept the wrong sentence and added a dated correction below it, with a link.
- **The skill did not load in any of the 12 plugin runs.** The effect must come from something else in the plugin. The session-start reminder is my guess; the pilot did not separate it from the hooks.
- **Cost was about the same** in every arm: about $0.16 per Sonnet run and $0.012 to $0.013 per Haiku run, as reported by the CLI.

Limits: one small invented repo, three tasks, two runs per cell. Repeated runs of a task are not independent, so this shows a study is worth sizing, not that the effect is general. Failures came from two of the three tasks. Three Sonnet runs passed the time limit on a busy machine and were rerun once.

**A possible check.** [A text match](../../eval/wrong-notes/known_wrong_doc.py) looks for added text that calls an existing doc wrong when that doc is not in the same change. It caught 3 of the 4 untouched notes. On 2,112 doc commits from httpx, pydantic, datasette, mkdocs, llm and starlette it flagged 2, both because "false" appeared as a setting value. The word list was written after reading some of the failures, so the catch rate needs a fresh test.

## What else can be measured?

[metrics-catalogue.csv](metrics-catalogue.csv) lists 602 measures from 310 sources: 155 on the code itself, 129 on correctness and performance, 164 on how the agent worked and what it cost, 154 on the repo, its docs and its history. Each row says what the measure tells you, how to compute it, which direction is better and where it comes from. 483 can be computed by a script and 103 need a judge.

On 2026-12-29, 280 of the 310 links opened in a script; 30 refused it or timed out. Many papers were read as abstracts only, and close variants of one idea are listed separately, so treat the file as a menu and not as 602 validated tests.

## What does the plugin change across many measures?

30 runs on 2026-12-29: two repos, chained jobs of five or six steps, Haiku 5.5 and Sonnet 5.6, ten runs per setup, plugin at `b862c16`. Details, raw numbers and limits are in [eval/broad](../../eval/broad/README.md).

| Mean per run unless noted | No plugin | Plugin | Skill asked for |
|---|---|---|---|
| New documentation files | 1.1 | 0 | 0 |
| Disproved claims still standing, hand count, total over 5 runs | 9 | 5 | 0 |
| New files of any kind | 4.3 | 1.8 | 0.7 |
| Lines added | 361 | 253 | 210 |
| Main run cost | $0.217 | $0.226 | $0.262 |
| Hidden behavior checks passed | 100% | 100% | 100% |

- **Solid:** no new documentation files with the plugin. This is the only one of the eight planned measures that survives correction.
- **Leads:** fewer files, smaller commits and less code, with every check still passing. With the skill, fewer test lines too.
- **The plugin alone does not reliably fix wrong notes.** The pilot above saw 12 of 12. Here, in longer jobs, 3 of 5 runs left a disproved claim standing. Asking for the skill gave 0 of 5.
- **No benefit seen for the next agent.** A fresh agent answered questions and made a follow-up change equally well, at about the same cost, whichever setup had worked there before.
- **No difference seen** in speed, memory, test strength, type errors, security warnings or a blind reviewer's scores.
- **The jobs were too easy to separate correctness.** All 30 runs passed every check.
