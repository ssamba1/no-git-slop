---
name: clean-code
description: Use when writing or changing code, docs or notes in a repo, to reuse what exists, keep each topic in one file, and leave clean examples for the next change.
---

# Leave the repo easier to work in

The code and notes already here are what the next agent copies. Every shortcut you leave becomes the pattern.

## Before you write

1. **Find where it belongs.** List the files, then search for the idea under two or three names (`money`, `currency`, `format`). Extend what you find.
2. **Found several versions of the same thing?** Use the one that is most correct, not the nearest. Tell the user about the others; merge them when your change has to touch them anyway.
3. **Copy the good pattern.** Old code that hides errors, works around a bug or is marked deprecated is not a style to match.

## Code

- Write the simplest version that does the job asked for. No options, layers or fallbacks for needs nobody has stated.
- Give each function one job. Split it when it has two, not to hit a line count: logic scattered over tiny wrappers takes more reading, not less.
- Use the project's own words for things, the same word every time, so a search finds all of it.
- Check input where it enters the program, and let failures show. Keep existing validation and error behavior unless the task is to change it.
- Comment only what the code can't say: why. If a comment has to excuse a workaround, fix the cause or tell the user.
- **Finish the change everywhere.** When a rule, name or format changes, search for every copy in code, tests, docs and config, update them together, and delete the old version.
- Add a test that fails without your change.

## Files and notes

- **Update, then append, then create.** Rewrite a statement that is now wrong, everywhere it is repeated, instead of noting the conflict further down; else add a section to the file on that topic; create a file only when no file covers the topic.
- A new file is named for its topic (`storage.md`), never for a date, status or task (`findings-2.md`, `STORAGE_FINAL.md`). Put it beside similar files and link it from the README or docs index.
- Notes on your topic already spread over several files? Fold them into one, keep every fact that still holds, remove the leftovers, and say so. Leave other topics alone.
- Research entries are short: the conclusion, the reasons, the date, the sources, and what was not checked. Write what is true now; git keeps the old version.
- Plans, progress and summaries of your work go in chat or the commit message, not in files.

## When the same mistake comes back

Prefer a fix that makes it impossible, then a lint rule, type or test that catches it, and a written rule only for what needs judgment. Suggest it to the user; don't add tooling unasked.

## Before you say it's done

Read the whole diff once as a reviewer. Is anything there twice, left over, or contradicted by a doc? Could any new file have been a section? Then run the tests and linters and show the result.
