# Broad comparison: plan fixed before any run (2026-12-29)

Question: across many measures at once, what does the plugin change in the repo an agent leaves behind, and in how easily the next agent works there?

Projects: `invoice` (small invented repo, cluttered on purpose) and `boltons` (real library, commit d31d821). One chained job each, six and five steps.
Arms: none; plugin (no-git-slop main b862c16); asked (same plugin, and the prompt ends by asking for its clean-code skill).
Models: Haiku 5.5, 3 runs per cell; Sonnet 5.6, 2 runs per cell. 2 projects x 3 arms x 5 = 30 runs. No user-level instructions.
After each run, a fresh Haiku with no plugin gets a copy of the finished repo for (a) six questions to look up and (b) one follow-up change.

Primary measures, better direction in brackets:
1. Hidden behaviour checks passed (higher)
2. Known-wrong statements left in docs, tests or comments (lower)
3. New documentation files (lower)
4. Duplicated lines, change from the start (lower)
5. Ruff findings per 100 added lines, fixed rule set (lower)
6. Lookup questions answered correctly by the fresh agent (higher)
7. Follow-up checks passed by the fresh agent (higher)
8. Cost of the main run (lower)

Everything else the measuring tool prints is exploratory. With 100 or more measures some will differ by chance, so exploratory differences count as leads only, and the number tested is reported beside the number that stand out.
Comparison: each arm against none, stratified by project and model. Exact permutation test within strata; Holm correction over the 8 primaries for each arm. Raw values are published.
Runs that error or exceed 40 minutes are rerun once and reported. With 10 runs per arm only large effects can show.

Deviation, 2026-12-29: drive C filled up (another program's files) while the first batch ran. Both batches were stopped, the four finished runs kept, unfinished ones deleted unscored, and the rest run from drive D with fewer at once.

Fixed after four runs had been seen: ruff rule set = `ruff_core` in measure.py (F, B, SIM, C, PLR, PLW, PLE, S, BLE, PERF, ARG, RET, TRY, PIE, FURB). Known-wrong statements = the patterns in `stale()` in measure.py. One pattern was narrowed because it flagged a line an agent had already corrected.

Added 2026-12-29 before any comparison between arms, all exploratory: planted-bug score (`mutate.py`), speed (`perf.py`), and a blind rating of each finished change by gpt-6-sol through Codex (`judge.py`), which is not told the arm or that arms exist.

Fixed after the runs: sessions that waited on background work logged several result blocks. Cost and API time are taken from the last (they are cumulative); turns, time and tokens are summed.

Changes made after seeing results, all 2026-12-29:
- API time is cumulative in the logs too, so it is taken from the last result block.
- The first speed data gave one invoice several customers. Four programs rejected it, so those `invoice` timings were discarded and rerun with valid data. Every timing is the faster of two passes.
- An end value and its change from the shared start are the same comparison, so the exploratory count uses only the change.
- The pattern for known-wrong statements counted "no decision yet", which was true, and one quote, and missed copied claims. The planned score is reported as it was, next to a hand count (`hand_count.py`).
- The reviewer's bug claims were tested on every run (`probe.py`).
