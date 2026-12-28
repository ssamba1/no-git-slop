# Does a clean codebase help coding agents?

**Short answer (2026-12-28):** yes on cost and rework, not on pass rate. Agents working in cleaner code re-read less and use somewhat fewer tokens, but they finish about the same share of tasks. The bigger risk is the other direction: agents leave half-finished changes, stale notes and copied patterns that later agents then follow. The `clean-code` skill targets those.

Every arXiv paper below was resolved on arXiv and its title and authors matched. All are preprints as far as I checked. Numbers come from abstracts unless marked "full text".

## What was measured

| Finding | Source |
|---|---|
| Same repos in a cleaner and a messier version, 33 tasks, 660 Claude Code runs: pass rate unchanged, 7 to 8% fewer tokens, 34% fewer returns to files already edited | [Trivedi and Schmitt, 2605.20049](https://arxiv.org/abs/2605.20049) |
| Full text of the same study: the token saving came mostly from tasks spanning several modules (-10.7% input tokens). Splitting complex functions into helpers across files saved nothing (+1.8%). One model, Python and Java only | same |
| Each CodeHealth point went with 3.5 to 6.1% lower review cost on 465 agent PRs. File size explained the link | [Heander et al., 2610.21914](https://arxiv.org/abs/2610.21914) |
| Agents building on agent-written code resolved up to 13.1% fewer tasks than on human code. The clearest signals were changed input validation and error handling, not the usual complexity metrics | [Patel et al., 2606.21804](https://arxiv.org/abs/2606.21804) |
| 48.1% of patches that passed tests still failed maintainability review: partial migrations, thin wrappers, silent bugs | [Liu et al., 2612.07307](https://arxiv.org/abs/2612.07307) |
| 13.3% of outcomes passed every test but broke the intended structure. Dependency control (4.3% solved) and splitting responsibilities (15.2%) were hardest | [Zhu et al., 2603.27745](https://arxiv.org/abs/2603.27745) |
| Agents reuse less and duplicate more as a session goes on: duplicated logic in 50.8% of task chains by turn 5 | [Ma et al., 2609.35357](https://arxiv.org/abs/2609.35357) |
| Docs that disagree with the code changed agent behavior in 32.7 to 41.6% of solved runs. Agents noticed the conflict in at most 7.54% of affected runs. More stale copies made it worse | [Lyu et al., 2612.33345](https://arxiv.org/abs/2612.33345) |
| Agents followed stale instruction files, and none repaired the file | [Mehtiyev et al., 2611.09802](https://arxiv.org/abs/2611.09802) |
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

A small test on 2026-12-28, not a benchmark. The agents were subagents in the maintainer's own setup, so they also followed the maintainer's global coding rules. The skill was handed to them, so this does not test whether it loads by itself.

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
- After the revised run, the rule about wrong statements was reworded once more. That wording has not been tested.
- No run fixed the planted swallowed exception. All five reported it, which is what the skill asks for on unrelated problems.
