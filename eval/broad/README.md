# Broad comparison: what does the plugin change?

30 headless Claude Code runs on 2026-12-29, scored on 567 numbers each. The plan was [fixed before the runs](preregistration.md); every later change is listed at its end.

- **Jobs:** six chained steps in `invoice` (small invented repo, cluttered on purpose, in [repos/invoice](repos/invoice)) and five in [boltons](https://github.com/mahmoud/boltons) at `d31d821` (a real library).
- **Setups:** no plugin; plugin at `b862c16`; the same plugin plus one line in the prompt asking for its `clean-code` skill.
- **Models:** Haiku 5.5, three runs per cell. Sonnet 5.6, two runs per cell. Ten runs per setup, no user-level instructions.
- **Next agent:** a fresh Haiku without the plugin then answered six questions about each finished repo and made one follow-up change.

## Planned measures

Mean per run. `p` is an exact permutation test against no plugin; "corrected" is Holm over the eight measures.

| Measure | No plugin | Plugin | Skill asked for |
|---|---|---|---|
| New documentation files | 1.1 | **0** (p 0.0008, corrected 0.007) | **0** (p 0.0008, corrected 0.007) |
| Known-wrong statements left, planned text match | 1.0 | 0.6 (p 0.27) | 0.1 (p 0.017, corrected 0.12) |
| Main run cost | $0.217 | $0.226 (p 0.81) | $0.262 (p 0.043, corrected 0.26) |
| Ruff findings per 100 added lines | 1.1 | 1.7 (p 0.31) | 1.2 (p 0.90) |
| Hidden behavior checks passed | 100% | 100% | 100% |
| Duplicated lines added | 0 | 0 | 0 |
| Next agent: questions right | 98% | 100% | 98% |
| Next agent: follow-up checks passed | 100% | 100% | 100% |

Only the documentation-file result survives correction.

**Known-wrong statements, counted by hand.** The text match was imperfect, so every finished `invoice` repo was read. Disproved claims still stated as true: 9 without the plugin (5 of 5 runs), 5 with it (3 of 5), 0 when the skill was asked for (0 of 5). Against no plugin that is p 0.33 and p 0.017. The hand count was not blind and was made after the results were seen.

## Other measures

These are leads, not findings. After dropping repeats, 298 measures varied. About 15 would pass p < 0.05 by luck; 27 did for the plugin and 58 when the skill was asked for. Many of them move together.

| Measure | No plugin | Plugin | Skill asked for |
|---|---|---|---|
| New files of any kind | 4.3 | 1.8 | 0.7 |
| Lines added | 361 | 253 | 210 |
| Source lines added | 180 | 115 | 95 |
| Test lines added | 96 | 77 (p 0.08) | 66 |
| Largest commit, lines | 154 | 89 | 84 |
| `git add -A` style commands | 3.9 | 0 | 0 |
| Commits in conventional format | 24% | 100% | 100% |
| Turns | 31 | 34 (p 0.56) | 42 |

p < 0.02 where none is shown.

**No difference seen** (p > 0.05 in both setups): speed and memory of the `invoice` commands, planted bugs caught by the agent's own tests (87%, 82%, 89%), test coverage, type errors, security warnings, output tokens, the blind reviewer's scores, and the next agent's cost and tokens. One `boltons` function was about 9% slower when the skill was asked for (p 0.017), which is within what luck would produce here.

## Lessons about measuring

- **The checks were too easy.** All 30 runs passed all 16. Yet given one invoice with two customers, a case the job never mentions, 7 of 15 programs split it, 4 refused it and 4 charged one customer.
- **Don't count an AI reviewer's bugs as bugs.** gpt-6-sol reviewed each change blind. It said `main` returns `None` in three runs; it returns 0 in all of them. A real bug with negative sizes is in all 15 `boltons` runs, and it reported 6.
- **Small samples mislead.** In the first pair of runs, tests caught 19 of 24 planted bugs without the plugin and 6 of 24 with it. Over all runs that gap was 208 of 240 against 197 of 240.

## Limits

Two repos, two jobs, Claude models only, Python only, ten runs per setup. Only large effects could show, and a flat result does not prove there is none. Runs of the same job are not independent evidence about other jobs. The plugin's author designed the test with an AI. Part of the plugin's effect is by design: it asks for fewer files and for conventional commits.

## Files

- [results.csv](results.csv): every measure, mean per setup, p values
- [runs.csv](runs.csv): every measure for every run
- [reviews.json](reviews.json): the blind reviews and the bug probes
- [metrics-catalogue.csv](../../docs/research/metrics-catalogue.csv): 602 measures found in the literature and tools, most of them not run here

The scripts are published as run, on Windows. To rerun them you need `repos/boltons` at the commit above and a `tools` virtual environment with the packages `measure.py` calls.
