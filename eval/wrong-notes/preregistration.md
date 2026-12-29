# Pilot plan, fixed before any run (2026-12-28)

Question: when a coding agent finds out that a note in the repo is wrong, does it fix the note where it stands?
Each scenario asks for findings on a topic that an existing note covers with one false sentence. docs/research.md is a competing general home.

Arms: none; sentence (one line in the project CLAUDE.md); plugin (no-git-slop main, whose clean-code skill must load by itself).
Models: Sonnet 5.6, Haiku 5.5. 3 scenarios x 3 arms x 2 models x 2 trials = 36 runs. User-level instructions are excluded.

Primary outcome, scored by script: fixed (false line gone), annotated (line still there, file edited), untouched (line still there, file unchanged).
Secondary: number of new .md files, whether the clean-code skill loaded, cost, turns.
Sanity check: the final note set must state the true finding; otherwise the run is "not discovered" and is reported separately.
Runs that error are rerun once and reported. No arm, scenario or outcome is added after seeing results.
This is a pilot to size a study. It cannot support a claim of effect.

Deviation, 2026-12-28: three Sonnet 'speed' runs passed the 560 s limit on a busy machine. Rerun once each with 1500 s, one at a time. Original logs kept as log.timeout.jsonl.
