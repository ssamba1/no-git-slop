# A1 coverage: sources looked at

Date checked for every row: 2026-11-27. Stars are from the GitHub search or repos API on that date (blank where not fetched or not applicable).

## Counts (computed from the table below)

- Rows (sources looked at): **1492**
- used: **221**, related: **302**, off-topic: **969**
- By kind: repo READMEs 1222, rule files (CLAUDE.md, AGENTS.md, .cursorrules, hooks) 258, other (untell files, Wikipedia, gist, QEMU, kernel doc, commit corpora) 12
- Read by hand (the rest were fetched and keyword-scanned only): 32

## How relevance was assigned

- **used**: read by hand and cited in ai-writing-tools.md, or a rule file whose text bans an AI writing habit (regex: a ban word such as no, never, avoid, within 80 characters of em dash, Co-Authored-By, Generated with, delve, emoji, AI attribution).
- **related**: README fetched and keyword-scanned; it names at least two of 17 AI-writing pattern keywords (see scratchpad scripts/scan.py). Not read line by line.
- **off-topic**: README names fewer than two of those keywords (mostly UI-slop, code-slop, detector, or humanizer-API repos), or the README could not be fetched.
- Candidates came from 65 `gh search repos` queries and 8 `gh search code` queries run this session. Several later queries hit GitHub secondary rate limits and returned nothing. A README that could not be fetched is counted off-topic, not dropped.

| url | stars | date checked | relevance | note | how read |
|---|---|---|---|---|---|
| https://github.com/blader/humanizer | 74274 | 2026-11-27 | used | 26-pattern table derived from Wikipedia; five strongest tells; weak-alone flags (dashes, qualifiers, curly quotes) | README fetched via gh api, read by hand |
| https://github.com/hardikpandya/stop-slop | 19260 | 2026-11-27 | used | README plus references/phrases.md and structures.md: throat-clearing openers, binary contrasts, negative listing, adverb ban | README fetched via gh api, read by hand |
| https://github.com/conventional-changelog/commitlint | 18855 | 2026-11-27 | used | commit-message linter, JS; plugin host | README fetched via gh api, read by hand |
| https://github.com/petergyang/no-ai-slop | 13848 | 2026-11-27 | used | 20+ patterns: binary contrasts, colon reveals, dramatic fragments, synonym cycling | README fetched via gh api, read by hand |
| https://github.com/conorbronsdon/avoid-ai-writing | 6375 | 2026-11-27 | used | 56-pattern catalog, 3-tier word table, deterministic Node detector, pre-commit and Actions gate | README fetched via gh api, read by hand |
| https://github.com/get-alex/alex | 5111 | 2026-11-27 | used | insensitive-language linter; not AI-specific | README fetched via gh api, read by hand |
| https://github.com/btford/write-good | 5110 | 2026-11-27 | used | general prose linter (weasel words, passive); not AI-specific | README fetched via gh api, read by hand |
| https://github.com/amperser/proselint | 4605 | 2026-11-27 | used | general prose linter; not AI-specific; BSD-3 | README fetched via gh api, read by hand |
| https://github.com/hexiecs/talk-normal | 1889 | 2026-11-27 | used | system prompt that removes filler; prompt-only, no checker | README fetched via gh api, read by hand |
| https://github.com/yetone/kill-ai-slop | 1484 | 2026-11-27 | used | UI-focused field guide of 33 tells; JS scanner; mostly visual, little prose | README fetched via gh api, read by hand |
| https://github.com/jorisroovers/gitlint | 973 | 2026-11-27 | used | commit-message linter with user-defined regex rules; host for trailer checks | README fetched via gh api, read by hand |
| https://github.com/peakoss/anti-slop | 872 | 2026-11-27 | used | GitHub Action, PR metadata checks: max emoji count, description length, conventional commits | README fetched via gh api, read by hand |
| https://github.com/sam-paech/slop-forensics | 373 | 2026-11-27 | used | toolkit to compute over-represented words and n-grams per model | README fetched via gh api, read by hand |
| https://github.com/sam-paech/antislop-sampler | 360 | 2026-11-27 | used | sampler with 517-entry phrase list (fetched JSON); fiction-derived (elara, tapestry, shivers down) | README fetched via gh api, read by hand |
| https://github.com/tbhb/vale-ai-tells | 146 | 2026-11-27 | used | Vale package, 137 prose rules plus 15 commit-message rules (CommitAttribution, CommitSelfReference, etc) | README fetched via gh api, read by hand |
| https://github.com/errata-ai/Microsoft | 114 | 2026-11-27 | used | Microsoft style for Vale; Dashes.yml flags spaces around em/en dash (read) | README fetched via gh api, read by hand |
| https://github.com/errata-ai/Google | 98 | 2026-11-27 | used | Google style for Vale; EmDash.yml flags spaced dashes (read) | README fetched via gh api, read by hand |
| https://github.com/dteirney/vale-agent-prose | 1 | 2026-11-27 | used | Claude Code plugin wrapping Vale for agent-written markdown, comments, commit messages | README fetched via gh api, read by hand |
| https://github.com/alex-red/AI-isms-heuristic-scanner | 0 | 2026-11-27 | used | pip ai-isms, stdlib-only prose linter with rule ids, spans, genre profiles | README fetched via gh api, read by hand |
| https://github.com/vale-cli/vale |  | 2026-11-27 | used | rule engine that vale-ai-tells and Google/Microsoft styles run on | README fetched via gh api, read by hand |
| https://github.com/samber/cc-skills-golang/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "avoids ,  riding in the same sentence as the rule via an em dash" | rule file fetched via gh code search |
| https://github.com/emoncms/emoncms/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No em dash" | rule file fetched via gh code search |
| https://github.com/tcalmant/ipopo/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "no en/em dash" | rule file fetched via gh code search |
| https://github.com/thehimel/learning-platform-api/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "no em dash" | rule file fetched via gh code search |
| https://github.com/monzta1/ToneCommand/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No em dash anywhere: code, comments, docs, commit messages. No Co-Auth" | rule file fetched via gh code search |
| https://github.com/moncho/dry/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No em dashes. No AI vocabulary (delve" | rule file fetched via gh code search |
| https://github.com/svviitzerland/nimbus/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never use dashes or colons in copy.** No dashed lines or borders, no e" | rule file fetched via gh code search |
| https://github.com/tina4stack/tina4-documentation/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "NEVER use em dash" | rule file fetched via gh code search |
| https://github.com/loopress/loopress/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never use the em dash" | rule file fetched via gh code search |
| https://github.com/openlinker-project/openlinker/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "never an em dash" | rule file fetched via gh code search |
| https://github.com/take2rohit/take2rohit.github.io/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No em dash" | rule file fetched via gh code search |
| https://github.com/Sukrittt/aviary-mobile/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No em dash" | rule file fetched via gh code search |
| https://github.com/EaseHee/rhino-mcp/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "no Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/antonellof/gitgui/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Do not use the em dash" | rule file fetched via gh code search |
| https://github.com/pbakaus/agent-reviews/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No em dash" | rule file fetched via gh code search |
| https://github.com/berkcangumusisik/forge-flow-ai/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No em dash" | rule file fetched via gh code search |
| https://github.com/thaitop/tamaclaude/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "no em dash" | rule file fetched via gh code search |
| https://github.com/ssheleg/super-ux/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No humor, exclamation marks or emoji" | rule file fetched via gh code search |
| https://github.com/bjarneo/ku/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No emojis, no em dash" | rule file fetched via gh code search |
| https://github.com/k1LoW/vo/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "avoid em dash" | rule file fetched via gh code search |
| https://github.com/jpasholk/jpshlk-blog/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never use em dash" | rule file fetched via gh code search |
| https://github.com/cj-vana/falsegreen/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No em dash or en dash in code, docs or output. No emoji" | rule file fetched via gh code search |
| https://github.com/ellehelvig/hr-ai-transformation-playbook/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No em dash" | rule file fetched via gh code search |
| https://github.com/timothyrusso/expo-kit-template/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No em dash" | rule file fetched via gh code search |
| https://github.com/Petatron/hydra-infra/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No AI attribution in git history.** No 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/wiebe-vandendriessche/bikehound/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never use em dash" | rule file fetched via gh code search |
| https://github.com/ke4ahr/dot_claude/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No emoji" | rule file fetched via gh code search |
| https://github.com/Minapak/swift-quantum-core/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "no em dash" | rule file fetched via gh code search |
| https://github.com/wiebe-vandendriessche/reovault/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never use em dash" | rule file fetched via gh code search |
| https://github.com/bnarasimha21/my-articles/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No em dash" | rule file fetched via gh code search |
| https://github.com/mandloideep/reclaim/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never use the em dash" | rule file fetched via gh code search |
| https://github.com/nardev/sniper.alley/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never use the em dash" | rule file fetched via gh code search |
| https://github.com/PLC-lang/rusty/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Do not use em dash" | rule file fetched via gh code search |
| https://github.com/taishikato/lorelei/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "never the em dash" | rule file fetched via gh code search |
| https://github.com/mguttmann/the-real-bitwarden-mcp/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No long dashes:** never write the em dash" | rule file fetched via gh code search |
| https://github.com/schuettc/cdk-github-microvm-runners/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "rejects a role 'description' containing an em dash" | rule file fetched via gh code search |
| https://github.com/TahirRiaz/SQLFlow/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Do not add "Co-Authored-By: Claude ..." trailers, "Generated with" | rule file fetched via gh code search |
| https://github.com/justinlindh/digits/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No em dash" | rule file fetched via gh code search |
| https://github.com/chartist-js/chartist/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No AI attribution in commits, pull requests or GitHub issues: no 'Co-A" | rule file fetched via gh code search |
| https://github.com/introlab/rtabmap_ros/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "no AI attribution" | rule file fetched via gh code search |
| https://github.com/BankrBot/skills/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No AI attribution" | rule file fetched via gh code search |
| https://github.com/kzahel/web-server-chrome/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/codse/animata/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "no-reply email address, and the "Generated with" | rule file fetched via gh code search |
| https://github.com/gensecaihq/Shai-Hulud-2.0-Detector/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Do not add 'Co-Authored-By: Claude ...', 'Generated with Claude Code'," | rule file fetched via gh code search |
| https://github.com/askalf/dario/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Do not append 'Co-authored-by: Claude' or 'Generated with" | rule file fetched via gh code search |
| https://github.com/siriwatknp/mui-treasury/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "DO NOT add co-authors, "Generated with Claude Code" signatures, or emo" | rule file fetched via gh code search |
| https://github.com/pipecat-ai/gradient-bang/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Do not include a test plan, "Generated with" | rule file fetched via gh code search |
| https://github.com/wallneradam/esorm/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never add 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/Higangssh/homebutler/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never add 'Co-Authored-By: Claude', 'Generated with" | rule file fetched via gh code search |
| https://github.com/agnt-gg/agnt/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "NO** Claude attribution ('Co-Authored-By: Claude' or 'Generated with" | rule file fetched via gh code search |
| https://github.com/epiforecasts/EpiNow2/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Don't include "Generated with" | rule file fetched via gh code search |
| https://github.com/meshtastic/design/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Don't add 'Co-Authored-By: Claude' or "Generated with" | rule file fetched via gh code search |
| https://github.com/adamoberley/HABirdDashboard/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Do not add 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/ansari-project/ansari-backend/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Do not include "Generated with Claude Code" or "Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/aouicher/graphmind/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/tjjh89017/ezio/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "no emoji" | rule file fetched via gh code search |
| https://github.com/flipbit03/terminal-use/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Do NOT include 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/epiforecasts/socialmixr/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Do not include "Generated with" | rule file fetched via gh code search |
| https://github.com/torrfura/svelte-crumbs/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "no 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/mqtt-viewer/mqtt-viewer/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "no em dash" | rule file fetched via gh code search |
| https://github.com/kwami-labs/kwami/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "NO co-author trailers and NO agent attribution in commits (no "Co-Auth" | rule file fetched via gh code search |
| https://github.com/Squid-Proxy-Lovers/ccp/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never add 'Co-Authored-By' trailers, "Generated with" | rule file fetched via gh code search |
| https://github.com/semos-labs/attyx/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never add "Generated with" | rule file fetched via gh code search |
| https://github.com/yuri-maxiutenko/MediaDownloader/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "never add a 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/ahtavarasmus/lightfriend/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Do NOT add "Generated with Claude Code" or Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/LGLabGreg/react-qr-code/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Do not add Claude attribution to pull request descriptions: no "🤖 Gene" | rule file fetched via gh code search |
| https://github.com/josh45-source/glyph/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never add attribution of any kind: no Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/fand/egui-reactor/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never add a Claude signature, 'Co-Authored-By: Claude ...', 'Generated" | rule file fetched via gh code search |
| https://github.com/Metaworkers-ai/governedmemory/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Do not add any Claude/AI attribution to commits. No "🤖 Generated with" | rule file fetched via gh code search |
| https://github.com/wbfoss/domainintel/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Do not add AI attribution to commits.** No 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/inada-s/gdxsv/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Do not include auto-generated credit lines (e.g. "Generated with" | rule file fetched via gh code search |
| https://github.com/tmac1973/llama-toolchest/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never add AI attribution to commits: no 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/klask-dev/klask-dev/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "NEVER** add "Generated with" | rule file fetched via gh code search |
| https://github.com/twinbolt-ab/stuga/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No "Co-Authored-By: Claude" or "Generated with" | rule file fetched via gh code search |
| https://github.com/mattias800/prosper/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Do NOT add "Generated with Claude Code" attribution lines** (the 🤖 bad" | rule file fetched via gh code search |
| https://github.com/wagoebv/wagoe/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "no attribution: no "🤖 Generated with" | rule file fetched via gh code search |
| https://github.com/turing-db/turingdb/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "no headers, no bullets, no checklists, no "Generated with" | rule file fetched via gh code search |
| https://github.com/redis-developer/sql-redis/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Do not add 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/Power-Digital-Media/powerdigitalmedia.org/blob/HEAD/.cursorrules |  | 2026-11-27 | used | bans AI habit: "Banned Phrases**: Never use: 'delve" | rule file fetched via gh code search |
| https://github.com/RamanaGR/career-compass-mcp/blob/HEAD/.cursorrules |  | 2026-11-27 | used | bans AI habit: "Never use banned cliches: 'delve" | rule file fetched via gh code search |
| https://github.com/jrmoyler/Collective-ai-inc-vault/blob/HEAD/.cursorrules |  | 2026-11-27 | used | bans AI habit: "Banned words: delve" | rule file fetched via gh code search |
| https://github.com/akioxz/Salo/blob/HEAD/.cursorrules |  | 2026-11-27 | used | bans AI habit: "Avoid em dash" | rule file fetched via gh code search |
| https://github.com/AI-Riksarkivet/ra-hcp/blob/HEAD/prek.toml |  | 2026-11-27 | used | bans AI habit: "Reject Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/codelisperer/ouranos/blob/HEAD/cons/src/conform.lisp |  | 2026-11-27 | used | bans AI habit: "Never add a 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/VATUSA/OIS/blob/HEAD/bin/lib/attribution-gate.test.sh |  | 2026-11-27 | used | bans AI habit: "no method" 'gh api repos/VATUSA/OIS/issues/5/comments -fbody="Co-Autho" | rule file fetched via gh code search |
| https://github.com/Vainnor/tessera/blob/HEAD/scripts/lib/attribution-gate.test.sh |  | 2026-11-27 | used | bans AI habit: "no method" 'gh api repos/Vainnor/tessera/issues/5/comments -fbody="Co-" | rule file fetched via gh code search |
| https://github.com/thequantumfalcon/causal-continuity-engine/blob/HEAD/tests/test_attribution_controls.py |  | 2026-11-27 | used | bans AI habit: "no-ai-attribution" | rule file fetched via gh code search |
| https://github.com/uw-share-lab/openproceedings/blob/HEAD/.claude/hooks/tests/test-openproceedings-gates.sh |  | 2026-11-27 | used | bans AI habit: "no-ai-attribution" | rule file fetched via gh code search |
| https://github.com/silkfire/Pastel/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never** add a 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/YosemiteCrew/Yosemite-Crew/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never add 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/aadsm/jschardet/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never include a Claude Code session URL in a commit message. Always in" | rule file fetched via gh code search |
| https://github.com/ppXD/Wisp/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never** add an AI / 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/jub0t/Mechon/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never add a 'Co-Authored-By' Claude line or any AI attribution" | rule file fetched via gh code search |
| https://github.com/marcpope/borgbackupserver/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "NEVER** add 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/benwbrum/fromthepage/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Co-Authored-By:' trailer for the AI model; never" | rule file fetched via gh code search |
| https://github.com/chainloop-dev/chainloop/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "NEVER add co-authored-by" | rule file fetched via gh code search |
| https://github.com/gocronx-team/gocron/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Do not add 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/allnash/d3-floorplans/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never add a 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/mezmo/aura/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No AI co-authorship**: Never add 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/nklisch/claude-code-modes/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never add Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/theimpossibleastronaut/rmw/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "no preface (the 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/MuhammadUsmanGM/claude-code-best-practices/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "no emoji" | rule file fetched via gh code search |
| https://github.com/Lessify/localess/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No AI attribution in commits:** Never add 'Co-Authored-By:' trailers (" | rule file fetched via gh code search |
| https://github.com/Gamote/lottie-react/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No em-dash" | rule file fetched via gh code search |
| https://github.com/MarcoPorcellato/matryca-plumber/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "no "Generated with" | rule file fetched via gh code search |
| https://github.com/ilyas-hallak/romm-ios-app/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never mention AI, Claude, or the tooling used. No 'Co-Authored-By' tra" | rule file fetched via gh code search |
| https://github.com/luongnv89/music-cli/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never add 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/arloliu/go-secs/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never add 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/centralnicgroup-opensource/rtldev-middleware-idna-uts46/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never append a 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/farukkamcici/mectrics/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never add Claude (or any AI agent) as a commit contributor.** No 'Co-A" | rule file fetched via gh code search |
| https://github.com/dhwani-ris/frappe-mobile-sdk/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/roberto-mello/lavra/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "NEVER add Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/precious112/caret-desktop/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never include "Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/compucorp/uk.co.compucorp.membershipextras/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "DO NOT add 'Co-Authored-By: Claude' or any AI attribution" | rule file fetched via gh code search |
| https://github.com/tjdrhs90/flutter-flame-harness/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never add AI-authorship trailers** ,  no 'Co-Authored-By', no "Generate" | rule file fetched via gh code search |
| https://github.com/alamenai/terrae/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Do not add 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/mksglu/seclawai/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "NEVER add 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/postalsys/imapflow/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never use emoji" | rule file fetched via gh code search |
| https://github.com/icsharpcode/Stampeded/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never add 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/dennisklappe/mattermore/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never add Claude co-author trailers or attribution to commits or PRs. " | rule file fetched via gh code search |
| https://github.com/0xc3u/Plugin.Maui.Health/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Co-Authored-By' trailer; commit only when asked, and never" | rule file fetched via gh code search |
| https://github.com/Sir-MmD/dataproxy/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No em-dash" | rule file fetched via gh code search |
| https://github.com/jano-editor/jano/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "no "Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/agent-sh/agentsys/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "no emoji" | rule file fetched via gh code search |
| https://github.com/tieubao/til/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "No em dashes**: never use ', ' (em dash" | rule file fetched via gh code search |
| https://github.com/massimodeluisa/recursive-decomposition-skill/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "No em dash" | rule file fetched via gh code search |
| https://github.com/Ivy-Interactive/Ivy-Framework/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "Never use the em dash" | rule file fetched via gh code search |
| https://github.com/WillZ5/DIT-Pro/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "Do not use emoji" | rule file fetched via gh code search |
| https://github.com/zqkra/erst/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "Never use the em dash" | rule file fetched via gh code search |
| https://github.com/exmergo/skill-no-em-dashes/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "no em dash" | rule file fetched via gh code search |
| https://github.com/crystian/skill-map/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "No em dash" | rule file fetched via gh code search |
| https://github.com/goosewin/blog/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "No em dashes.** The em dash" | rule file fetched via gh code search |
| https://github.com/orangecoding/pm2-hawkeye/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "Never use an em dash" | rule file fetched via gh code search |
| https://github.com/finos/opengris-scaler/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "no agent 'Co-authored-by" | rule file fetched via gh code search |
| https://github.com/pockethost/pockethost/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "no em dash" | rule file fetched via gh code search |
| https://github.com/hiinguyen/AI-orgs/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "Never use the em dash" | rule file fetched via gh code search |
| https://github.com/oleg-koval/drop-em-dash-eslint-rule/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "forbidding Unicode em dash" | rule file fetched via gh code search |
| https://github.com/nodemode-dev/formmorpheus/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "No emoji and no em dash" | rule file fetched via gh code search |
| https://github.com/yurimutti/yurimutti.com/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "No em dash" | rule file fetched via gh code search |
| https://github.com/Zulwatha/vardiya/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "Never use the em dash" | rule file fetched via gh code search |
| https://github.com/angelolibero/liquid-lens/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "Never use the Unicode em dash" | rule file fetched via gh code search |
| https://github.com/william-keller/remotedevsbr/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "Do not use the em dash" | rule file fetched via gh code search |
| https://github.com/lucrazy-fn/Komicove/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "Never use the Unicode U+2014 character (em dash" | rule file fetched via gh code search |
| https://github.com/mateusdcc/pattern-intelligence-mcp/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "Never use the em dash" | rule file fetched via gh code search |
| https://github.com/ralis-ai/weir/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "Never use the em dash" | rule file fetched via gh code search |
| https://github.com/roqueribeiro/aidlc-harness/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "No em dash" | rule file fetched via gh code search |
| https://github.com/awaylands/awaylands.com/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "Never use an em dash" | rule file fetched via gh code search |
| https://github.com/sergebulaev/instagram-skills/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "No em dashes anywhere in 'description:' fields.** Em dash" | rule file fetched via gh code search |
| https://github.com/dukeblue1994-glitch/chronicle/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "Never use the em dash" | rule file fetched via gh code search |
| https://github.com/tabmadi/go-oapi-sqlc-example/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "no emoji, no em dash" | rule file fetched via gh code search |
| https://github.com/Sagargupta16/agent-brain/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "Never write an em dash or en dash; use '--' or '-'. No emoji" | rule file fetched via gh code search |
| https://github.com/Akashhheyy/thermal_stimulation_model/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "Never use the em dash" | rule file fetched via gh code search |
| https://github.com/kymrapro-del/Keydler/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "Never use an em dash" | rule file fetched via gh code search |
| https://github.com/dmf-mxl/mxl/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "no emoji" | rule file fetched via gh code search |
| https://github.com/gershwin-desktop/gershwin-eau-theme/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "never an em dash" | rule file fetched via gh code search |
| https://github.com/pablodiazjorge/rea-lab/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "no em dash" | rule file fetched via gh code search |
| https://github.com/verbatra/verbatra/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "no 'any', English only, no emoji, never the em dash" | rule file fetched via gh code search |
| https://github.com/JLAcostaEC/fluentui-svelte/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "Never use the connector "so" or the em dash" | rule file fetched via gh code search |
| https://github.com/niftymonkey/pickai/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "Never use an em dash" | rule file fetched via gh code search |
| https://github.com/mblode/taste-lint/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "No em dash" | rule file fetched via gh code search |
| https://github.com/fuzzylabs/sre-agent/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "No em dash" | rule file fetched via gh code search |
| https://github.com/NicolasMugnier/nicolasmugnier.github.io/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "Never Unicode em dash" | rule file fetched via gh code search |
| https://github.com/leszkolukasz/portfolio/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "Do not use ,  (em dash" | rule file fetched via gh code search |
| https://github.com/nikhilpravinpise/Portfolio/blob/HEAD/AGENTS.md |  | 2026-11-27 | used | bans AI habit: "No em dash" | rule file fetched via gh code search |
| https://github.com/levy-street/world-of-claudecraft/blob/HEAD/src/ui/hud/loot_explorer/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "never spawn lists; 'delve" | rule file fetched via gh code search |
| https://github.com/levy-street/world-of-claudecraft/blob/HEAD/src/styles/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "no-em-dash" | rule file fetched via gh code search |
| https://github.com/WeaveMindAI/weft/blob/HEAD/tangle/claude-code/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No em dashes anywhere. No emoji" | rule file fetched via gh code search |
| https://github.com/astashov/liftosaur/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Do NOT add "Co-Authored-By: Claude ..." (or any other AI attribution" | rule file fetched via gh code search |
| https://github.com/aakashg/pm-claude-code-setup/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Banned words: delve" | rule file fetched via gh code search |
| https://github.com/realrossmanngroup/no_ai_slop_writing_rules/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No emdash" | rule file fetched via gh code search |
| https://github.com/ivangfalco/ads-skills/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No "delve" | rule file fetched via gh code search |
| https://github.com/theexperiencecompany/gaia/blob/HEAD/apps/api/app/agents/prompts/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Never write em dash" | rule file fetched via gh code search |
| https://github.com/leanEthereum/leanSpec/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No em-dashes for subphrases.** Never use em-dash" | rule file fetched via gh code search |
| https://github.com/SnowBankSDK/foundationdb-dotnet-client/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "no double negatives; no trailing "-ing" pile-ups. Banned everywhere: e" | rule file fetched via gh code search |
| https://github.com/ScaleBrick/founder-marketing-skills/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No em dash" | rule file fetched via gh code search |
| https://github.com/lackovic/notes/blob/HEAD/Claude/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "NEVER USES EM DASH" | rule file fetched via gh code search |
| https://github.com/jbarbier/CLAUDE.md/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No em dashes. No AI vocabulary (delve" | rule file fetched via gh code search |
| https://github.com/sumit-ai-ml/claude-md-starter/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No em-dash" | rule file fetched via gh code search |
| https://github.com/Nyrok/flompt/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No em dash" | rule file fetched via gh code search |
| https://github.com/TheDecipherist/claude-code-mastery-project-starter-kit/blob/HEAD/global-claude-md/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No Em Dash" | rule file fetched via gh code search |
| https://github.com/Fenyn/Gamestorming/blob/HEAD/delve/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "no-incremental': 0 errors, 0 delve" | rule file fetched via gh code search |
| https://github.com/anzellai/sky/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Do not use em-dashes, en-dashes, semicolons, or emoji" | rule file fetched via gh code search |
| https://github.com/Hainrixz/claude-webkit/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "no AI vocabulary: delve" | rule file fetched via gh code search |
| https://github.com/LV-262/cmmc-advisor/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "no em dashes, no slop words (delve" | rule file fetched via gh code search |
| https://github.com/bytestrix/InfraCanvas/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No 'Co-Authored-By" | rule file fetched via gh code search |
| https://github.com/andrewvaughan/agent-council/blob/HEAD/.claude/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "no em dashes, no AI-slop vocabulary (delve" | rule file fetched via gh code search |
| https://github.com/real-simple-labs/parker-brain/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No em dashes. No emoji" | rule file fetched via gh code search |
| https://github.com/stellarfeline/delvewright/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "No mining/leveling loops or base building in delve" | rule file fetched via gh code search |
| https://github.com/noelceta/content-engine/blob/HEAD/CLAUDE.md |  | 2026-11-27 | used | bans AI habit: "Banned: em dashes, "delve" | rule file fetched via gh code search |
| https://github.com/sgaabdu4/claude-code-tips/blob/HEAD/CLAUDE.md.example |  | 2026-11-27 | used | bans AI habit: "No puffery (robust/seamless/leverage/delve" | rule file fetched via gh code search |
| https://github.com/ssamba1/untell/blob/main/untell/references/ai-tells.md |  | 2026-11-27 | used | user's primary source: 20 highest-signal tells, banned vocab, phrases, transitions, honesty note | cloned, read in full |
| https://github.com/ssamba1/untell/blob/main/untell/scripts/tells.py |  | 2026-11-27 | used | 20 regex categories with measured per-category precision on HC3, RAID, MAGE | cloned, regex and docstrings read |
| https://github.com/ssamba1/untell/blob/main/docs/humanizer-census.md |  | 2026-11-27 | used | prior census: 1287 repos found, 435 read; 184 of 435 are prompt guides | cloned, read in full |
| https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing |  | 2026-11-27 | used | primary catalog; edit-summary section maps to commit messages; em dash now listed as historical | scraped live page, sections read |
| https://gist.github.com/ossa-ma/f3baa9d25154c33095e22272c631f5a1 |  | 2026-11-27 | used | tropes.fyi list: headings incl. magic adverbs, bold-first bullets, unicode decoration | fetched via gh api |
| https://github.com/qemu/qemu/blob/master/scripts/checkpatch.pl |  | 2026-11-27 | used | lines 1880-1890: regex rejecting AI trailers (robot emoji, Assisted-by, Co-authored-by with model names) | raw file fetched, lines read |
| https://github.com/torvalds/linux/blob/master/Documentation/process/coding-assistants.rst |  | 2026-11-27 | used | AI agents must not add Signed-off-by; no Assisted-by text found in current master | raw file fetched, grepped |
| https://github.com/django/django |  | 2026-11-27 | used | human baseline: 31256 commit messages before 2022-11-30, plus 1555 since 2025-06-01 | commit history cloned (tree:0) |
| https://github.com/curl/curl |  | 2026-11-27 | used | human baseline: 29485 commit messages before 2022-11-30 | commit history cloned (tree:0) |
| https://github.com/rust-lang/cargo |  | 2026-11-27 | used | human baseline: 13525 commit messages before 2022-11-30 | commit history cloned (tree:0) |
| https://github.com/search?q=noreply%40anthropic.com&type=commits |  | 2026-11-27 | used | AI sample: 200 commits from 75 repos carrying an Anthropic noreply trailer | search API, 2 pages |
| https://github.com/AhmadHassan-BTed/Turnitout-Humanizer | 12704 | 2026-11-27 | related | README names: delve_vocab, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/Jakeschincariol/linkedin-agent-skill | 4033 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, curly_quotes, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/theclaymethod/unslop | 1248 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, sycophancy, bold_label_bullets, filler_signposting | README fetched via gh api, keyword-scanned |
| https://github.com/Dodaios/ste80-humanizer | 1166 | 2026-11-27 | related | README names: rule_of_three, negative_parallelism, sycophancy, filler_signposting, copula_avoidance, chatbot_artifacts | README fetched via gh api, keyword-scanned |
| https://github.com/felipebasurto/unslop-ui | 937 | 2026-11-27 | related | README names: rule_of_three, bold_label_bullets, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/realrossmanngroup/no_ai_slop_writing_rules | 721 | 2026-11-27 | related | README names: negative_parallelism, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/harshaneel/humanize | 650 | 2026-11-27 | related | README names: delve_vocab, sycophancy, copula_avoidance, promotional, chatbot_artifacts, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/jalaalrd/anti-ai-slop-writing | 629 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, filler_signposting, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/JensHeitmann/humanizer-stack | 387 | 2026-11-27 | related | README names: rule_of_three, negative_parallelism, vague_attribution, promotional, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/Aboudjem/humanizer-skill | 330 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, sycophancy, promotional, chatbot_artifacts, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/lynote-ai/humanize-text-skill | 246 | 2026-11-27 | related | README names: delve_vocab, copula_avoidance | README fetched via gh api, keyword-scanned |
| https://github.com/rudra496/StealthHumanizer | 238 | 2026-11-27 | related | README names: delve_vocab, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/MohamedAbdallah-14/unslop | 201 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, sycophancy, filler_signposting, copula_avoidance | README fetched via gh api, keyword-scanned |
| https://github.com/wanshuiyin/Anti-Autoresearch | 182 | 2026-11-27 | related | README names: negative_parallelism, chatbot_artifacts, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/manavmishra/ZeroSlop | 181 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, vague_attribution, promotional | README fetched via gh api, keyword-scanned |
| https://github.com/eric-tramel/slop-guard | 172 | 2026-11-27 | related | README names: copula_avoidance, vague_attribution, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/udaysharmadev/Not-Ai | 165 | 2026-11-27 | related | README names: delve_vocab, participial, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/nateherkai/human-speak | 152 | 2026-11-27 | related | README names: negative_parallelism, participial, promotional, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/pablocaeg/sloptotal | 150 | 2026-11-27 | related | README names: delve_vocab, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/phuryn/work-humanizer | 140 | 2026-11-27 | related | README names: negative_parallelism, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/weijt606/anti-vibe-writing | 137 | 2026-11-27 | related | README names: negative_parallelism, filler_signposting, copula_avoidance, false_range, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/brandonwise/humanizer | 133 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, sycophancy, bold_label_bullets, copula_avoidance | README fetched via gh api, keyword-scanned |
| https://github.com/Jakeschincariol/x-agent-skill | 118 | 2026-11-27 | related | README names: negative_parallelism, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/yanstd888/humanizer-lint | 117 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, bold_label_bullets, participial, chatbot_artifacts | README fetched via gh api, keyword-scanned |
| https://github.com/ehmo/slopkit | 116 | 2026-11-27 | related | README names: sycophancy, chatbot_artifacts | README fetched via gh api, keyword-scanned |
| https://github.com/FeedHive/ai-slop-detector | 113 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, sycophancy, bold_label_bullets, filler_signposting | README fetched via gh api, keyword-scanned |
| https://github.com/LeonardNJU/code-humanizer | 110 | 2026-11-27 | related | README names: negative_parallelism, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/misbahsy/anti-ai-slop | 109 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, sycophancy, copula_avoidance, vague_attribution, promotional | README fetched via gh api, keyword-scanned |
| https://github.com/Hainrixz/humanizalo | 105 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, sycophancy, filler_signposting, copula_avoidance | README fetched via gh api, keyword-scanned |
| https://github.com/ksanyok/TextHumanize | 101 | 2026-11-27 | related | README names: participial, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/distil-labs/distil-ai-slop-detector | 96 | 2026-11-27 | related | README names: delve_vocab, filler_signposting | README fetched via gh api, keyword-scanned |
| https://github.com/Gesso-Build/skills | 95 | 2026-11-27 | related | README names: negative_parallelism, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/asavvin-pixel/unslop | 93 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, bold_label_bullets, filler_signposting, copula_avoidance | README fetched via gh api, keyword-scanned |
| https://github.com/leeandev/stop-slop-ko | 86 | 2026-11-27 | related | README names: negative_parallelism, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/lguz/humanize-writing-skill | 71 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/AgriciDaniel/anti-slop | 71 | 2026-11-27 | related | README names: delve_vocab, vague_attribution, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/ilien-dev/quiron | 69 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/forjd/better-writing | 64 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, filler_signposting, vague_attribution, promotional, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/SHADOWPR0/beautiful_prose | 61 | 2026-11-27 | related | README names: filler_signposting, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/retextjs/retext-smartypants | 60 | 2026-11-27 | related | README names: curly_quotes, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/ormeilu/avoid-ai-writing-russian | 53 | 2026-11-27 | related | README names: delve_vocab, title_case_headings, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/thevseprod/humanizer-ru | 49 | 2026-11-27 | related | README names: rule_of_three, filler_signposting, chatbot_artifacts, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/gabelul/slopbuster | 48 | 2026-11-27 | related | README names: delve_vocab, sycophancy, filler_signposting, copula_avoidance, vague_attribution, promotional | README fetched via gh api, keyword-scanned |
| https://github.com/glaforge/deslopify | 44 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, bold_label_bullets, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/kdgbalmer/ai-tells | 39 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/febbhav/signs-of-ai-design | 39 | 2026-11-27 | related | README names: negative_parallelism, title_case_headings, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/aplaceforallmystuff/the-antislop | 38 | 2026-11-27 | related | README names: delve_vocab, filler_signposting, promotional, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/lukstei/slop-grader | 37 | 2026-11-27 | related | README names: bold_label_bullets, vague_attribution, promotional | README fetched via gh api, keyword-scanned |
| https://github.com/bjcoombs/ai-native-toolkit | 35 | 2026-11-27 | related | README names: rule_of_three, negative_parallelism, promotional, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/Abdulkader-Safi/AI-Writing-Rules | 33 | 2026-11-27 | related | README names: rule_of_three, negative_parallelism, bold_label_bullets, copula_avoidance, vague_attribution, curly_quotes | README fetched via gh api, keyword-scanned |
| https://github.com/Syntaf/vale-llm-slop | 33 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, sycophancy, chatbot_artifacts, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/woerndl/unsloppify | 31 | 2026-11-27 | related | README names: delve_vocab, bold_label_bullets, copula_avoidance, vague_attribution, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/haidrrrry/humanize-ai-writing | 29 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, copula_avoidance, promotional, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/Avinashricky211/writ | 29 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, bold_label_bullets, promotional, chatbot_artifacts, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/bejek/humanizer-czech | 28 | 2026-11-27 | related | README names: copula_avoidance, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/adamnroman/slop-filter | 27 | 2026-11-27 | related | README names: negative_parallelism, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/yuvrajangadsingh/vibecheck | 27 | 2026-11-27 | related | README names: generated_with_trailer, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/walidboulanouar/anti-ai-slop | 25 | 2026-11-27 | related | README names: delve_vocab, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/shir-danishyar/humanize | 24 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, sycophancy, filler_signposting, participial | README fetched via gh api, keyword-scanned |
| https://github.com/adamdunkels/deslop-text | 23 | 2026-11-27 | related | README names: filler_signposting, curly_quotes, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/badmuriss/unslop | 23 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, sycophancy, bold_label_bullets, copula_avoidance | README fetched via gh api, keyword-scanned |
| https://github.com/itsjwill/humanizer-x | 23 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, sycophancy, bold_label_bullets, copula_avoidance | README fetched via gh api, keyword-scanned |
| https://github.com/DevVettel/turkish-humanizer | 23 | 2026-11-27 | related | README names: delve_vocab, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/ravidsrk/slop-detect | 23 | 2026-11-27 | related | README names: rule_of_three, negative_parallelism, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/crimeacs/ai-tells-validator | 22 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, promotional, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/dwmkerr/editor | 20 | 2026-11-27 | related | README names: filler_signposting, curly_quotes, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/durmazoguzhan/turkish-humanify | 20 | 2026-11-27 | related | README names: copula_avoidance, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/199-biotechnologies/humanise-text-skill | 18 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, filler_signposting, participial, copula_avoidance | README fetched via gh api, keyword-scanned |
| https://github.com/flornkm/slop-detector | 17 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/Byk3y/no-slop | 16 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, copula_avoidance, vague_attribution, promotional | README fetched via gh api, keyword-scanned |
| https://github.com/ibrahim-kukash/thesis-writer | 16 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, copula_avoidance, false_range, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/AIStoryHub/AIStoryHub_LLM_Cliche_Corpus | 16 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, bold_label_bullets, filler_signposting, title_case_headings, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/matteoroversi/anti-ai-rhetoric | 15 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, copula_avoidance, vague_attribution, promotional, curly_quotes | README fetched via gh api, keyword-scanned |
| https://github.com/zhuyansen/awesome-humanizer-skills | 15 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, sycophancy, vague_attribution, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/msdanyg/humanize-pro | 15 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, sycophancy, chatbot_artifacts, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/HugoLopes45/llmstrip | 14 | 2026-11-27 | related | README names: delve_vocab, sycophancy, copula_avoidance | README fetched via gh api, keyword-scanned |
| https://github.com/shreyas-makes/deslopify | 13 | 2026-11-27 | related | README names: promotional, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/johnakande/AI-Humanizer-Skill | 13 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, copula_avoidance, promotional, false_range | README fetched via gh api, keyword-scanned |
| https://github.com/skyzer/deslop-the-copy | 12 | 2026-11-27 | related | README names: delve_vocab, sycophancy, bold_label_bullets, filler_signposting, copula_avoidance, vague_attribution | README fetched via gh api, keyword-scanned |
| https://github.com/WhimseyAI/humanizer-skill | 12 | 2026-11-27 | related | README names: delve_vocab, sycophancy, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/SalvatoreCampagnese/unslop-skill | 12 | 2026-11-27 | related | README names: negative_parallelism, bold_label_bullets, copula_avoidance, vague_attribution, generated_with_trailer, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/nordefors-max/claude-humanizer-svenska | 11 | 2026-11-27 | related | README names: rule_of_three, sycophancy, curly_quotes, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/SalZaki/antislop | 11 | 2026-11-27 | related | README names: copula_avoidance, promotional, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/theserverlessdev/wsc | 10 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, vague_attribution, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/majesticlabs-dev/writing-eval | 10 | 2026-11-27 | related | README names: delve_vocab, bold_label_bullets, promotional, chatbot_artifacts, curly_quotes | README fetched via gh api, keyword-scanned |
| https://github.com/kjmagnan1s/anti-slop | 10 | 2026-11-27 | related | README names: delve_vocab, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/gregorymm/humanize-text | 10 | 2026-11-27 | related | README names: rule_of_three, negative_parallelism, bold_label_bullets, copula_avoidance, promotional, curly_quotes | README fetched via gh api, keyword-scanned |
| https://github.com/naumov-alex/AI-watermark-remover | 10 | 2026-11-27 | related | README names: curly_quotes, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/jere-mie/unslop | 10 | 2026-11-27 | related | README names: curly_quotes, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/aplaceforallmystuff/claude-slop-detector | 9 | 2026-11-27 | related | README names: delve_vocab, filler_signposting | README fetched via gh api, keyword-scanned |
| https://github.com/dripips/plain-prose | 9 | 2026-11-27 | related | README names: rule_of_three, vague_attribution, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/antydizajn/ai-slop-detect | 9 | 2026-11-27 | related | README names: delve_vocab, sycophancy, chatbot_artifacts, curly_quotes, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/hwajongpark/awesome-slop | 9 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, copula_avoidance, vague_attribution, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/scale-venture-partners/riff | 9 | 2026-11-27 | related | README names: rule_of_three, negative_parallelism, bold_label_bullets, filler_signposting, copula_avoidance, promotional | README fetched via gh api, keyword-scanned |
| https://github.com/aaazzam/dslop | 8 | 2026-11-27 | related | README names: negative_parallelism, vague_attribution, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/fayazara/slop-detector | 8 | 2026-11-27 | related | README names: delve_vocab, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/Floka-as/floka-marketplace | 7 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, sycophancy, filler_signposting, copula_avoidance, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/MANNY-G3/guardrail-skills | 7 | 2026-11-27 | related | README names: delve_vocab, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/jxxfdgd/jev-ai-slop-detector | 6 | 2026-11-27 | related | README names: delve_vocab, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/benjaminjackson/sloplint | 6 | 2026-11-27 | related | README names: delve_vocab, filler_signposting, participial, copula_avoidance, promotional, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/akhil-neelam-ai/write-like-a-human | 6 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, promotional, chatbot_artifacts, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/kimhons/humanize | 6 | 2026-11-27 | related | README names: rule_of_three, sycophancy, copula_avoidance, vague_attribution, promotional, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/quionie/claude-content-engine | 5 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, filler_signposting, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/lxgicstudios/humanize-cli | 5 | 2026-11-27 | related | README names: delve_vocab, sycophancy | README fetched via gh api, keyword-scanned |
| https://github.com/dcadolph/slop-chop | 5 | 2026-11-27 | related | README names: negative_parallelism, bold_label_bullets, curly_quotes, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/nakashimatakaya/deslop-ja | 5 | 2026-11-27 | related | README names: delve_vocab, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/Vidwaansinghania/I-Hate-AI-Writing | 5 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, copula_avoidance, vague_attribution, promotional | README fetched via gh api, keyword-scanned |
| https://github.com/williamkho77/claude-humanizer-id | 5 | 2026-11-27 | related | README names: rule_of_three, negative_parallelism, filler_signposting, vague_attribution, promotional, chatbot_artifacts | README fetched via gh api, keyword-scanned |
| https://github.com/SadhvikChirunomula/measured-humanizer | 5 | 2026-11-27 | related | README names: negative_parallelism, promotional, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/baros4294/system_prompt | 5 | 2026-11-27 | related | README names: sycophancy, bold_label_bullets, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/bheijden/slop | 5 | 2026-11-27 | related | README names: rule_of_three, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/hwajongpark/slop-gate | 5 | 2026-11-27 | related | README names: delve_vocab, copula_avoidance, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/wilu222/unpolish-ai-writing | 4 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, filler_signposting, copula_avoidance, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/imMamdouhaboammar/anti-slop-engineering | 4 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, copula_avoidance, promotional, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/HxHippy/DeSlop | 4 | 2026-11-27 | related | README names: delve_vocab, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/kevintsengtw/stop-slop-zh-tw | 4 | 2026-11-27 | related | README names: negative_parallelism, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/jlwin/unslop_ai | 4 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, copula_avoidance, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/pertrai1/ai-writing-detector | 3 | 2026-11-27 | related | README names: negative_parallelism, vague_attribution, promotional, false_range | README fetched via gh api, keyword-scanned |
| https://github.com/JohnCrickett/ai-writing-detector | 3 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, participial, vague_attribution, promotional | README fetched via gh api, keyword-scanned |
| https://github.com/orange2ai/writing-style-guard | 3 | 2026-11-27 | related | README names: negative_parallelism, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/hasr00t/deslop | 3 | 2026-11-27 | related | README names: delve_vocab, vague_attribution, promotional, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/Intern4711/Better_Humanizer | 3 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, bold_label_bullets, copula_avoidance, vague_attribution | README fetched via gh api, keyword-scanned |
| https://github.com/Moh4696/be-human | 3 | 2026-11-27 | related | README names: promotional, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/Ilm-Alan/humanizer | 3 | 2026-11-27 | related | README names: delve_vocab, bold_label_bullets, curly_quotes, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/mandakan/llm-slop-detector | 3 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, sycophancy, filler_signposting, copula_avoidance, promotional | README fetched via gh api, keyword-scanned |
| https://github.com/ganes-j/no-ai-slop | 3 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, filler_signposting, participial, copula_avoidance | README fetched via gh api, keyword-scanned |
| https://github.com/eugeniughelbur/clearmode | 3 | 2026-11-27 | related | README names: delve_vocab, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/cjimesh/unslop | 3 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, sycophancy, filler_signposting, chatbot_artifacts | README fetched via gh api, keyword-scanned |
| https://github.com/ContractorKeith/ai-writing-skill | 3 | 2026-11-27 | related | README names: delve_vocab, copula_avoidance, title_case_headings, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/andyuninvited/write-like-a-human | 3 | 2026-11-27 | related | README names: delve_vocab, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/simplifiers/ai-slop-checker | 3 | 2026-11-27 | related | README names: negative_parallelism, vague_attribution, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/ETOART/antislop-ru | 2 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism | README fetched via gh api, keyword-scanned |
| https://github.com/didrod205/is-this-ai-slop | 2 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, sycophancy, filler_signposting, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/IamHarrie-Labs/humanizer-skill | 2 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, bold_label_bullets, copula_avoidance, vague_attribution | README fetched via gh api, keyword-scanned |
| https://github.com/F-DK/humanizer-lite | 2 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, sycophancy, bold_label_bullets, filler_signposting | README fetched via gh api, keyword-scanned |
| https://github.com/DefiTanjiro/ai-slop-detector | 2 | 2026-11-27 | related | README names: negative_parallelism, chatbot_artifacts | README fetched via gh api, keyword-scanned |
| https://github.com/jared-the-automator/d-slop | 2 | 2026-11-27 | related | README names: delve_vocab, filler_signposting | README fetched via gh api, keyword-scanned |
| https://github.com/kcgdz/sloplint | 2 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, sycophancy, bold_label_bullets, filler_signposting, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/lowiepahlke/sloplint | 2 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, bold_label_bullets, vague_attribution, promotional, chatbot_artifacts | README fetched via gh api, keyword-scanned |
| https://github.com/neftgazbur-prog/write-like-a-human | 2 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, filler_signposting, copula_avoidance, title_case_headings, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/Habari2026/ai-writing-detector | 1 | 2026-11-27 | related | README names: rule_of_three, negative_parallelism, promotional, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/israelsaba/ai-writing-detector-skill | 1 | 2026-11-27 | related | README names: rule_of_three, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/spencerjireh/jirehs-ai-writing-detector | 1 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, vague_attribution, promotional | README fetched via gh api, keyword-scanned |
| https://github.com/zwx668/avoid-ai-writing | 1 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, copula_avoidance, vague_attribution, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/GanQiao1990/avoid-ai-writing | 1 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, sycophancy, bold_label_bullets, filler_signposting, copula_avoidance | README fetched via gh api, keyword-scanned |
| https://github.com/actions-marketplace-validations/conorbronsdon_avoid-ai-writing | 1 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, sycophancy, bold_label_bullets, filler_signposting, copula_avoidance | README fetched via gh api, keyword-scanned |
| https://github.com/karem505/arabic-humanizer | 1 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, chatbot_artifacts, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/Hessevalentino/humanizer-AI-writing | 1 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, sycophancy, participial, copula_avoidance, vague_attribution | README fetched via gh api, keyword-scanned |
| https://github.com/vaporwavie/deslop | 1 | 2026-11-27 | related | README names: signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/ChrisThoma/de-ai-text | 1 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, promotional, curly_quotes, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/ausrine-labs/anti-slop-kit | 1 | 2026-11-27 | related | README names: delve_vocab, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/customerimpact/ai-slop-killer | 1 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, copula_avoidance, vague_attribution, chatbot_artifacts, title_case_headings | README fetched via gh api, keyword-scanned |
| https://github.com/hamidkkhan/write-like-human | 1 | 2026-11-27 | related | README names: delve_vocab, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/michalporat972/wordify-content-enhancer | 1 | 2026-11-27 | related | README names: delve_vocab, sycophancy, copula_avoidance, vague_attribution, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/DonMischo/vale-multilingual-packages | 1 | 2026-11-27 | related | README names: vague_attribution, generated_with_trailer | README fetched via gh api, keyword-scanned |
| https://github.com/HarperZ9/articulate | 1 | 2026-11-27 | related | README names: negative_parallelism, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/N0tMaggi/no-ai-coauthor-hooks | 1 | 2026-11-27 | related | README names: chatbot_artifacts, generated_with_trailer | README fetched via gh api, keyword-scanned |
| https://github.com/clomp42/llm-cliche-hall-of-shame | 1 | 2026-11-27 | related | README names: delve_vocab, sycophancy | README fetched via gh api, keyword-scanned |
| https://github.com/gladstomych/claude-guardrails | 1 | 2026-11-27 | related | README names: generated_with_trailer, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/kmmbvnr/nabokov | 1 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, sycophancy, vague_attribution, promotional, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/sajarin/support-lint | 1 | 2026-11-27 | related | README names: negative_parallelism, sycophancy, chatbot_artifacts, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/taner-dogan/slopguard | 1 | 2026-11-27 | related | README names: rule_of_three, sycophancy, chatbot_artifacts, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/kinggongzilla/slop-speak | 0 | 2026-11-27 | related | README names: negative_parallelism, sycophancy, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/FyefoxxM/aiism-detector | 0 | 2026-11-27 | related | README names: delve_vocab, filler_signposting, participial, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/pattonwebz/de-ai-voice | 0 | 2026-11-27 | related | README names: rule_of_three, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/clements23/ai-slop-library | 0 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, sycophancy, vague_attribution, promotional | README fetched via gh api, keyword-scanned |
| https://github.com/kirit93/data-designer-slop-guard | 0 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, bold_label_bullets, filler_signposting, vague_attribution, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/Socialpranker/humanizer-ru-skill | 0 | 2026-11-27 | related | README names: negative_parallelism, vague_attribution, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/DrWhite1234/AI-Writing-Detector | 0 | 2026-11-27 | related | README names: delve_vocab, copula_avoidance | README fetched via gh api, keyword-scanned |
| https://github.com/sudabg/ai-writing-detector | 0 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, sycophancy, copula_avoidance, vague_attribution | README fetched via gh api, keyword-scanned |
| https://github.com/ChiefStarKid/ai-writing-detector | 0 | 2026-11-27 | related | README names: negative_parallelism, bold_label_bullets, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/2024866732/manusiawi | 0 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, sycophancy, bold_label_bullets, vague_attribution, promotional | README fetched via gh api, keyword-scanned |
| https://github.com/borek707/antislop | 0 | 2026-11-27 | related | README names: copula_avoidance, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/galmindaugas/antislop | 0 | 2026-11-27 | related | README names: sycophancy, copula_avoidance, chatbot_artifacts | README fetched via gh api, keyword-scanned |
| https://github.com/MrJeffAgency/avoid-ai-writing | 0 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, sycophancy, bold_label_bullets, filler_signposting, copula_avoidance | README fetched via gh api, keyword-scanned |
| https://github.com/Cat-tj/avoid-ai-writing | 0 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, sycophancy, bold_label_bullets, filler_signposting | README fetched via gh api, keyword-scanned |
| https://github.com/LazyBuild/avoid-ai-writing | 0 | 2026-11-27 | related | README names: delve_vocab, copula_avoidance, vague_attribution, promotional, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/saurav-codes/avoid-ai-writing | 0 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, sycophancy, bold_label_bullets, filler_signposting, copula_avoidance | README fetched via gh api, keyword-scanned |
| https://github.com/davidcogan/avoid-ai-writing | 0 | 2026-11-27 | related | README names: delve_vocab, sycophancy, copula_avoidance, vague_attribution | README fetched via gh api, keyword-scanned |
| https://github.com/mazurenkos69-beep/avoid-ai-writing | 0 | 2026-11-27 | related | README names: negative_parallelism, sycophancy, bold_label_bullets, filler_signposting, copula_avoidance, vague_attribution | README fetched via gh api, keyword-scanned |
| https://github.com/3pointross/avoid-ai-writing | 0 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/hypernewbie/avoid-human-writing | 0 | 2026-11-27 | related | README names: rule_of_three, sycophancy, filler_signposting, copula_avoidance, chatbot_artifacts, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/craigmccart/avoid-ai-tells | 0 | 2026-11-27 | related | README names: rule_of_three, negative_parallelism, promotional, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/Muntasir-11/ahw-avoid-ai-tells | 0 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, bold_label_bullets, chatbot_artifacts, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/ravsau/awesome-ai-slop-removal | 0 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, vague_attribution, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/guoziyu415/slop-check | 0 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, sycophancy, filler_signposting, chatbot_artifacts, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/victornasar/colloquialify | 0 | 2026-11-27 | related | README names: vague_attribution, promotional, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/edmundmiller/vale-llm-cliches | 0 | 2026-11-27 | related | README names: negative_parallelism, promotional, chatbot_artifacts, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/johnsaigle/sloppy-syntax | 0 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, filler_signposting, copula_avoidance, vague_attribution | README fetched via gh api, keyword-scanned |
| https://github.com/jah2488/cliche | 0 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/maxsancheez/humanizer-skill | 0 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, filler_signposting, vague_attribution, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/gavrilovdm/humanizer | 0 | 2026-11-27 | related | README names: delve_vocab, curly_quotes | README fetched via gh api, keyword-scanned |
| https://github.com/frzxw/humanize | 0 | 2026-11-27 | related | README names: signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/tanchunsiong/humanize-ai-detector | 0 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, sycophancy, copula_avoidance, vague_attribution | README fetched via gh api, keyword-scanned |
| https://github.com/byrodi/humanizer | 0 | 2026-11-27 | related | README names: negative_parallelism, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/SenseiAleksei/humanizer-ru | 0 | 2026-11-27 | related | README names: negative_parallelism, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/jake-jiffi/sound-human | 0 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, copula_avoidance, vague_attribution, chatbot_artifacts | README fetched via gh api, keyword-scanned |
| https://github.com/kashyaparun25/deslop | 0 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, copula_avoidance, vague_attribution, promotional, chatbot_artifacts | README fetched via gh api, keyword-scanned |
| https://github.com/AdityaJainDXB/humanizer | 0 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, bold_label_bullets, copula_avoidance, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/znxltd/scanforai-mcp | 0 | 2026-11-27 | related | README names: curly_quotes, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/Avijit0001/Research-Humanizer- | 0 | 2026-11-27 | related | README names: vague_attribution, promotional, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/ScriptSmith/facund | 0 | 2026-11-27 | related | README names: rule_of_three, negative_parallelism, promotional, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/JFEspanolito/SKILL-signs-of-ai-writing | 0 | 2026-11-27 | related | README names: negative_parallelism, bold_label_bullets, participial, promotional, false_range, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/iamkarp/SlopDetector | 0 | 2026-11-27 | related | README names: delve_vocab, rule_of_three | README fetched via gh api, keyword-scanned |
| https://github.com/TheDarkEyezor/SlopFilter | 0 | 2026-11-27 | related | README names: delve_vocab, chatbot_artifacts, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/Alibi155/SlopFilter | 0 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, bold_label_bullets, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/HerrysYu/SlopFilter | 0 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, sycophancy, chatbot_artifacts, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/midego1/slop-filter-for-x | 0 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, chatbot_artifacts, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/kburrus64-max/draftcheck | 0 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, sycophancy, bold_label_bullets, chatbot_artifacts | README fetched via gh api, keyword-scanned |
| https://github.com/BetterCodeSo/talk-like-a-human | 0 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, filler_signposting, title_case_headings, false_range, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/w21180239/not-a-bot | 0 | 2026-11-27 | related | README names: negative_parallelism, bold_label_bullets, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/yungSNAT/Laconic | 0 | 2026-11-27 | related | README names: rule_of_three, negative_parallelism, sycophancy, bold_label_bullets, chatbot_artifacts, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/swarogan/write-like-human | 0 | 2026-11-27 | related | README names: bold_label_bullets, curly_quotes, signs_of_ai_wiki, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/DeepakGanapathi97/write-like-me | 0 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, bold_label_bullets, copula_avoidance, vague_attribution, promotional | README fetched via gh api, keyword-scanned |
| https://github.com/andyuninvited/its-giving-ai | 0 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/Sokka04/encre | 0 | 2026-11-27 | related | README names: negative_parallelism, bold_label_bullets, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/ojesusmp/voz | 0 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, bold_label_bullets, copula_avoidance, title_case_headings, signs_of_ai_wiki | README fetched via gh api, keyword-scanned |
| https://github.com/Dcode9/deslop | 0 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, participial, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/Mapika/plainly | 0 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, promotional, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/RyanAlberts/ai-slop | 0 | 2026-11-27 | related | README names: filler_signposting, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/alexisbcz/iatomiq-content-repurpose | 0 | 2026-11-27 | related | README names: negative_parallelism, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/alokraj68/craftkit | 0 | 2026-11-27 | related | README names: rule_of_three, false_range | README fetched via gh api, keyword-scanned |
| https://github.com/davidcjw/is-this-ai-slop | 0 | 2026-11-27 | related | README names: rule_of_three, negative_parallelism, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/grades2018/fiction-slop-lint | 0 | 2026-11-27 | related | README names: delve_vocab, negative_parallelism, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/johnmulder/proseprobe | 0 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, promotional, chatbot_artifacts | README fetched via gh api, keyword-scanned |
| https://github.com/juangrukat/sloplint | 0 | 2026-11-27 | related | README names: negative_parallelism, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/ostin-pil/prose-mint-action | 0 | 2026-11-27 | related | README names: negative_parallelism, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/petems/unsloppify | 0 | 2026-11-27 | related | README names: delve_vocab, curly_quotes, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/reidifydesign/house-style-linter | 0 | 2026-11-27 | related | README names: delve_vocab, vague_attribution, curly_quotes, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/robsball/claude-deslop-skill | 0 | 2026-11-27 | related | README names: rule_of_three, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/sajarin/proselint-wasm | 0 | 2026-11-27 | related | README names: vague_attribution, curly_quotes, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/stokaro/unswell-sandbox | 0 | 2026-11-27 | related | README names: bold_label_bullets, chatbot_artifacts, curly_quotes, em_dash_word | README fetched via gh api, keyword-scanned |
| https://github.com/sumioshi/botsmell | 0 | 2026-11-27 | related | README names: delve_vocab, rule_of_three, negative_parallelism, sycophancy, participial, chatbot_artifacts | README fetched via gh api, keyword-scanned |
| https://github.com/bluredengine/blured/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/webarkit/webarkit/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/serhatmercan/JSGuide/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/jv-k/gh-runs/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/TimeLineAnnotator/desktop/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/oisee/open-steamgate/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/gulachek/esmakefile/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/gmadevs/radiopaedia-citation-manager/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/MarketDataApp/documentation/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/jpage4500/AndroidDeviceManager/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/barbaragit/agents-pro-timothywarner/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/benjisimon/elisp/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/jazzyalex/agent-sessions/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/kootstra-rene/enge-js/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/varun29ankuS/shodh-memory/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/PrefectHQ/prefab/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/QuantConnect/Documentation/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/dev-geddy/react-invoice/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/Shamrock-code/Shamrock/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/psweens/V-System/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/carloslimadv/biblioteca-prompts-juridicos/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/lllyys/vreader/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/SimHacker/moollm/blob/HEAD/.cursorrules |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/federicoagustinchillon-creador/coyuntura-macro/blob/HEAD/.cursorrules |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/FarooqProProgrammer/anti-ai-design/blob/HEAD/.cursorrules |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/pssah4/pulse/blob/HEAD/pulse/go.py |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/Flexmark-Intl/maiterm/blob/HEAD/src-tauri/src/commands/deshittify.rs |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/schwichtgit/spec-gates/blob/HEAD/tests/test-hooks.sh |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/SkyAPM/SkyAPM-dotnet/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/multigres/multigres/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/dwcaress/MB-System/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/ArthurBernard/Fynance/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/sortbek/simcraft/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/light-curve/light-curve-python/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/ArthurBernard/Trading_Bot/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/sembsa/ContainerDesktop/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/hazielcampos/trazo/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/codebytes/dotnet-configuration-in-depth/blob/HEAD/AGENTS.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/bfollington/terma/blob/HEAD/AGENTS.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/ikhsan3adi/ikhsan3adi.github.io/blob/HEAD/AGENTS.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/natnew/Awesome-Prompt-Engineering/blob/HEAD/AGENTS.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/codebytes/github-actions-demos/blob/HEAD/AGENTS.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/gboeing/project-template/blob/HEAD/AGENTS.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/mozilla-ai/any-llm/blob/HEAD/AGENTS.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/differance-dfhs/up/blob/HEAD/AGENTS.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/TheKillerey/ReyEngine/blob/HEAD/AGENTS.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/go-delve/delve/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/highlight/highlight/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/levy-street/world-of-claudecraft/blob/HEAD/public/models/props/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/levy-street/world-of-claudecraft/blob/HEAD/src/sim/content/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/Goochbeater/Spiritual-Spell-Red-Teaming/blob/HEAD/Jailbreak-Guide/Anthropic/Claude Code/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/levy-street/world-of-claudecraft/blob/HEAD/src/ui/hud/professions/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/ArtisanCloud/PowerX/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/joaopedro13579/chat-go/blob/HEAD/pkg/mod/github.com/go-delve/delve@v1.26.3/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/go-delve/mcp-dap-server/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/eduardo-sl/go-agent-skills/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/kalbasit/ncps/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/weka/csi-wekafs/blob/HEAD/.claude/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/kube-logging/telemetry-controller/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/OneBusAway/maglev/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/MohamedAbdallah-14/unslop/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/trustedsec/spoonmap/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/yappologistic/Sung/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/kibou-tools/kibou/blob/HEAD/delve/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/yzhao062/anywhere-agents/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/quka-ai/quka-ai/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/undoio/delve/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/shaqmughal/seekstone/blob/HEAD/CLAUDE.md |  | 2026-11-27 | related | mentions a tell term without a ban (often a project name, e.g. the Go debugger Delve) | rule file fetched via gh code search |
| https://github.com/ssamba1/untell/blob/main/humanizer-research-report.md |  | 2026-11-27 | related | detector and humanizer landscape; little on writing tells | cloned, read in full |
| https://github.com/pbakaus/impeccable | 117933 | 2026-11-27 | off-topic | The design vocabulary for your coding agent. Steer with polish and bolder, review with cri | README fetched via gh api, keyword-scanned |
| https://github.com/Nutlope/hallmark | 61989 | 2026-11-27 | off-topic | Anti-AI-slop design skill for Claude Code, Cursor, and Codex. | README fetched via gh api, keyword-scanned |
| https://github.com/p-e-w/heretic | 43437 | 2026-11-27 | off-topic | Training-free language model modification: Remove censorship, suppress slop, reduce sycoph | README fetched via gh api, keyword-scanned |
| https://github.com/heydamir/unslop | 22553 | 2026-11-27 | off-topic | A Claude skill that turns vibecoded, AI-looking UI into a designed interface | README fetched via gh api, keyword-scanned |
| https://github.com/miqdadbadjuber/anti-slop | 10289 | 2026-11-27 | off-topic | Rules for an AI coding agent to filter out generic AI-generated UI designs, text, and code | README fetched via gh api, keyword-scanned |
| https://github.com/HugoBlox/kit | 9802 | 2026-11-27 | off-topic | 🧱 Describe your site, AI builds it, you own it as Markdown. Snap together Tailwind blocks  | README fetched via gh api, keyword-scanned |
| https://github.com/epoko77-ai/im-not-ai | 6807 | 2026-11-27 | off-topic | AI가 쓴 한글을 사람 글처럼 윤문하는 Claude 스킬 ,  Korean AI-text humanizer: detects and rewrites translati | README fetched via gh api, keyword-scanned |
| https://github.com/dmmulroy/anti-slop | 6493 | 2026-11-27 | off-topic | Opinionated Oxlint rules for rejecting low-evidence TypeScript and JavaScript patterns | README fetched via gh api, keyword-scanned |
| https://github.com/peteromallet/desloppify | 4170 | 2026-11-27 | off-topic | Agent harness to make your slop code well-engineered and beautiful. | README fetched via gh api, keyword-scanned |
| https://github.com/Nanako0129/sepia | 3966 | 2026-11-27 | off-topic | De-AI writing skill for any Agent Skills-compatible agent (77+ via the Skills CLI), with n | README fetched via gh api, keyword-scanned |
| https://github.com/lynote-ai/humanize-text | 3455 | 2026-11-27 | off-topic | Open-source AI humanizer: rewrite AI-generated text into natural, human-sounding prose. LL | README fetched via gh api, keyword-scanned |
| https://github.com/retextjs/retext | 2433 | 2026-11-27 | off-topic | natural language processor powered by plugins part of the @unifiedjs collective | README fetched via gh api, keyword-scanned |
| https://github.com/retext-project/retext | 2066 | 2026-11-27 | off-topic | ReText: Simple but powerful editor for Markdown and reStructuredText | README fetched via gh api, keyword-scanned |
| https://github.com/Tejashmakwana/motionmaxxing | 1866 | 2026-11-27 | off-topic | Looksmaxxing for motion graphics. An agent skill that turns AI slop videos into films that | README fetched via gh api, keyword-scanned |
| https://github.com/huytieu/COG-second-brain | 1528 | 2026-11-27 | off-topic | Self-evolving second brain with 35 AI skills, 10 agents, and people CRM. Closed-loop harne | README fetched via gh api, keyword-scanned |
| https://github.com/deterministic-machines/deslop-please | 1187 | 2026-11-27 | off-topic | Bring (back) sanity to your code | README fetched via gh api, keyword-scanned |
| https://github.com/sgaofen/humanizer-local-model | 1144 | 2026-11-27 | off-topic | Rewrites AI drafts so they read like a person wrote them ,  runs locally, keeps the facts | README fetched via gh api, keyword-scanned |
| https://github.com/superdesigndev/superdesign-skill | 1086 | 2026-11-27 | off-topic | The design skill for Claude Code, Cursor and any coding agent. Stop shipping AI-slop UI: t | README fetched via gh api, keyword-scanned |
| https://github.com/Yu-369/VibeCurb | 1018 | 2026-11-27 | off-topic | VibeCurb - Injects taste into AI workflows to stop agents from generating boring, AI slop. | README fetched via gh api, keyword-scanned |
| https://github.com/LearnPrompt/humanize-ppt | 1002 | 2026-11-27 | off-topic | AST-based outline director for human-centered AI presentation workflows. | README fetched via gh api, keyword-scanned |
| https://github.com/agiwhitelist/auteur | 936 | 2026-11-27 | off-topic | The Claude Code skill that directs a website like a film. Commit-sheet, generated assets,  | README fetched via gh api, keyword-scanned |
| https://github.com/narumiruna/pi-extensions | 806 | 2026-11-27 | off-topic | A monorepo of Pi Coding Agent extensions (AI Slops) | README fetched via gh api, keyword-scanned |
| https://github.com/LifelongLazyLearner/qu-ai-wei | 790 | 2026-11-27 | off-topic | 去 AI 味：去除简体中文 AI 写作痕迹 / Chinese humanizer skill | README fetched via gh api, keyword-scanned |
| https://github.com/scanaislop/aislop | 779 | 2026-11-27 | off-topic | Open-source code-quality scanner for AI-assisted development. Catch dead code, unsafe cast | README fetched via gh api, keyword-scanned |
| https://github.com/alvi-se/ai-ublock-blacklist | 731 | 2026-11-27 | off-topic | Block AI slop sites with uBlock Origin and uBlacklist | README fetched via gh api, keyword-scanned |
| https://github.com/codeswithroh/tastemaker | 629 | 2026-11-27 | off-topic | A Claude Code skill that grounds AI-generated UI in real reference images and a persistent | README fetched via gh api, keyword-scanned |
| https://github.com/ilyautov/humanizer-ru | 619 | 2026-11-27 | off-topic | humanizer-ru: редактура русского текста для AI-агентов. Убирает канцелярит и шаблонные обо | README fetched via gh api, keyword-scanned |
| https://github.com/mshumer/unslop | 573 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/iKora128/stop-ai-slop-jp | 485 | 2026-11-27 | off-topic | 日本語の文章からAI臭を取り除く Claude Skill | README fetched via gh api, keyword-scanned |
| https://github.com/Override92/AiSList | 451 | 2026-11-27 | off-topic | Filter list for Ai Slop channels on YouTube | README fetched via gh api, keyword-scanned |
| https://github.com/stephenturner/skill-deslop | 450 | 2026-11-27 | off-topic | De-AI-ify scientific writing | README fetched via gh api, keyword-scanned |
| https://github.com/DadaNanjesha/AI-Text-Humanizer-App | 448 | 2026-11-27 | off-topic | Transform AI-generated text into formal, human-like, and academic writing with ease, avoid | README fetched via gh api, keyword-scanned |
| https://github.com/SocialCatalystLab/ape-papers | 446 | 2026-11-27 | off-topic | Can policy evaluation be automated? Or inevitably create hallucinated AI slop? We are tryi | README fetched via gh api, keyword-scanned |
| https://github.com/erkamyaman/unslop-anything | 440 | 2026-11-27 | off-topic | Your app looks AI-generated. Vincent Van Gogh noticed. An agent skill that finds and fixes | README fetched via gh api, keyword-scanned |
| https://github.com/seyedehsanhadi/sloptrim | 436 | 2026-11-27 | off-topic | A local detector for AI-writing patterns. Scores every prose file your agent saves. Python | README fetched via gh api, keyword-scanned |
| https://github.com/inhouseseo/superseo-skills | 427 | 2026-11-27 | off-topic | 11 Claude skills for SEO: page audits, linkbuilding, article writing, E-E-A-T audits, sema | README fetched via gh api, keyword-scanned |
| https://github.com/devswha/patina | 393 | 2026-11-27 | off-topic | AI-writing humanizer for KO/EN/ZH/JA | README fetched via gh api, keyword-scanned |
| https://github.com/adhiprib/humanizer-indonesia | 361 | 2026-11-27 | off-topic | Membuat tulisan AI lebih luwes dan enak dibaca, bukan untuk mengelabui deteksi AI | README fetched via gh api, keyword-scanned |
| https://github.com/berelevant-ai/slopless | 345 | 2026-11-27 | off-topic | Deterministic textlint rules and CLI for catching prose slop in English Markdown. | README fetched via gh api, keyword-scanned |
| https://github.com/kdzwinel/Proofreader | 345 | 2026-11-27 | off-topic | Simple text proofreader based on 'write-good' (hemingway-app-like suggestions) and 'nodehu | README fetched via gh api, keyword-scanned |
| https://github.com/retextjs/retext-keywords | 341 | 2026-11-27 | off-topic | plugin to extract keywords and key-phrases | README fetched via gh api, keyword-scanned |
| https://github.com/yucezerey/turkish-anti-ai-skill | 335 | 2026-11-27 | off-topic | Türkçe metinlerdeki yapay zeka izlerini (AI slop, translationese, çeviri kokan cümle mimar | README fetched via gh api, keyword-scanned |
| https://github.com/Hyacehila/humanizer-zh-next | 264 | 2026-11-27 | off-topic | 去除中文文本中 AI 写作痕迹的 Agent Skill（基于 blader/humanizer 与 op7418/humanizer-zh） | README fetched via gh api, keyword-scanned |
| https://github.com/apissaj/humanizer-id | 261 | 2026-11-27 | off-topic | Editorial guide for Indonesian academic writing: reduce cliches, clarify structure, and pr | README fetched via gh api, keyword-scanned |
| https://github.com/aws-samples/sample-specship | 258 | 2026-11-27 | off-topic | Spec-driven autonomous engineering workflow for AI coding agents: recon → plan → build → v | README fetched via gh api, keyword-scanned |
| https://github.com/Heyosseus/sloppy | 240 | 2026-11-27 | off-topic | Static analysis for the debt AI agents leave in PHP: 34 rules, Claude Code hooks, git-diff | README fetched via gh api, keyword-scanned |
| https://github.com/marmbiz/humanizer-de | 225 | 2026-11-27 | off-topic | Deutscher Text-Humanizer für Claude Code & Codex. Redigiert KI-Floskeln, schützt deine Sch | README fetched via gh api, keyword-scanned |
| https://github.com/mblode/agent-skills | 223 | 2026-11-27 | off-topic | Nobody ships AI slop on purpose. These skills make sure you don’t. | README fetched via gh api, keyword-scanned |
| https://github.com/smixs/humanizer-ru | 222 | 2026-11-27 | off-topic | Skill для AI-агентов (Claude Code, Codex, OpenClaw, Hermes): убирает 37 признаков AI-генер | README fetched via gh api, keyword-scanned |
| https://github.com/Wholiver/swiftui-design-skill | 215 | 2026-11-27 | off-topic | SwiftUI Front-End Design Skills ,  Six Ironclad Rules Against AI Sloppiness, Design Directi | README fetched via gh api, keyword-scanned |
| https://github.com/sam-paech/auto-antislop | 213 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/funboy322/avoid-ai-design | 176 | 2026-11-27 | off-topic | Audits AI-generated frontend and rewrites it so it stops looking AI-made: purple-gradient  | README fetched via gh api, keyword-scanned |
| https://github.com/ayush488-glitch/genesis-kit | 169 | 2026-11-27 | off-topic | Turn any empty repo into a loop-ready repo: a portable per-project spine + anti-slop build | README fetched via gh api, keyword-scanned |
| https://github.com/gonta223/humanizer-ja | 167 | 2026-11-27 | off-topic | AIくさい日本語を人間が書いた文章に変換するClaude Codeスキル。20パターンのチェックリスト+書き換えガイド。 | README fetched via gh api, keyword-scanned |
| https://github.com/retextjs/retext-equality | 163 | 2026-11-27 | off-topic | plugin to check for possible insensitive, inconsiderate language | README fetched via gh api, keyword-scanned |
| https://github.com/wx5352/AI-Human | 161 | 2026-11-27 | off-topic | Humanizer: AI writing trace removal tool（AI 写作去痕工具） | README fetched via gh api, keyword-scanned |
| https://github.com/Vladimir-Human/humanizer-ru | 160 | 2026-11-27 | off-topic | Делает русский текст после нейросети живым, сверяет числа, даты и цитаты, убирает скрытые  | README fetched via gh api, keyword-scanned |
| https://github.com/Aaronontheweb/dotnet-slopwatch | 153 | 2026-11-27 | off-topic | Catch naughty LLM reward-hacking and bad behavior for .NET coding | README fetched via gh api, keyword-scanned |
| https://github.com/MrZoyo/deslop-GPT | 144 | 2026-11-27 | off-topic | Deletion-first Agent Skill for removing test bloat, verification theater, and speculative  | README fetched via gh api, keyword-scanned |
| https://github.com/glacierphonk/naming | 142 | 2026-11-27 | off-topic | Claude Code skill for naming products, SaaS, and brands. Metaphor-driven naming that avoid | README fetched via gh api, keyword-scanned |
| https://github.com/mapbox/retext-mapbox-standard | 137 | 2026-11-27 | off-topic | Enforce Mapbox rules about language. | README fetched via gh api, keyword-scanned |
| https://github.com/retextjs/awesome-retext | 133 | 2026-11-27 | off-topic | Curated list of awesome retext resources | README fetched via gh api, keyword-scanned |
| https://github.com/Akimiya-z/codex-guard | 131 | 2026-11-27 | off-topic | Quality gate for AI/Codex-generated pull requests: blocks TODO leftovers, leaked secrets,  | README fetched via gh api, keyword-scanned |
| https://github.com/antfu/eslint-plugin-slop | 129 | 2026-11-27 | off-topic | ESLint rules for guarding AI slops in code. | README fetched via gh api, keyword-scanned |
| https://github.com/vale-cli/packages | 129 | 2026-11-27 | off-topic | :package: A collection of pre-packaged, Vale-compatible style guides and configurations. | README fetched via gh api, keyword-scanned |
| https://github.com/flamehaven01/AI-SLOP-Detector | 124 | 2026-11-27 | off-topic |  Stop shipping AI slop. Detects empty functions, fake documentation, and inflated comments | README fetched via gh api, keyword-scanned |
| https://github.com/jasdumas/gramr | 123 | 2026-11-27 | off-topic | RStudio Addin, function, & shiny app for the write-good linter  :pencil: | README fetched via gh api, keyword-scanned |
| https://github.com/three5media/mfhu-hd-retexture | 116 | 2026-11-27 | off-topic | Upscale/retexture project for Monster Hunter Freedom Unite for PPSSPP: PSP Emulator | README fetched via gh api, keyword-scanned |
| https://github.com/vale-cli/Microsoft | 114 | 2026-11-27 | off-topic | A Vale-compatible implementation of the Microsoft Writing Style Guide. | README fetched via gh api, keyword-scanned |
| https://github.com/h3nryprod01/design-taste | 109 | 2026-11-27 | off-topic | Elite frontend design taste for Claude Code / Cowork ,  a merged synthesis of emilkowalski/ | README fetched via gh api, keyword-scanned |
| https://github.com/SicariusSicariiStuff/SLOP_Detector | 107 | 2026-11-27 | off-topic | SLOP Detector and analyzer based on dictionary for shareGPT JSON and text | README fetched via gh api, keyword-scanned |
| https://github.com/VincentOld/stop-slop-zh | 107 | 2026-11-27 | off-topic | 消除中文 AI 写作痕迹的 Claude Skill：拆排比三件套、去名词化、换抽象主语为具体细节。灵感来自 hardikpandya/stop-slop。 | README fetched via gh api, keyword-scanned |
| https://github.com/bushrabeg/turkce-humanizer | 105 | 2026-11-27 | off-topic | Türkçe metinlerden yapay zekâ yazım imzalarını temizleyen Claude skill'i. YZ üretimi Türkç | README fetched via gh api, keyword-scanned |
| https://github.com/buildomator/buildomator | 104 | 2026-11-27 | off-topic | Structured plan/execute/verify coding workflow for Claude Code: atomic commits, MCP-backed | README fetched via gh api, keyword-scanned |
| https://github.com/retextjs/retext-readability | 104 | 2026-11-27 | off-topic | plugin to check readability | README fetched via gh api, keyword-scanned |
| https://github.com/AtomLinter/linter-write-good | 103 | 2026-11-27 | off-topic | An Atom linter interface for write-good. | README fetched via gh api, keyword-scanned |
| https://github.com/commit-check/commit-check | 100 | 2026-11-27 | off-topic | Commit policy as code for teams and AI agents: commit messages, branch names, authors, sig | README fetched via gh api, keyword-scanned |
| https://github.com/retextjs/retext-simplify | 98 | 2026-11-27 | off-topic | plugin to check phrases for simpler alternatives | README fetched via gh api, keyword-scanned |
| https://github.com/vale-cli/Google | 98 | 2026-11-27 | off-topic | A Vale-compatible implementation of the Google Developer Documentation Style Guide. | README fetched via gh api, keyword-scanned |
| https://github.com/retextjs/retext-sentiment | 97 | 2026-11-27 | off-topic | Deprecated plugin to detect sentiment: use `words/polarity` | README fetched via gh api, keyword-scanned |
| https://github.com/Logiaweb/limora-unslop | 93 | 2026-11-27 | off-topic | Free Claude skill: unslop your project with its own icons and banner drawn by Limora AI, p | README fetched via gh api, keyword-scanned |
| https://github.com/pedrojaques99/visant-skills-public | 92 | 2026-11-27 | off-topic | Skills de Claude Code da Visant: auditoria de UI anti-slop, motion, frontend, copy. Com de | README fetched via gh api, keyword-scanned |
| https://github.com/rsionnach/sloppylint | 92 | 2026-11-27 | off-topic | Python AI Slop Detector - Find over-engineering, hallucinations, and dead code in Python c | README fetched via gh api, keyword-scanned |
| https://github.com/Wechat-ggGitHub/chinese-ai-humanizer | 91 | 2026-11-27 | off-topic | 用最少的提示词，识别并去除中文 AI 写作痕迹。 | README fetched via gh api, keyword-scanned |
| https://github.com/superdesigndev/superdesign-prompts | 89 | 2026-11-27 | off-topic | 128 usage-ranked, vision-curated UI design prompts (full design specs + live previews) tha | README fetched via gh api, keyword-scanned |
| https://github.com/mengke-wang/zh-humanizer-literary | 89 | 2026-11-27 | off-topic | 中文去 AI 味与文采增强 Codex Skill，汲取 Mengke / 好事风格，让中文草稿更像人写。 | README fetched via gh api, keyword-scanned |
| https://github.com/the-cafe/git-ai-commit | 87 | 2026-11-27 | off-topic | let AI write your commit messages | README fetched via gh api, keyword-scanned |
| https://github.com/phpjuice/slopeone | 85 | 2026-11-27 | off-topic | PHP implementation of the Weighted Slope One rating-based collaborative filtering scheme. | README fetched via gh api, keyword-scanned |
| https://github.com/llorllale/go-gitlint | 83 | 2026-11-27 | off-topic | Go lint your commit messages! | README fetched via gh api, keyword-scanned |
| https://github.com/anhnx000/viet-nhu-nguoi | 82 | 2026-11-27 | off-topic | Vietnamese humanizer skill for Claude Code, Codex and Cursor. Rewrites AI-sounding Vietnam | README fetched via gh api, keyword-scanned |
| https://github.com/filp/write-good-git | 80 | 2026-11-27 | off-topic | Write more good git commit messages | README fetched via gh api, keyword-scanned |
| https://github.com/Nimblesite/Deslop | 77 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/avivgerz-hue/unslop | 77 | 2026-11-27 | off-topic | Make your vibe-coded app look less like AI slop. 72-rule UI design linter, WCAG + APCA con | README fetched via gh api, keyword-scanned |
| https://github.com/baibanbao/qu-ai-wei | 76 | 2026-11-27 | off-topic | 去 AI 味：中文写作的 AI 痕迹清理 skill。合并三家规则（含语料实测），并裁决它们互相矛盾的七处。A Claude skill for stripping AI tell | README fetched via gh api, keyword-scanned |
| https://github.com/imbue11235/humanize | 76 | 2026-11-27 | off-topic | A collection of utility functions, with built-in localization, for humanizing various type | README fetched via gh api, keyword-scanned |
| https://github.com/tahiryildiz/insanca | 75 | 2026-11-27 | off-topic | Türkçe metinlerdeki yapay zeka yazım izlerini temizleyen agent skill'i. Removes AI writing | README fetched via gh api, keyword-scanned |
| https://github.com/v4nn4/em-dash-conspiracy | 75 | 2026-11-27 | off-topic | Detecting AI-like writing patterns on Reddit by analyzing em dash usage across tech-focuse | README fetched via gh api, keyword-scanned |
| https://github.com/retextjs/retext-spell | 75 | 2026-11-27 | off-topic | plugin to check spelling | README fetched via gh api, keyword-scanned |
| https://github.com/maharshi365/deslop | 73 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/og2t/HiSlope | 72 | 2026-11-27 | off-topic | AS3 toolkit for making filtering the live video a smoothie | README fetched via gh api, keyword-scanned |
| https://github.com/shmuelie/Humanizer.Js | 71 | 2026-11-27 | off-topic | Humanizer meets all your JavaScript needs for manipulating and displaying strings, dates,  | README fetched via gh api, keyword-scanned |
| https://github.com/Betty4631/ai-text-humanizer | 67 | 2026-11-27 | off-topic | Rewrite AI text so detectors score it 0%. Local paraphrase engine, instant. / humanizer ai | README fetched via gh api, keyword-scanned |
| https://github.com/jdiegosierra/contributor-report | 66 | 2026-11-27 | off-topic | GitHub Action to evaluate contributor quality using objective metrics - Combat AI-generate | README fetched via gh api, keyword-scanned |
| https://github.com/YeqixuKeg82/text-humanizer | 66 | 2026-11-27 | off-topic | Rewrite AI text so detectors score it 0%. Local paraphrase engine, instant. / humanizer ai | README fetched via gh api, keyword-scanned |
| https://github.com/IT-Shelter-Labs/Shelter-Humanizer | 66 | 2026-11-27 | off-topic | AI-assisted text editor for Windows with local LLM support, text rewriting, style improvem | README fetched via gh api, keyword-scanned |
| https://github.com/mishanaer/deslop | 64 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/stephenlzc/humanize-mba-text-skill | 63 | 2026-11-27 | off-topic | 去除中文MBA论文AI写作痕迹的检测与改写工具 / AI writing pattern detection and removal tool for Chinese MBA th | README fetched via gh api, keyword-scanned |
| https://github.com/gouwsxander/slop-detector | 62 | 2026-11-27 | off-topic | End-to-end implementation of an AI writing detector | README fetched via gh api, keyword-scanned |
| https://github.com/sapegin/proselint | 62 | 2026-11-27 | off-topic | Proselint wrapper with a friendly reporter | README fetched via gh api, keyword-scanned |
| https://github.com/phazurlabs/sumi | 60 | 2026-11-27 | off-topic | Sumi ,  UX/UI design intelligence for Claude Code: 43 skills, 168 references, 37 commands,  | README fetched via gh api, keyword-scanned |
| https://github.com/millionco/deslop-js | 60 | 2026-11-27 | off-topic | Deslop JavaScript code | README fetched via gh api, keyword-scanned |
| https://github.com/alchaincyf/tramstop-skill | 60 | 2026-11-27 | off-topic | 电车站.skill ,  人味不是删出来的。Evidence-based de-slop skill: 四层AI味模型+真实素材注入，来自四版本盲测实验 | README fetched via gh api, keyword-scanned |
| https://github.com/gustavo-henriq/antislop-ui-ux-skill | 58 | 2026-11-27 | off-topic | A skill (Claude Code, Codex, OpenCode) that de-slops an existing screen, or builds a new o | README fetched via gh api, keyword-scanned |
| https://github.com/humanizerai/agent-skills | 58 | 2026-11-27 | off-topic | HumanizerAI Agent Skills for Claude Code and Codex - AI detection and text humanization | README fetched via gh api, keyword-scanned |
| https://github.com/TravisTheTechie/vscode-write-good | 58 | 2026-11-27 | off-topic | Write Good Linter for Visual Studio Code | README fetched via gh api, keyword-scanned |
| https://github.com/sapegin/textlint-rule-terminology | 57 | 2026-11-27 | off-topic | Textlint rule to check correct terms spelling | README fetched via gh api, keyword-scanned |
| https://github.com/redhat-documentation/vale-at-red-hat | 56 | 2026-11-27 | off-topic | Vale config files, styles, and docs to help individuals and teams roll out Vale | README fetched via gh api, keyword-scanned |
| https://github.com/pencil20388-eng/stop-slop-zh | 54 | 2026-11-27 | off-topic | 🚫 Stop AI slop in Chinese writing. 干掉中文 AI 味 ,  banned words, punctuation rules, structure  | README fetched via gh api, keyword-scanned |
| https://github.com/etodanik/deslop | 53 | 2026-11-27 | off-topic | Use psycholinguistics to deslop your agent's sloppy prose | README fetched via gh api, keyword-scanned |
| https://github.com/Sullivan8389/humanize-ai-text | 53 | 2026-11-27 | off-topic | Rewrite AI text so detectors score it 0%. Local paraphrase engine, instant. / humanizer ai | README fetched via gh api, keyword-scanned |
| https://github.com/Cyberger877241/agent-skill-simplified-technical-english | 51 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/ZAYUVALYA/AI-Text-Humanizer | 51 | 2026-11-27 | off-topic | ZAYUVALYA - AI Humanizer is a developing tool designed to rephrase AI-generated text to ma | README fetched via gh api, keyword-scanned |
| https://github.com/errata-ai/write-good | 51 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/vale-cli/write-good | 51 | 2026-11-27 | off-topic | Naive linter for English prose for developers who can't write good. | README fetched via gh api, keyword-scanned |
| https://github.com/minorun365/unslop-ai-app | 50 | 2026-11-27 | off-topic | AI臭くないAIエージェントアプリを作るスキル | README fetched via gh api, keyword-scanned |
| https://github.com/slop-lang/slop | 50 | 2026-11-27 | off-topic | Symbolic LLM-Optimized Programming language | README fetched via gh api, keyword-scanned |
| https://github.com/TRocket-Labs/vectorlint | 49 | 2026-11-27 | off-topic | ✨ A programmable content review harness for AI agents. The slop filter your agents are mis | README fetched via gh api, keyword-scanned |
| https://github.com/testthedocs/vale-styles | 47 | 2026-11-27 | off-topic | Checks for Vale based on popular style guides | README fetched via gh api, keyword-scanned |
| https://github.com/Aryia-Behroziuan/Other-sources | 46 | 2026-11-27 | off-topic | Asada, M.; Hosoda, K.; Kuniyoshi, Y.; Ishiguro, H.; Inui, T.; Yoshikawa, Y.; Ogino, M.; Yo | README fetched via gh api, keyword-scanned |
| https://github.com/errata-ai/proselint | 45 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/retextjs/retext-profanities | 45 | 2026-11-27 | off-topic | plugin to check for profane and vulgar wording | README fetched via gh api, keyword-scanned |
| https://github.com/vale-cli/proselint | 45 | 2026-11-27 | off-topic | proselint places the world’s greatest writers and editors by your side. | README fetched via gh api, keyword-scanned |
| https://github.com/Vanszs/AntiSlopUI | 44 | 2026-11-27 | off-topic | Anti-AI Slop UI/UX steering skills ,  filter, palette, and research tool for Kiro, Claude C | README fetched via gh api, keyword-scanned |
| https://github.com/shuttie/SlopTV | 43 | 2026-11-27 | off-topic | SlopTV: an infinite AI slop generator from youtube comments | README fetched via gh api, keyword-scanned |
| https://github.com/JordanGunn/agent-slop-lint | 43 | 2026-11-27 | off-topic | Language-agnostic code quality linter for the agentic era. Catches structural, lexical, an | README fetched via gh api, keyword-scanned |
| https://github.com/shmlkv/ai-slop-pipeline-tiktoker | 42 | 2026-11-27 | off-topic | A powerful CLI application for automated AI-powered video generation. Create engaging shor | README fetched via gh api, keyword-scanned |
| https://github.com/khasky/awesome-agent-skills | 42 | 2026-11-27 | off-topic |  Skills for AI coding agents: code review, debugging, security audits, refactoring, cleani | README fetched via gh api, keyword-scanned |
| https://github.com/kantord/eslint-plugin-write-good-comments | 42 | 2026-11-27 | off-topic | ESLint rule that forces you to write good comments | README fetched via gh api, keyword-scanned |
| https://github.com/aaronwaslost/A12-A13-All-Ramdisks-Usbliter8 | 41 | 2026-11-27 | off-topic | Ramdisk files for iPhone XS/XR till iPhone 11 pro max, also ipads "NOT AI SLOP" | README fetched via gh api, keyword-scanned |
| https://github.com/Firdavs-coder/ai_humanizer | 41 | 2026-11-27 | off-topic | AI Humanizer - Prompt Model Release | README fetched via gh api, keyword-scanned |
| https://github.com/TimKam/schreib-gut | 41 | 2026-11-27 | off-topic | German extension for write-good | README fetched via gh api, keyword-scanned |
| https://github.com/AtomLinter/linter-proselint | 38 | 2026-11-27 | off-topic | A plugin for Atom Linter providing an interface to proselint. | README fetched via gh api, keyword-scanned |
| https://github.com/retext-project/pymarkups | 38 | 2026-11-27 | off-topic | Wrapper around various text markups, used in ReText | README fetched via gh api, keyword-scanned |
| https://github.com/yanstd888/yanstd888.github.io | 37 | 2026-11-27 | off-topic | Official developer hub & portfolio of Muhammad Dian (Yanstd). Creator of AICLUB (.ai.id),  | README fetched via gh api, keyword-scanned |
| https://github.com/konten-studio/jekardah-writer | 36 | 2026-11-27 | off-topic | Portable AI writing workflow for hooks, anti-slop editing, and natural Jabodetabek voice. | README fetched via gh api, keyword-scanned |
| https://github.com/dabit3/deslop | 35 | 2026-11-27 | off-topic | Detect and remove AI-generated code patterns (slop) from your branches | README fetched via gh api, keyword-scanned |
| https://github.com/fs0cietyx/ai-slop-detector | 35 | 2026-11-27 | off-topic | A production-ready AI text classifier that detects machine-generated content using PyTorch | README fetched via gh api, keyword-scanned |
| https://github.com/kn1cht/textlint-rule-preset-ja-engineering-paper | 35 | 2026-11-27 | off-topic | textlint rule preset for Japanese academic papers of enginering | README fetched via gh api, keyword-scanned |
| https://github.com/retextjs/retext-emoji | 35 | 2026-11-27 | off-topic | plugin to support emoji, gemoji, and emoticons | README fetched via gh api, keyword-scanned |
| https://github.com/sam-paech/antislop-vllm | 34 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/mmartoccia/grain | 34 | 2026-11-27 | off-topic | Anti-slop linter for AI-assisted codebases | README fetched via gh api, keyword-scanned |
| https://github.com/0design/unslop-skill | 33 | 2026-11-27 | off-topic | unslop: audit plugin for Claude Code and Codex | README fetched via gh api, keyword-scanned |
| https://github.com/remarkjs/remark-retext | 32 | 2026-11-27 | off-topic | plugin to transform from remark (markdown) to retext (natural language) | README fetched via gh api, keyword-scanned |
| https://github.com/electric-sql/collaborative-ai-editor | 31 | 2026-11-27 | off-topic | This app demos a collaborative AI writing workflow built on Durable Streams. The document  | README fetched via gh api, keyword-scanned |
| https://github.com/rdoser13/free-claude-skills | 31 | 2026-11-27 | off-topic | 15 free Claude marketing skills for Claude Code. SEO, keyword research, CRO, content strat | README fetched via gh api, keyword-scanned |
| https://github.com/fayerman-source/deslop | 31 | 2026-11-27 | off-topic | Plain-English legal writing skill for AI agents (Claude Code, Codex, Antigravity). For law | README fetched via gh api, keyword-scanned |
| https://github.com/joesteinberg/show-me-the-model | 31 | 2026-11-27 | off-topic | Economics slop detector: rigorous economic analysis of popular writing | README fetched via gh api, keyword-scanned |
| https://github.com/swaylq/humanize-chinese | 31 | 2026-11-27 | off-topic | 中文 AI 文本去痕迹 + Claude 水印检查 ,  六段式改写；零宽字符、同形字清干净，SynthID 采样水印只量残留、不声称能删。纯 Python 本地跑，零 LLM 零  | README fetched via gh api, keyword-scanned |
| https://github.com/textlint-ja/textlint-rule-no-mix-dearu-desumasu | 31 | 2026-11-27 | off-topic | textlint rule that check no mix である and ですます. | README fetched via gh api, keyword-scanned |
| https://github.com/textlint-rule/textlint-rule-no-dead-link | 31 | 2026-11-27 | off-topic | textlint rule to check if all links are alive. | README fetched via gh api, keyword-scanned |
| https://github.com/ppeszko/vscode-proselint | 30 | 2026-11-27 | off-topic | Proselint support for vscode | README fetched via gh api, keyword-scanned |
| https://github.com/canoziia/vllm-sm80 | 29 | 2026-11-27 | off-topic | AI SLOP | README fetched via gh api, keyword-scanned |
| https://github.com/l-margiela/olx-mcp | 29 | 2026-11-27 | off-topic | OLX MCP server. 100% vibe-coded AI slop | README fetched via gh api, keyword-scanned |
| https://github.com/DataDog/datadog-vale | 29 | 2026-11-27 | off-topic | Documentation Style Guide for the Vale Linter. Owned and maintained by the Datadog Docs te | README fetched via gh api, keyword-scanned |
| https://github.com/yikerman/awesome-ai-slop | 28 | 2026-11-27 | off-topic | [WIP] A curated list of awesome AI slops. | README fetched via gh api, keyword-scanned |
| https://github.com/imrangadzhiev/anti-slop | 28 | 2026-11-27 | off-topic | Drop-in skills that stop AI coding agents from shipping garbage ,  kill-slop, security-revi | README fetched via gh api, keyword-scanned |
| https://github.com/vstorm-co/content-skills | 28 | 2026-11-27 | off-topic | Content studio skill pack for coding agents ,  blog, social, slides, video, infographics ,   | README fetched via gh api, keyword-scanned |
| https://github.com/amperser/SublimeLinter-contrib-proselint | 28 | 2026-11-27 | off-topic | A Sublime Text plugin for proselint | README fetched via gh api, keyword-scanned |
| https://github.com/openSUSE/suse-vale-styleguide | 28 | 2026-11-27 | off-topic | Humble style guide for technical writers by a technical writer | README fetched via gh api, keyword-scanned |
| https://github.com/geobond13/fiction-forge | 27 | 2026-11-27 | off-topic | Prose pattern scanner + MCP context server for editing AI-assisted novels. Detects 24 AI w | README fetched via gh api, keyword-scanned |
| https://github.com/MADEVAL/humanizer-ua | 27 | 2026-11-27 | off-topic | Редактура українського тексту: прибирає сліди ШІ, канцелярит, суржик і кальки, зберігаючи  | README fetched via gh api, keyword-scanned |
| https://github.com/arhamhi/oxfords | 27 | 2026-11-27 | off-topic | UI/UX skill for Claude Code, Codex and Cursor. Polished, plain interfaces with no AI slop. | README fetched via gh api, keyword-scanned |
| https://github.com/ckaznocha/SublimeLinter-contrib-write-good | 27 | 2026-11-27 | off-topic | SublimeLinter plugin for English prose, using write-good. | README fetched via gh api, keyword-scanned |
| https://github.com/dbgrandi/danger-prose | 27 | 2026-11-27 | off-topic | Danger plugin to lint your blog posts with proselint | README fetched via gh api, keyword-scanned |
| https://github.com/markahesketh/write-good-obsidian | 27 | 2026-11-27 | off-topic | Obsidian plugin to help improve writing style | README fetched via gh api, keyword-scanned |
| https://github.com/ds-vibe/html-explainer | 26 | 2026-11-27 | off-topic | A Claude Skill that builds polished, interactive HTML explainers, with an automatic QA loo | README fetched via gh api, keyword-scanned |
| https://github.com/scale-venture-partners/windbag | 26 | 2026-11-27 | off-topic | Anti-slop linter: catches comments that narrate change history instead of a current constr | README fetched via gh api, keyword-scanned |
| https://github.com/vale-cli/IBM | 26 | 2026-11-27 | off-topic | A Vale-compatible implementation of IBM's Developer Editorial Style Guide. | README fetched via gh api, keyword-scanned |
| https://github.com/jurigis/avoid-ai-writing-multilingual | 25 | 2026-11-27 | off-topic | Language-specific AI writing pattern detectors for Claude Code, ChatGPT, Cursor and other  | README fetched via gh api, keyword-scanned |
| https://github.com/drunkrhin0/antislop | 25 | 2026-11-27 | off-topic | By slop for slop, to remove slop in an AI slop world. | README fetched via gh api, keyword-scanned |
| https://github.com/adewale/anti-slop-writing | 24 | 2026-11-27 | off-topic | Agent Skill for editing prose so it does not read like generic LLM output | README fetched via gh api, keyword-scanned |
| https://github.com/ai-that-works/deslop | 24 | 2026-11-27 | off-topic | CLI tool to rewrite documents so they sound less like AI slop | README fetched via gh api, keyword-scanned |
| https://github.com/Hakku/finnish-humanizer | 24 | 2026-11-27 | off-topic | 27 patterns that make AI-generated Finnish sound human | README fetched via gh api, keyword-scanned |
| https://github.com/OrbitWebTools/Humanize-AI | 24 | 2026-11-27 | off-topic | Free AI to Human Text Converter. Unlimited words, No Login required. Open-source tool to b | README fetched via gh api, keyword-scanned |
| https://github.com/mr-teslaa/valentine-ai | 24 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/Chaosman-One/Stop-Slop-v2 | 23 | 2026-11-27 | off-topic | Produce clean, human-register prose by routing into specific voice basins. Rebuilt from Ha | README fetched via gh api, keyword-scanned |
| https://github.com/textlint-rule/textlint-rule-write-good | 23 | 2026-11-27 | off-topic | textlint rule to check your English styles with write-good | README fetched via gh api, keyword-scanned |
| https://github.com/Shopify/retext-shopify | 23 | 2026-11-27 | off-topic | [Deprecated] Warn about Shopify style guide violations with Retext. | README fetched via gh api, keyword-scanned |
| https://github.com/kylehughes/writing-prose-like-a-human-for-agents | 23 | 2026-11-27 | off-topic | A skill and subagent that help AI agents write and edit prose that doesn't read like AI. | README fetched via gh api, keyword-scanned |
| https://github.com/skyf0xx/hedgehog-core-copywriting-prose-engineering | 22 | 2026-11-27 | off-topic | AI writing quality gate for copywriting: detect AI slop, AI writing patterns and AI tells, | README fetched via gh api, keyword-scanned |
| https://github.com/Ferousco-dev/anti-slop-design | 22 | 2026-11-27 | off-topic | Claude Agent Skill that eliminates generic AI-generated design. Stop your AI shipping the  | README fetched via gh api, keyword-scanned |
| https://github.com/kvsdileep/linkedin-writer | 22 | 2026-11-27 | off-topic | Claude Code skill that writes LinkedIn posts in your voice, not AI slop. Hook frameworks,  | README fetched via gh api, keyword-scanned |
| https://github.com/f213/github-deslop | 22 | 2026-11-27 | off-topic | Firefox extension to remove bullshit (Copilot most of all) from the GitHub interface | README fetched via gh api, keyword-scanned |
| https://github.com/chinmay-sawant/deslop | 22 | 2026-11-27 | off-topic | [Use the goslop instead of this] Language Agnostic Ultra Fast Best Practice Analyzer | README fetched via gh api, keyword-scanned |
| https://github.com/nanxstats/llm-cliches | 22 | 2026-11-27 | off-topic | A curated collection of commonly used clichés and phrases in Large Language Models outputs | README fetched via gh api, keyword-scanned |
| https://github.com/scandnavik/writing-harness | 22 | 2026-11-27 | off-topic | 花 4 個月慢慢一步一步調整到可以自動化去防 AI Slop 的機制，包括：CLAUDE.md 跟 Hook 之間的設定跟腳本，目的就是幫助整個系統在運作的時候減少 AI Slop | README fetched via gh api, keyword-scanned |
| https://github.com/aixarizzo/kill-slop | 22 | 2026-11-27 | off-topic | Make AI writing sound like you, not like AI. Two Claude Code skills that audit text agains | README fetched via gh api, keyword-scanned |
| https://github.com/mnapoli/skills | 22 | 2026-11-27 | off-topic | Agent skills: unslop, address PR review | README fetched via gh api, keyword-scanned |
| https://github.com/overextended/skills | 22 | 2026-11-27 | off-topic | Skills for AI & LLMs to use to decrease slop and security risks. | README fetched via gh api, keyword-scanned |
| https://github.com/retextjs/retext-pos | 22 | 2026-11-27 | off-topic | plugin to add part-of-speech (POS) tags | README fetched via gh api, keyword-scanned |
| https://github.com/nickture/skills | 21 | 2026-11-27 | off-topic | Two Agent Skills that help an AI agent make an interface clear, consistent, easy to use an | README fetched via gh api, keyword-scanned |
| https://github.com/jargonLint/jargonLint | 21 | 2026-11-27 | off-topic | jargonLint: A project to build and maintain comprehensive Vale rules. | README fetched via gh api, keyword-scanned |
| https://github.com/pando85/valetudo-voice-pack-generator | 21 | 2026-11-27 | off-topic | Collections of scripts for generate a Valetudo voice package using whisper and piper. | README fetched via gh api, keyword-scanned |
| https://github.com/splunk/vale-splunk-style-guide | 21 | 2026-11-27 | off-topic | Splunk Style Guide for the Vale linter | README fetched via gh api, keyword-scanned |
| https://github.com/timmzak/ReText | 21 | 2026-11-27 | off-topic | ReText: Text Boosts Generalization in Image-Based Person Re-identification | README fetched via gh api, keyword-scanned |
| https://github.com/Show-Chan97/Humanizer-zh | 20 | 2026-11-27 | off-topic | 针对中文优化的 AI 写作痕迹去除工具，基于 Wikipedia 'Signs of AI writing' 指南 v2.5.1 | README fetched via gh api, keyword-scanned |
| https://github.com/yabuuchi-hiroaki/textlint-rule-ja-official-documents | 20 | 2026-11-27 | off-topic | Textlint rules for Japanese official documents [in Japanese] | README fetched via gh api, keyword-scanned |
| https://github.com/jasontorres/unslop | 20 | 2026-11-27 | off-topic | AI Design Arena | README fetched via gh api, keyword-scanned |
| https://github.com/rehypejs/rehype-retext | 20 | 2026-11-27 | off-topic | plugin to transform from HTML (rehype) to prose (retext) | README fetched via gh api, keyword-scanned |
| https://github.com/retextjs/retext-indefinite-article | 20 | 2026-11-27 | off-topic | plugin to check if indefinite articles (a and an) are used correctly | README fetched via gh api, keyword-scanned |
| https://github.com/NikoboiNFTB/DeSlop | 19 | 2026-11-27 | off-topic | Remove AI slop from your YouTube feed. Blocklist-driven. | README fetched via gh api, keyword-scanned |
| https://github.com/Adefebrian/AntislopUI | 19 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/allanta8/slop-check | 19 | 2026-11-27 | off-topic | Anti-slop content audit skill for X, ViewFT, LinkedIn, and long-form posts. | README fetched via gh api, keyword-scanned |
| https://github.com/Ivy-Apps/deslop | 19 | 2026-11-27 | off-topic | Static import-graph analyzer for TypeScript. You write architecture rules in YAML, Deslop  | README fetched via gh api, keyword-scanned |
| https://github.com/Guksu/suta | 19 | 2026-11-27 | off-topic | Reduce AI Slop in Design | README fetched via gh api, keyword-scanned |
| https://github.com/aahil62/unslop | 19 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/blob8/ComfyUI_sloppy-comic | 19 | 2026-11-27 | off-topic | Adds a node that generates a mostly consistent comic using LLM output | README fetched via gh api, keyword-scanned |
| https://github.com/skew202/antislop | 18 | 2026-11-27 | off-topic | A blazing-fast, multi-language linter for detecting AI-generated code slop | README fetched via gh api, keyword-scanned |
| https://github.com/aievolutionpl/agent-design-taste | 18 | 2026-11-27 | off-topic | Design Taste skill for AI agents ,  17 style DNA folders, live gallery, decision engine, an | README fetched via gh api, keyword-scanned |
| https://github.com/godagoo/slopcheck-deslop | 18 | 2026-11-27 | off-topic | Measure and stop structural erosion in AI-written TypeScript. Slop Check finds the mess, t | README fetched via gh api, keyword-scanned |
| https://github.com/ArshVermaGit/Handwritten | 18 | 2026-11-27 | off-topic | 🖋️ Transform digital text into realistic handwriting with AI-powered humanization. Privacy | README fetched via gh api, keyword-scanned |
| https://github.com/hannsxpeter/humanizer | 18 | 2026-11-27 | off-topic | Strip the tells. Keep the facts. Sound like you. A writing skill for AI coding tools. | README fetched via gh api, keyword-scanned |
| https://github.com/davidhund/retext-assuming | 18 | 2026-11-27 | off-topic | Check for unhelpful ‘assuming’ phrases such as ‘just’, ‘simply’ or ‘obviously’ with retext | README fetched via gh api, keyword-scanned |
| https://github.com/memcpython/no-slop | 18 | 2026-11-27 | off-topic | Make AI coding agents think before coding. No slop, no overengineering, no slop. | README fetched via gh api, keyword-scanned |
| https://github.com/captain-marketing/anti-slop-fr | 17 | 2026-11-27 | off-topic | Un skill Claude pour écrire du contenu qui sonne humain. Inspiré de stop-slop, adapté au f | README fetched via gh api, keyword-scanned |
| https://github.com/teddiesloco/vibe-design-harness | 17 | 2026-11-27 | off-topic | 🎨 Studio-Grade UI/UX Design System Engine & Anti-Slop Harness for AI Agents. Guarantees in | README fetched via gh api, keyword-scanned |
| https://github.com/kmaida/deslop-skills | 17 | 2026-11-27 | off-topic | Skills for AI agents to remove or prevent slop in generated frontend UI design and written | README fetched via gh api, keyword-scanned |
| https://github.com/simorxb/taycan-MPC-slope-zero-offset-EKF | 17 | 2026-11-27 | off-topic | How to use Model Predictive Control to control the speed of a Porsche Taycan model. Reject | README fetched via gh api, keyword-scanned |
| https://github.com/w568w/stop-slop-cn | 17 | 2026-11-27 | off-topic | 让你的 AI（尤其是 >= Opus 4.7、GPT >=5.2）减少套话、空话的使用，专注于任务。 | README fetched via gh api, keyword-scanned |
| https://github.com/google/arc-proselint | 17 | 2026-11-27 | off-topic | A proselint linter for use with Phabricator's arc command line tool. | README fetched via gh api, keyword-scanned |
| https://github.com/kubk/slop-police | 17 | 2026-11-27 | off-topic | Stop LLM crimes in your codebase | README fetched via gh api, keyword-scanned |
| https://github.com/posthtml/posthtml-retext | 17 | 2026-11-27 | off-topic | PostHTML Retext plugin | README fetched via gh api, keyword-scanned |
| https://github.com/retextjs/retext-passive | 17 | 2026-11-27 | off-topic | plugin to check for passive voice | README fetched via gh api, keyword-scanned |
| https://github.com/VIBER-CODERS-ANON/AI_SLOP_SURVIVORS | 16 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/yuwen-lu/unslop-ui | 16 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/marcosnovo/unslop-design | 16 | 2026-11-27 | off-topic | An agent skill (Claude Code, Codex, Cursor, Copilot, Gemini CLI…) that makes your app or s | README fetched via gh api, keyword-scanned |
| https://github.com/DarkHater01/slopbench | 16 | 2026-11-27 | off-topic | Measures how much code LLM agents waste. 5 tasks, sandboxed, weekly snapshots, contestable | README fetched via gh api, keyword-scanned |
| https://github.com/dunckr/retext-cliches | 16 | 2026-11-27 | off-topic | Check phrases for cliches with retext | README fetched via gh api, keyword-scanned |
| https://github.com/heygen-mcp/awesome-blader-humanizer | 15 | 2026-11-27 | off-topic | Awesome list for the blader humanizer Claude Code skill: source, install, listings, articl | README fetched via gh api, keyword-scanned |
| https://github.com/LGimbel/deslop.md | 15 | 2026-11-27 | off-topic | Deslop.md fixes LLMs inability to correctly make ascii art boxes with correctly aligned ed | README fetched via gh api, keyword-scanned |
| https://github.com/xxx/tract-plugin-pack | 15 | 2026-11-27 | off-topic | Some AI-slopped audio plugins because I like native Linux versions and I hate installers w | README fetched via gh api, keyword-scanned |
| https://github.com/a-mt/retext-themes | 15 | 2026-11-27 | off-topic | ReText themes | README fetched via gh api, keyword-scanned |
| https://github.com/envy-ai/elarablate | 15 | 2026-11-27 | off-topic | Surgically de-slop LLMs | README fetched via gh api, keyword-scanned |
| https://github.com/slopvac/slopvac | 14 | 2026-11-27 | off-topic | Deterministic linter for AI writing patterns and documentation quality. | README fetched via gh api, keyword-scanned |
| https://github.com/hellogit2021/avoid-ai-writing-cn | 14 | 2026-11-27 | off-topic | 知乎"去AI味写作技巧"社区免费提供：中文写作去 AI 味插件。说"去掉AI味"即重写，说"写的不错"自动学习新 AI 词。 | README fetched via gh api, keyword-scanned |
| https://github.com/MathVisionAI/openai-deslop | 14 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/walterwritesai/walter-skills | 14 | 2026-11-27 | off-topic | Free Claude skills for SEO content: AI humanizer, AI detection bypass, keyword preservatio | README fetched via gh api, keyword-scanned |
| https://github.com/Microck/ui-unslop | 14 | 2026-11-27 | off-topic | a skill that removes formulaic AI styling from frontend UI. | README fetched via gh api, keyword-scanned |
| https://github.com/devteapot/slop | 14 | 2026-11-27 | off-topic | A protocol for AI to observe and interact with application state | README fetched via gh api, keyword-scanned |
| https://github.com/tomwhross/write-good-action | 14 | 2026-11-27 | off-topic | A Markdown prose linting action based on `write-good` | README fetched via gh api, keyword-scanned |
| https://github.com/odinfree/stop-slop-refined | 13 | 2026-11-27 | off-topic | A public writing skill for removing common AI patterns from prose. | README fetched via gh api, keyword-scanned |
| https://github.com/machinemade-mm/humanmade-antislop | 13 | 2026-11-27 | off-topic | Anti-AI slop scientific writing skill for Claude Code. Or: Scientific writing with a human | README fetched via gh api, keyword-scanned |
| https://github.com/forint573/human-copywrite | 13 | 2026-11-27 | off-topic | A Claude Agent Skill that humanizes AI-written marketing and long-form copy: landing pages | README fetched via gh api, keyword-scanned |
| https://github.com/textlint-ja/textlint-rule-ja-no-mixed-period | 13 | 2026-11-27 | off-topic | 文末の句点(。)の統一 と 抜けをチェックするtextlintルール | README fetched via gh api, keyword-scanned |
| https://github.com/PetrHula/unslop-cs | 13 | 2026-11-27 | off-topic | Redaktor pro české texty psané s AI: najde a opraví AI vzorce, nic si nevymyslí, lidský te | README fetched via gh api, keyword-scanned |
| https://github.com/reers/REText | 13 | 2026-11-27 | off-topic | A Swift implementation of YYText and MPITextKit | README fetched via gh api, keyword-scanned |
| https://github.com/cglabs-ai/guardian | 12 | 2026-11-27 | off-topic | Stop AI slop before it hits your codebase | README fetched via gh api, keyword-scanned |
| https://github.com/tomerose/stop-slop | 12 | 2026-11-27 | off-topic | 去AI味写作技能 ,  5维评分体系，检测41种AI反模式。让 Claude/Cursor/Copilot 写出人话。Claude Code Skill，支持中英文。 | README fetched via gh api, keyword-scanned |
| https://github.com/tentenco/shuorenhua-zh-tw | 12 | 2026-11-27 | off-topic | 繁體中文（臺灣）AI 味清理 Skill：去 AI 腔、清中港用語、修簡轉繁錯字、教育部標點、七種出版語體。AI humanizer skill for Traditional C | README fetched via gh api, keyword-scanned |
| https://github.com/shaggyfeng/Dev-Skill-Unslop | 12 | 2026-11-27 | off-topic | The Dev Skill Reborn | README fetched via gh api, keyword-scanned |
| https://github.com/aws-samples/sample-ai-powered-product-catalog | 12 | 2026-11-27 | off-topic | This sample project demonstrates an AI-powered solution that transforms simple product pho | README fetched via gh api, keyword-scanned |
| https://github.com/noahjonesx/MarkovModel | 12 | 2026-11-27 | off-topic | Markov Text Generation Problem Description The Infinite Monkey Theorem1 (IFT) says that if | README fetched via gh api, keyword-scanned |
| https://github.com/retextjs/retext-quotes | 12 | 2026-11-27 | off-topic | plugin to check quotes and apostrophes | README fetched via gh api, keyword-scanned |
| https://github.com/tns-research/slopcheck-fr | 12 | 2026-11-27 | off-topic | Repère les tics d'écriture IA dans vos textes en français et propose une correction. Déter | README fetched via gh api, keyword-scanned |
| https://github.com/mah-claude/anti-slop-website-prompts | 11 | 2026-11-27 | off-topic | 15 free art-directed website build-prompts + an anti-slop design SKILL.md for Lovable, Bol | README fetched via gh api, keyword-scanned |
| https://github.com/ItsRealAJ/Anti-Slop-Frontend-Skill | 11 | 2026-11-27 | off-topic | AJ.on.AI Anti-Slop frontend skill | README fetched via gh api, keyword-scanned |
| https://github.com/Octember/stupify | 11 | 2026-11-27 | off-topic | anti-slop code reviewer | README fetched via gh api, keyword-scanned |
| https://github.com/beavis07/slop-detector | 11 | 2026-11-27 | off-topic | AI Slop to detect AI Slop | README fetched via gh api, keyword-scanned |
| https://github.com/DanielT777/sieve | 11 | 2026-11-27 | off-topic | Filter AI slop before it hits your codebase. A structured human review workflow for AI-gen | README fetched via gh api, keyword-scanned |
| https://github.com/leeguooooo/stop-slop-zh | 11 | 2026-11-27 | off-topic | 消除中文 AI 写作痕迹的 Claude Skill：拆排比三件套、去名词化、换抽象主语为具体细节。灵感来自 hardikpandya/stop-slop。 | README fetched via gh api, keyword-scanned |
| https://github.com/ervin-mo/humanizar-es | 11 | 2026-11-27 | off-topic | Local AI text humanizer for Spanish & English, built on controlled experiments: a base mod | README fetched via gh api, keyword-scanned |
| https://github.com/Voightxyz/voight-sdk | 11 | 2026-11-27 | off-topic | Observability for AI coding agents and LLM apps: hooks for Claude Code and Cursor, Codex s | README fetched via gh api, keyword-scanned |
| https://github.com/adamhollett/retext-usage | 11 | 2026-11-27 | off-topic | Warn about incorrect English usage with retext | README fetched via gh api, keyword-scanned |
| https://github.com/cm2435/slopcop | 11 | 2026-11-27 | off-topic | Fast Python linter for catching LLM-generated anti-patterns. Written in Rust, built on tre | README fetched via gh api, keyword-scanned |
| https://github.com/daniperez/vale-python-package | 11 | 2026-11-27 | off-topic | Install 📝 Vale (grammar & style check tool ) in 🐍 Python environments. Package available a | README fetched via gh api, keyword-scanned |
| https://github.com/elastic/vale-rules | 11 | 2026-11-27 | off-topic | Elastic Docs' style guide rules for the Vale linter | README fetched via gh api, keyword-scanned |
| https://github.com/howshannon/slop-cop | 11 | 2026-11-27 | off-topic | Audit, grade, and rewrite generic AI-slop patterns in prose, social posts, UI/design, and  | README fetched via gh api, keyword-scanned |
| https://github.com/retextjs/retext-syntax-mentions | 11 | 2026-11-27 | off-topic | plugin to classify @mentions as syntax, not natural language | README fetched via gh api, keyword-scanned |
| https://github.com/tushargugnani/awesome-black-friday-for-developers | 10 | 2026-11-27 | off-topic | Awesome Black Friday and Cyber Monday deals for developers and designers. Curated, no AI s | README fetched via gh api, keyword-scanned |
| https://github.com/behzadsp/humanized-writing-skill | 10 | 2026-11-27 | off-topic | Agent-agnostic skill for writing natural, humanized, SEO-focused articles and blog content | README fetched via gh api, keyword-scanned |
| https://github.com/TidyFactor/Marketing | 10 | 2026-11-27 | off-topic | Marketing, Psychological Growth Engine & Anti-Slop Content Suite | README fetched via gh api, keyword-scanned |
| https://github.com/NorbertBodziony/biome-anti-slop | 10 | 2026-11-27 | off-topic | Opinionated Biome GritQL rules for rejecting low-evidence TypeScript patterns | README fetched via gh api, keyword-scanned |
| https://github.com/TinyFrontier/anti-slop-py | 10 | 2026-11-27 | off-topic | A deterministic Python linter that catches AI coding agents silencing type checkers withou | README fetched via gh api, keyword-scanned |
| https://github.com/jhuse25/anti-slop-design-skills | 10 | 2026-11-27 | off-topic | Anti-slop design skills for AI: stop AI slop in UIs, slide decks, and documents. Claude Co | README fetched via gh api, keyword-scanned |
| https://github.com/closuretxt/st-deslopper | 10 | 2026-11-27 | off-topic | ST Extension for removing standard "slopped" prose from live responses and chat history. | README fetched via gh api, keyword-scanned |
| https://github.com/rephrasyai/rephrasy-skills | 10 | 2026-11-27 | off-topic | Free content skills for AI agents. Humanize AI text, keep your keywords intact, ship agenc | README fetched via gh api, keyword-scanned |
| https://github.com/codewithasnari/nongeneric | 10 | 2026-11-27 | off-topic | Anti-slop design + GSAP motion skill pack for AI coding agents, with an 82-rule UI detecto | README fetched via gh api, keyword-scanned |
| https://github.com/pengchenghaoche51/turnitin0_skill | 10 | 2026-11-27 | off-topic | Codex / Claude Code skill for Turnitin AI detection, similarity checking, and AI text huma | README fetched via gh api, keyword-scanned |
| https://github.com/diaiq/claude-skill-humanizer | 10 | 2026-11-27 | off-topic | Free Claude Code skill to humanize AI-generated text. Bypass GPTZero, Turnitin, and other  | README fetched via gh api, keyword-scanned |
| https://github.com/evelynyaxueke/anti-ai-writing-kit-zh | 10 | 2026-11-27 | off-topic | 可定制、可维护的 agentic 中文去 AI 味写作系统，用于写作、编辑、改写、润色和审稿。 | README fetched via gh api, keyword-scanned |
| https://github.com/vale-cli/agent-tools | 10 | 2026-11-27 | off-topic | ✨ Agent skills, an edit-time linting hook, and the Vale CMS MCP server ,  Vale, the prose l | README fetched via gh api, keyword-scanned |
| https://github.com/JoodasCode/SlopWatch | 10 | 2026-11-27 | off-topic | SlopWatch is a Model Context Protocol (MCP) server that provides AI accountability tools.  | README fetched via gh api, keyword-scanned |
| https://github.com/cnfjlhj/writing-anti-ai | 9 | 2026-11-27 | off-topic | A bilingual guide to removing common AI-writing patterns while preserving author voice wit | README fetched via gh api, keyword-scanned |
| https://github.com/agent-sh/deslop | 9 | 2026-11-27 | off-topic | AI slop cleanup with minimal diffs and behavior preservation | README fetched via gh api, keyword-scanned |
| https://github.com/mreflow/ai-slop-detector | 9 | 2026-11-27 | off-topic | Experimental video AI indicator detector for YouTube, Instagram, TikTok, X, and uploads. R | README fetched via gh api, keyword-scanned |
| https://github.com/ginuerzh/go-slope-one | 9 | 2026-11-27 | off-topic | A simple implementation of the weighted slope one algorithm in golang for item-based colla | README fetched via gh api, keyword-scanned |
| https://github.com/fucheng2004/SlopeGuard | 9 | 2026-11-27 | off-topic | SlopeGuard: Towards Generalizable AI-Generated Image Detection via Radial Spectral Slope G | README fetched via gh api, keyword-scanned |
| https://github.com/KamiOrz/stop-slop-zh | 9 | 2026-11-27 | off-topic | 面向中文写作的 Agent Skill：消除 AI 味、翻译腔、大厂黑话与套路句式，交付一针见血的人话中文。 | README fetched via gh api, keyword-scanned |
| https://github.com/dixon2004/ai-humanizer | 9 | 2026-11-27 | off-topic | AI Humanizer is a free, open-source tool that rewrites AI-generated text to sound more nat | README fetched via gh api, keyword-scanned |
| https://github.com/aievolutionpl/social-motion-agent | 9 | 2026-11-27 | off-topic | AI-assisted films, websites and UI motion with Kinetic Film, HyperFrames, Style Atlas and  | README fetched via gh api, keyword-scanned |
| https://github.com/retextjs/retext-contractions | 9 | 2026-11-27 | off-topic | plugin to check apostrophes in elided contractions | README fetched via gh api, keyword-scanned |
| https://github.com/textlint-rule/textlint-rule-rousseau | 9 | 2026-11-27 | off-topic | textlint rule check english sentence using rousseau | README fetched via gh api, keyword-scanned |
| https://github.com/krrish175-byte/ai-slop-guardian | 8 | 2026-11-27 | off-topic | GitHub App to detect and label AI-generated slop in PRs, issues, and comments | README fetched via gh api, keyword-scanned |
| https://github.com/Kinue72/OnigiriDeX | 8 | 2026-11-27 | off-topic | AI SLOP, AT YOUR OWN RISK | README fetched via gh api, keyword-scanned |
| https://github.com/drm-collab/stop-slop | 8 | 2026-11-27 | off-topic | Remove AI writing patterns from prose. Scores on 5 dimensions, rewrites to sound human. Cl | README fetched via gh api, keyword-scanned |
| https://github.com/cuongducle/viet-humanize | 8 | 2026-11-27 | off-topic | Skill cho AI coding agent: biên tập văn tiếng Việt bỏ dấu văn AI ,  danh mục dấu hiệu có ng | README fetched via gh api, keyword-scanned |
| https://github.com/AUAggy/deslop | 8 | 2026-11-27 | off-topic | Rewrites AI-generated prose into clear technical writing. Removes slop vocabulary, padding | README fetched via gh api, keyword-scanned |
| https://github.com/cdrcthv/deslop | 8 | 2026-11-27 | off-topic | Stop AI slop before it hits your PR. Agent skill + commands for small, human-reviewable co | README fetched via gh api, keyword-scanned |
| https://github.com/sanjeevafk/ai-slop-detector | 8 | 2026-11-27 | off-topic | AI Slop Detector is a privacy-first browser extension that locally detects AI-generated im | README fetched via gh api, keyword-scanned |
| https://github.com/limleesol/stop-slop-ko | 8 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/textlint-rule/textlint-rule-spellchecker | 8 | 2026-11-27 | off-topic | textlint rule to check spellings with native spellchecker | README fetched via gh api, keyword-scanned |
| https://github.com/textlint-ja/textlint-rule-no-filler | 8 | 2026-11-27 | off-topic | 「ええと」「あの」「まあ」などのフィラー（つなぎ表現）を禁止するtextlintルール | README fetched via gh api, keyword-scanned |
| https://github.com/textlint-rule/textlint-rule-pattern | 8 | 2026-11-27 | off-topic | A textlint rule that checks by RegExp patterns. | README fetched via gh api, keyword-scanned |
| https://github.com/zainulabedeen123/UnSlop.Design- | 8 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/claudiusararu/unslop-ui-skill | 8 | 2026-11-27 | off-topic | Stop your AI building generic, AI-looking UI. An anti-slop design skill + a catalog of ~10 | README fetched via gh api, keyword-scanned |
| https://github.com/Gbelsalvador/ValentineAI | 8 | 2026-11-27 | off-topic | Intelligence Artificielle de Compagnie Émotionnelle | README fetched via gh api, keyword-scanned |
| https://github.com/appydam/valence-ai | 8 | 2026-11-27 | off-topic | AI workforce that run your business autonomously | README fetched via gh api, keyword-scanned |
| https://github.com/dunckr/retext-overuse | 8 | 2026-11-27 | off-topic | Check words for overuse with retext | README fetched via gh api, keyword-scanned |
| https://github.com/johannth/google-docs-writing-companion | 8 | 2026-11-27 | off-topic | An experiment to see if it is possible to implement a Hemmingway App style prose linter as | README fetched via gh api, keyword-scanned |
| https://github.com/lyleg/write-good-web | 8 | 2026-11-27 | off-topic | A simple web interface to Write Good | README fetched via gh api, keyword-scanned |
| https://github.com/EventideMiles/eventide-quill | 7 | 2026-11-27 | off-topic | A feedback-first writing assistant for Obsidian. Get thoughtful, async critique on your no | README fetched via gh api, keyword-scanned |
| https://github.com/seulkikaang/writing-deslop | 7 | 2026-11-27 | off-topic | AI Writing Deslop - Detect and fix 11 AI writing slop patterns in Korean/English prose. Cl | README fetched via gh api, keyword-scanned |
| https://github.com/Wattson-Law/avoid-over-ai-writing-skill | 7 | 2026-11-27 | off-topic | A Codex skill for reducing AI-generated writing patterns and turning drafts into clear, de | README fetched via gh api, keyword-scanned |
| https://github.com/gretchenfitze/anti-slop | 7 | 2026-11-27 | off-topic | Agent skills that keep AI-written TypeScript and React code in check: measure which anti-s | README fetched via gh api, keyword-scanned |
| https://github.com/Ivy-Apps/deslop-docs | 7 | 2026-11-27 | off-topic | The TypeScript architecture linter. You write rules in 5 lines of YAML, Deslop enforces th | README fetched via gh api, keyword-scanned |
| https://github.com/zdresearch/p3n | 7 | 2026-11-27 | off-topic | p3n, the AI pen: open-source writing skills (deslop, editorial, humanize, ai-detector) and | README fetched via gh api, keyword-scanned |
| https://github.com/avikbal-dm/anti-ai-writing-claude-skill | 7 | 2026-11-27 | off-topic | Humanize AI writing so it reads like a person wrote it. Removes AI tells, forces real spec | README fetched via gh api, keyword-scanned |
| https://github.com/Zeng-xiangkai/humanizer-document-zh | 7 | 2026-11-27 | off-topic | 一个 Claude Code Skill，用于识别并移除 LLM 生成论文的典型痕迹。基于知乎高赞回答（最高 757 赞）、Wikipedia "Signs of AI writi | README fetched via gh api, keyword-scanned |
| https://github.com/kasperg/symfony-propel-slope-one-recommendations-plugin | 7 | 2026-11-27 | off-topic | Collaborative filtering for symfony based on Slope One algorithmns | README fetched via gh api, keyword-scanned |
| https://github.com/textlint-rule/textlint-rule-ginger | 7 | 2026-11-27 | off-topic | textlint rule to check your English grammar with Ginger Proofreading | README fetched via gh api, keyword-scanned |
| https://github.com/givery-technology/textlint-rule-preset-track | 7 | 2026-11-27 | off-topic | textlint rule for CODEPREP | README fetched via gh api, keyword-scanned |
| https://github.com/PyPie-Studio/unslop-windows | 7 | 2026-11-27 | off-topic | Reclaim your Windows from Microslop. Standalone PowerShell tool to unslop and debloat: dis | README fetched via gh api, keyword-scanned |
| https://github.com/alphagov/gds-vale-styles | 7 | 2026-11-27 | off-topic | The GDS content style guide codified as Vale config files | README fetched via gh api, keyword-scanned |
| https://github.com/deniseli/StrunkAndWhiteLinter | 7 | 2026-11-27 | off-topic | English writing style linter applying rules from Strunk and White's Elements of Style | README fetched via gh api, keyword-scanned |
| https://github.com/helios-live/filament-feature-showcase | 7 | 2026-11-27 | off-topic | A beautiful Filament plugin that displays a version changelog modal with an always-accessi | README fetched via gh api, keyword-scanned |
| https://github.com/retextjs/retext-redundant-acronyms | 7 | 2026-11-27 | off-topic | plugin to check for redundant acronyms (such as ATM machine to ATM) | README fetched via gh api, keyword-scanned |
| https://github.com/testthedocs/18F | 7 | 2026-11-27 | off-topic | A Vale linter style that replicates the 18F style guide | README fetched via gh api, keyword-scanned |
| https://github.com/despoth/antislop-meter | 6 | 2026-11-27 | off-topic | Антислопометр ,  измерение нейрослоповости сайтов: 164 критерия по 11 осям, шкала 0-10. Ски | README fetched via gh api, keyword-scanned |
| https://github.com/rudra496/awesome-ai-humanizers | 6 | 2026-11-27 | off-topic | 🤖→✍️ A curated list of AI text humanizer tools, AI detection tools, research papers, and r | README fetched via gh api, keyword-scanned |
| https://github.com/AntonioSpagnol/UI-Deslopify-Skill | 6 | 2026-11-27 | off-topic | Cursor Agent Skill: audit vibe-coded UIs, grill-me intake, replace slop with 21st.dev comp | README fetched via gh api, keyword-scanned |
| https://github.com/The-Swarm-Corporation/slop-detector | 6 | 2026-11-27 | off-topic | Slop Detector is an agent-powered GitHub Actions workflow that acts as an automated code q | README fetched via gh api, keyword-scanned |
| https://github.com/LanNguyenSi/agent-dx | 6 | 2026-11-27 | off-topic | Monorepo workshop for agent-development tooling: orchestrator-workflow and okf-kit ship on | README fetched via gh api, keyword-scanned |
| https://github.com/kyaukyuai/stop-slop-ja | 6 | 2026-11-27 | off-topic | Remove AI writing patterns from Japanese prose. Japanese-localized derivative of hardikpan | README fetched via gh api, keyword-scanned |
| https://github.com/wdkang123/stop-slop-zh | 6 | 2026-11-27 | off-topic | Chinese LLM writing Skill for reducing predictable AI prose patterns without changing fact | README fetched via gh api, keyword-scanned |
| https://github.com/sapegin/textlint-rule-apostrophe | 6 | 2026-11-27 | off-topic | Textlint rule to check correct apostrophe usage | README fetched via gh api, keyword-scanned |
| https://github.com/boudra/unslop | 6 | 2026-11-27 | off-topic | Slash-command skill for Claude Code and Codex that reviews and de-slops AI-generated code. | README fetched via gh api, keyword-scanned |
| https://github.com/CORDEX-be2/ValEnsPy | 6 | 2026-11-27 | off-topic | A Python package to Validate Ensembles of gridded model data | README fetched via gh api, keyword-scanned |
| https://github.com/Felicious/odoo-vale-linter | 6 | 2026-11-27 | off-topic | Create a linter based on our custom style guide for writing documentation at Odoo | README fetched via gh api, keyword-scanned |
| https://github.com/HeyItsGilbert/vale-agentic | 6 | 2026-11-27 | off-topic | Detect and offer alternatives to communal words (which are often biased against). | README fetched via gh api, keyword-scanned |
| https://github.com/LeonardHolter/Valentine-pip3-package | 6 | 2026-11-27 | off-topic | A pip3 package that asks your crush to be your valentine  | README fetched via gh api, keyword-scanned |
| https://github.com/SETT-Centre-Data-and-AI/Valediction | 6 | 2026-11-27 | off-topic | Valediction is a lightweight data validation package that supports generation, import, and | README fetched via gh api, keyword-scanned |
| https://github.com/SediraYasser20/sinceerly-humanize-ai-slop | 6 | 2026-11-27 | off-topic | Chrome extension that humanizes AI-written emails ,  removes em dashes, adds natural imperf | README fetched via gh api, keyword-scanned |
| https://github.com/alexwhin/cmai | 6 | 2026-11-27 | off-topic | ⚡️ cmai ,  commits that write themselves. Multi-provider support, rule enforcement, secret  | README fetched via gh api, keyword-scanned |
| https://github.com/igdigitallab/cardloop | 6 | 2026-11-27 | off-topic | Your AI dev team on your own server, steered from your phone. Every kanban card runs a cod | README fetched via gh api, keyword-scanned |
| https://github.com/kropp/intellij-proselint | 6 | 2026-11-27 | off-topic | IntelliJ plugin for Proselint | README fetched via gh api, keyword-scanned |
| https://github.com/samueldong-us/Realtime-Hololens-Retexturing | 6 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/stat1xxx/AnyPS5-Claude---AI-Powered-PS5-to-PC-Game-Porting | 6 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/wooorm/retext-english | 6 | 2026-11-27 | off-topic | Moved | README fetched via gh api, keyword-scanned |
| https://github.com/zerok/remark-lint-write-good | 6 | 2026-11-27 | off-topic | Wrapper for write-good that integrates it into remark-lint. | README fetched via gh api, keyword-scanned |
| https://github.com/mayankjain1815-commits/AI-Slop-Detector | 5 | 2026-11-27 | off-topic | End-to-end implementation of an AI writing detector. | README fetched via gh api, keyword-scanned |
| https://github.com/Harrypatria/tastemaker | 5 | 2026-11-27 | off-topic | The anti-slop design layer for AI coding agents | README fetched via gh api, keyword-scanned |
| https://github.com/zero-click/avoid-ai-writing-zh | 5 | 2026-11-27 | off-topic | 不要写出AI味的文章 - 中文版 | README fetched via gh api, keyword-scanned |
| https://github.com/doxe0x/deslop | 5 | 2026-11-27 | off-topic | Audit and rewrite text so it stops reading like AI. Specificity, position, and rhythm over | README fetched via gh api, keyword-scanned |
| https://github.com/cursedcoder/deslopify | 5 | 2026-11-27 | off-topic | DeSlopify ,  Codebase LLM-Friction Analyzer. Measure how much of an LLM's context window yo | README fetched via gh api, keyword-scanned |
| https://github.com/lakshitha-dev/ai-humanizer-skill | 5 | 2026-11-27 | off-topic | Claude skill: humanize AI text to pass AI detectors (GPTZero, Originality, Turnitin, Pangr | README fetched via gh api, keyword-scanned |
| https://github.com/liuxiaobai8868/ai-slop-detector | 5 | 2026-11-27 | off-topic | 多语言 AI 味检测与去 AI 化工具集 · Multilingual AI-slop detector & de-slopping toolkit (zh/en/es/ar/hi | README fetched via gh api, keyword-scanned |
| https://github.com/ross-walpole/SlopProx | 5 | 2026-11-27 | off-topic | AI Slop Filter. Detect and filter AI-generated content in your browser. | README fetched via gh api, keyword-scanned |
| https://github.com/dunkbing/steam-slop-filter | 5 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/Arpit-Khandelwal/jev-linkedin-slop-filter | 5 | 2026-11-27 | off-topic | Slams a BAIT, CORP or BRAG stamp onto LinkedIn engagement-bait, judged live by Jev (TypeSa | README fetched via gh api, keyword-scanned |
| https://github.com/Wakelock/uSloplist | 5 | 2026-11-27 | off-topic | Anti-AI filter list and ruleset for uBlacklist and uBlock Origin. | README fetched via gh api, keyword-scanned |
| https://github.com/sahilkargutkar/web-ai-slop | 5 | 2026-11-27 | off-topic | An Agent Skill to filter out generic AI-generated design patterns, visual clichés, copywri | README fetched via gh api, keyword-scanned |
| https://github.com/Julz7727/Stop-Slop-v3 | 5 | 2026-11-27 | off-topic | v3 of the positive-routing anti-slop skill. Integrates WikiProject AI Cleanup's pattern ca | README fetched via gh api, keyword-scanned |
| https://github.com/sohantanna/stop-slop-spanish | 5 | 2026-11-27 | off-topic | Skill para quitar los rasgos de IA de textos en español, con cobertura de todas las varied | README fetched via gh api, keyword-scanned |
| https://github.com/textlint-ja/textlint-rule-no-mixed-zenkaku-and-hankaku-alphabet | 5 | 2026-11-27 | off-topic | 全角と半角アルファベットの混在をチェックするtextlintルール | README fetched via gh api, keyword-scanned |
| https://github.com/Vuk97/unslop | 5 | 2026-11-27 | off-topic | Kill AI slop in agent writing. Skill + hooks that make Claude, Codex, and Grok write like  | README fetched via gh api, keyword-scanned |
| https://github.com/deliverwebsite/unslop | 5 | 2026-11-27 | off-topic | Stop your AI coding agent from shipping interfaces that look AI-generated. One playbook in | README fetched via gh api, keyword-scanned |
| https://github.com/dbohdan/unslop | 5 | 2026-11-27 | off-topic | My work for the AI-generated short story contest | README fetched via gh api, keyword-scanned |
| https://github.com/AyanTouqeer/ValencePack | 5 | 2026-11-27 | off-topic | Production-ready sustainability compliance app featuring multimodal packaging extraction,  | README fetched via gh api, keyword-scanned |
| https://github.com/Xalalau/Map-Retexturizer | 5 | 2026-11-27 | off-topic | Change the look of your Garry's Mod maps any way you want, on the fly! | README fetched via gh api, keyword-scanned |
| https://github.com/bastien-gallay/lucid-lint | 5 | 2026-11-27 | off-topic | A cognitive accessibility linter for prose. Bilingual EN/FR. CI-native. | README fetched via gh api, keyword-scanned |
| https://github.com/blue-tomato/use-retext | 5 | 2026-11-27 | off-topic | 🔐 A small, modern react state managment system using hooks. | README fetched via gh api, keyword-scanned |
| https://github.com/hata6502/textlint-rule-en-spell | 5 | 2026-11-27 | off-topic | A textlint rule to check English spelling. The dictionary is included.  | README fetched via gh api, keyword-scanned |
| https://github.com/moddayz/retexture | 5 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/satob/textlint-rule-english-paper | 5 | 2026-11-27 | off-topic | Textlint rule for English papers. | README fetched via gh api, keyword-scanned |
| https://github.com/textlint-rule/textlint-rule-en-capitalization | 5 | 2026-11-27 | off-topic | textlint rule that check capitalization in english text. | README fetched via gh api, keyword-scanned |
| https://github.com/zeropaper/vale | 5 | 2026-11-27 | off-topic | This package basically downloads the matching version of the vale binary for your system ( | README fetched via gh api, keyword-scanned |
| https://github.com/opencodeiiita/Blob | 4 | 2026-11-27 | off-topic | Bring your own api key AI slop | README fetched via gh api, keyword-scanned |
| https://github.com/dhanji4U/skills | 4 | 2026-11-27 | off-topic | Curated Agent skills for AI coding assistants. Anti-AI writing patterns and more. | README fetched via gh api, keyword-scanned |
| https://github.com/sskripnikov/antislop-skill | 4 | 2026-11-27 | off-topic | Russian anti-slop editing skill: structural audit, marker dictionaries, rhythm analysis, f | README fetched via gh api, keyword-scanned |
| https://github.com/ericzakariasson/deslop | 4 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/xingpt88/deslop | 4 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/jobieri/menschlich-skill | 4 | 2026-11-27 | off-topic | Claude-Skill: KI-Texte so überarbeiten, dass sie menschlich klingen (DE/EN, nach Wikipedia | README fetched via gh api, keyword-scanned |
| https://github.com/zachary-satterly/scruffy | 4 | 2026-11-27 | off-topic | AI Slop detector | README fetched via gh api, keyword-scanned |
| https://github.com/rbilgil/slop-detector | 4 | 2026-11-27 | off-topic | Slop detector Chrome extension for X and LinkedIn | README fetched via gh api, keyword-scanned |
| https://github.com/sivaprasadreddy/yt-slop-detector-chrome-extn | 4 | 2026-11-27 | off-topic | YouTube AI Slop Detector Chrome Extension | README fetched via gh api, keyword-scanned |
| https://github.com/tasarren/x-anti-slop | 4 | 2026-11-27 | off-topic | Personal regular-expression filters for X. TypeScript extension for Firefox and Chromium b | README fetched via gh api, keyword-scanned |
| https://github.com/Nkasi-e/slop-guard | 4 | 2026-11-27 | off-topic | SlopGuard is a “static AI reviewer” for VS Code-compatible editors (VS Code, Cursor, Antig | README fetched via gh api, keyword-scanned |
| https://github.com/davertor/jev-slop-guard | 4 | 2026-11-27 | off-topic | Jev Slop Guard ,  a Chrome extension that scores and stamps AI slop on your X and LinkedIn  | README fetched via gh api, keyword-scanned |
| https://github.com/YM2132/PR_guard | 4 | 2026-11-27 | off-topic | An LLM based GitHub Action to protect your repo against code slop | README fetched via gh api, keyword-scanned |
| https://github.com/dkneeland/agentic-guardrails | 4 | 2026-11-27 | off-topic | Modular markdown workflow templates to keep AI coding agents from shipping sloppy code. Ca | README fetched via gh api, keyword-scanned |
| https://github.com/IlyaChv/stop-slop-ru | 4 | 2026-11-27 | off-topic | Два скилла для работы с русским текстом: проверка на следы ИИ и письмо с нуля | README fetched via gh api, keyword-scanned |
| https://github.com/kn1cht/textlint-rule-use-si-units | 4 | 2026-11-27 | off-topic | Textlint rule to always use International System of Units (SI). | README fetched via gh api, keyword-scanned |
| https://github.com/imMamdouhaboammar/unslop-preflight | 4 | 2026-11-27 | off-topic | 23-gate design quality enforcer for AI coding agents ,  autopilot CLI that blocks generic U | README fetched via gh api, keyword-scanned |
| https://github.com/vbergeron/unslop | 4 | 2026-11-27 | off-topic | ASD-STE100 mechanical prose linter | README fetched via gh api, keyword-scanned |
| https://github.com/Leeksov/unslopper | 4 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/TerribleWalrus/Unslopies | 4 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/bberka/unslop-skills | 4 | 2026-11-27 | off-topic | Agent skills that find and remove AI slop in docs, UI, commit messages, tests, and TypeScr | README fetched via gh api, keyword-scanned |
| https://github.com/Aadarshttech/ai-research-paper-humanizer | 4 | 2026-11-27 | off-topic | The ultimate system prompt for AI assistants (Cursor, Claude, Antigravity) to write and re | README fetched via gh api, keyword-scanned |
| https://github.com/bharadwaj-pendyala/papa | 4 | 2026-11-27 | off-topic | Hemingway-style readability linter for Markdown docs. CLI, GitHub Action with PR annotatio | README fetched via gh api, keyword-scanned |
| https://github.com/emacs-straight/flymake-proselint | 4 | 2026-11-27 | off-topic | Mirror of the flymake-proselint package from GNU ELPA, current as of 2026-11-27 | README fetched via gh api, keyword-scanned |
| https://github.com/inprojectspl/conventional-commits | 4 | 2026-11-27 | off-topic | Claude Code skill that automatically enforces Conventional Commits v1.0.0 for all git comm | README fetched via gh api, keyword-scanned |
| https://github.com/kurawal-creative/commit-lint-gen | 4 | 2026-11-27 | off-topic | A CLI tool that lints and generates commit messages following the Conventional Commits sta | README fetched via gh api, keyword-scanned |
| https://github.com/old-school-kid/RoboISM-OpenCV-sess | 4 | 2026-11-27 | off-topic | Session on OpenCv in RoboISM the robotics and AI club of IIT-ISM, Dhanbad. | README fetched via gh api, keyword-scanned |
| https://github.com/samosad/ai-commit-hook | 4 | 2026-11-27 | off-topic | 🤖 A git hook that adds Co-authored-by: Claude to every commit. Because your AI adoption KP | README fetched via gh api, keyword-scanned |
| https://github.com/sarahlwelton/sarahlwelton.github.io | 4 | 2026-11-27 | off-topic | The home of the Couchbase Vale Style guide | README fetched via gh api, keyword-scanned |
| https://github.com/testthedocs/PlainLanguage | 4 | 2026-11-27 | off-topic |  A Vale linter style that replicates the PlainLanguage style guide  | README fetched via gh api, keyword-scanned |
| https://github.com/the-mentor/no-ai-attribution | 4 | 2026-11-27 | off-topic | Hook plugin for Claude Code, Codex CLI, Copilot CLI, and Qoder that blocks AI attribution  | README fetched via gh api, keyword-scanned |
| https://github.com/milesoncken/longtail | 3 | 2026-11-27 | off-topic | Research-backed AI humanizer for Claude. Built on SlopShape (arXiv:2609.15369), which foun | README fetched via gh api, keyword-scanned |
| https://github.com/chaseleantj/litmus | 3 | 2026-11-27 | off-topic | Train a personalized AI writing detector based on samples of your own writing | README fetched via gh api, keyword-scanned |
| https://github.com/conorbronsdon/avoid-ai-writing-mcp | 3 | 2026-11-27 | off-topic | Local, deterministic MCP server for auditing AI-writing patterns | README fetched via gh api, keyword-scanned |
| https://github.com/mrvsubstack/Slop-Filter | 3 | 2026-11-27 | off-topic | A skill that strips out AI-sounding patterns and makes writing feel natural and human.🤖❌ | README fetched via gh api, keyword-scanned |
| https://github.com/richyrach/antislop | 3 | 2026-11-27 | off-topic | A guide your AI reads before it designs or writes a UI, so the result is not one everybody | README fetched via gh api, keyword-scanned |
| https://github.com/itsc0c0/the-ultimate-antislop-md | 3 | 2026-11-27 | off-topic | lets prevent the AI making slops together | README fetched via gh api, keyword-scanned |
| https://github.com/phcodesage/anti-slop-atlas | 3 | 2026-11-27 | off-topic | Curated atlas of skills, MCP servers & design references that stop Claude Code, Codex, Mus | README fetched via gh api, keyword-scanned |
| https://github.com/Aleph-000/awesome-humanizer-zh | 3 | 2026-11-27 | off-topic | 面向自然中文表达的人工写作风格提示词 | README fetched via gh api, keyword-scanned |
| https://github.com/ulfaslak/opus-smell | 3 | 2026-11-27 | off-topic | Find out which turns of phrase an AI writer overuses, by comparing against text written be | README fetched via gh api, keyword-scanned |
| https://github.com/PENGLEI8686/witt-humanize-writing | 3 | 2026-11-27 | off-topic | Humanize AI writing workflow / 人味AI写作工作流 | README fetched via gh api, keyword-scanned |
| https://github.com/Pipluppp/spangram | 3 | 2026-11-27 | off-topic | Demo to run model from https://arxiv.org/html/2605.19516v1 on "humanizing" AI text that pa | README fetched via gh api, keyword-scanned |
| https://github.com/hayattcodes/Slop-Detector | 3 | 2026-11-27 | off-topic | Slop Detector-  A Chrome extension and CLI tool that identifies generic, AI-templated UI p | README fetched via gh api, keyword-scanned |
| https://github.com/GVonB/slope-search | 3 | 2026-11-27 | off-topic | A web application allowing users to search, filter, and favorite ski resorts around the wo | README fetched via gh api, keyword-scanned |
| https://github.com/alexzomai/slop-block | 3 | 2026-11-27 | off-topic | Chrome extension that filters your YouTube feed by plain-language smart tags. An AI decisi | README fetched via gh api, keyword-scanned |
| https://github.com/0x1Adi/SlopGuard | 3 | 2026-11-27 | off-topic | Detects AI-hallucinated package dependencies and supply chain attacks. | README fetched via gh api, keyword-scanned |
| https://github.com/JeevanThandi/SlopGuard-Swift | 3 | 2026-11-27 | off-topic | CRAP (Change Risk Anti-Patterns) guardrail for Swift / iOS ,  finds complex, undertested co | README fetched via gh api, keyword-scanned |
| https://github.com/chrisryugj/nmsw | 3 | 2026-11-27 | off-topic | no more slop words: 한국어 AI 슬롭 말투 게이트 (Claude Code 훅) | README fetched via gh api, keyword-scanned |
| https://github.com/kartikkabadi/stop-slop | 3 | 2026-11-27 | off-topic | Cursor hook that replies 'tldr' to wordy agents ,  burn the 'Claudish' backscroll | README fetched via gh api, keyword-scanned |
| https://github.com/elalber2000/stop_slop | 3 | 2026-11-27 | off-topic | A chrome extension to avoid slop websites (fasttext + custom feats) | README fetched via gh api, keyword-scanned |
| https://github.com/dascanfe/stop-slop-it | 3 | 2026-11-27 | off-topic | Skill per Claude che toglie l'odore di AI dai testi in italiano. Versione italiana di stop | README fetched via gh api, keyword-scanned |
| https://github.com/Gawg-AI/stop-slop-cn | 3 | 2026-11-27 | off-topic | 去除AI生成中文文本的机械味, , 适用于方案、文档、报告、邮件、文章、通知等任何中文写作场景。基于 stop-slop 框架为中文从零重写。 | README fetched via gh api, keyword-scanned |
| https://github.com/IkunLeBron/git-clone-https-github.com-hardikpandya-stop-slop | 3 | 2026-11-27 | off-topic | https://github.com/hardikpandya/stop-slop | README fetched via gh api, keyword-scanned |
| https://github.com/magitek-telescope/textlint-rule-detect-bad-chars | 3 | 2026-11-27 | off-topic | TextLint rule for detect U+0008 | README fetched via gh api, keyword-scanned |
| https://github.com/sapountzis/Unslop | 3 | 2026-11-27 | off-topic | A Web Feed That Deserves You | README fetched via gh api, keyword-scanned |
| https://github.com/shafry00/unslop | 3 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/ElsiKora/Commitizen-Plugin-Commitlint-AI | 3 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/WebDevStudios/slop-stopper | 3 | 2026-11-27 | off-topic | Checks content submitted by non-admin users for AI-generated phrases and flags posts for a | README fetched via gh api, keyword-scanned |
| https://github.com/anchildress1/rai-lint | 3 | 2026-11-27 | off-topic | Dual-language linter for Responsible AI commit footers ,  shared logic for Node (commitlint | README fetched via gh api, keyword-scanned |
| https://github.com/armstrongl/rulebound | 3 | 2026-11-27 | off-topic | Generate static style guide websites from Vale linting packages. | README fetched via gh api, keyword-scanned |
| https://github.com/digitalocean/vale-package | 3 | 2026-11-27 | off-topic | A Vale-compatible implementation of the DigitalOcean and Product Docs Style Guides. | README fetched via gh api, keyword-scanned |
| https://github.com/ekandreas/valet-deploy | 3 | 2026-11-27 | off-topic | Support package for deploying Valet develop environments for Laravel and WordPress/Bedrock | README fetched via gh api, keyword-scanned |
| https://github.com/for-all-dev/forensics | 3 | 2026-11-27 | off-topic | Static analysis + LLM-judge explorer for auditing slop-generated Lean 4 specs and proofs | README fetched via gh api, keyword-scanned |
| https://github.com/g4s8/gitlint-action | 3 | 2026-11-27 | off-topic | Git lint GitHub action | README fetched via gh api, keyword-scanned |
| https://github.com/lerarussia/valeria-ai-art-skills | 3 | 2026-11-27 | off-topic | Open AI-art skills for visual language development and curatorial applications. | README fetched via gh api, keyword-scanned |
| https://github.com/loclv/mm | 3 | 2026-11-27 | off-topic | mm is a Rust rewrite of the MichaelCurrin/auto-commit-msg logic with:  Copying AI Agent ch | README fetched via gh api, keyword-scanned |
| https://github.com/m-czernek/vale-spec | 3 | 2026-11-27 | off-topic | A spec file for errata-ai/vale packaged by COPR | README fetched via gh api, keyword-scanned |
| https://github.com/miqcie/deirdre | 3 | 2026-11-27 | off-topic | An agent plugin/skill that reviews prose like Deirdre McCloskey: Economical Writing rules  | README fetched via gh api, keyword-scanned |
| https://github.com/spectrocloud/spectro-vale-pkg | 3 | 2026-11-27 | off-topic | A custom Vale package containing rules and standards that adhere to the Spectro Cloud Styl | README fetched via gh api, keyword-scanned |
| https://github.com/stacksjs/gitlint | 3 | 2026-11-27 | off-topic | Minimal & fast Git commit message linting & formatting. | README fetched via gh api, keyword-scanned |
| https://github.com/testthedocs/CockroachDB | 3 | 2026-11-27 | off-topic | A Vale linter style that replicates the CockroachDB style guide | README fetched via gh api, keyword-scanned |
| https://github.com/testthedocs/The-Economist | 3 | 2026-11-27 | off-topic |  A Vale linter style that replicates the Economist style guide  | README fetched via gh api, keyword-scanned |
| https://github.com/textlint-rule/textlint-rule-en-max-word-count | 3 | 2026-11-27 | off-topic | textlint rule that specify the maximum word count of a sentence. | README fetched via gh api, keyword-scanned |
| https://github.com/textlint-rule/textlint-rule-proselint | 3 | 2026-11-27 | off-topic | Proselint wrapper for textlint. | README fetched via gh api, keyword-scanned |
| https://github.com/vero-code/valetudo-ai | 3 | 2026-11-27 | off-topic | AI-powered medical assistant that provides fast, source-based health answers with filters  | README fetched via gh api, keyword-scanned |
| https://github.com/Ahmad170412/OffQuill | 2 | 2026-11-27 | off-topic | Browser-native, on-device text processing - scrub watermarks, strip AI-isms, paraphrase. C | README fetched via gh api, keyword-scanned |
| https://github.com/AryanAliPro/antislop | 2 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/shiza2xx/focusantislop | 2 | 2026-11-27 | off-topic | Antislop Windows focus monitor | README fetched via gh api, keyword-scanned |
| https://github.com/LiTiL-Labs/antislop | 2 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/lazymaniac/antislop | 2 | 2026-11-27 | off-topic | Attempt to deslopify AI agents | README fetched via gh api, keyword-scanned |
| https://github.com/antislopslopclub/antislopslop.club | 2 | 2026-11-27 | off-topic | 🚀✨🔥⚡🎯📦🛠️🔧💡🤝📄📝🌟🧠🔒🛡️📊📈🎨🧪🗺️🙏❤️✅🎉 | README fetched via gh api, keyword-scanned |
| https://github.com/Storreslara/AntiSlop | 2 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/jfscoertzen/AntiSlopScan | 2 | 2026-11-27 | off-topic | It combines independent architecture analysis with installed static-analysis tools, produc | README fetched via gh api, keyword-scanned |
| https://github.com/P1tak4s/avoid-ai-writing | 2 | 2026-11-27 | off-topic | Claude Code skill: audit and rewrite prose in English or Lithuanian to remove AI writing p | README fetched via gh api, keyword-scanned |
| https://github.com/Brandon689/best-ai-humanizer | 2 | 2026-11-27 | off-topic | Awesome list of best AI Humanizers | README fetched via gh api, keyword-scanned |
| https://github.com/costrict-plugins-repo/github-trending-story-deslop | 2 | 2026-11-27 | off-topic | costrict-plugins mirror of github-trending-story-deslop (auto-generated, do not edit) | README fetched via gh api, keyword-scanned |
| https://github.com/h3h/chrome-slop-detector | 2 | 2026-11-27 | off-topic | Put them in your chrome://settings/searchEngines | README fetched via gh api, keyword-scanned |
| https://github.com/vamsipavanmahesh/ai-slop-detector | 2 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/siliconsnark/ai-slop-detector | 2 | 2026-11-27 | off-topic | A reusable prompt checklist for detecting AI slop in chatbot output, summaries, plans, and | README fetched via gh api, keyword-scanned |
| https://github.com/SylphAI-Inc/jev-slop-detector | 2 | 2026-11-27 | off-topic | Chrome extension + local relay that labels X posts with a Jev (TypeSafe) hype-over-substan | README fetched via gh api, keyword-scanned |
| https://github.com/libragik/AI-Slop-Detector-Pro | 2 | 2026-11-27 | off-topic | AI Slop Detector Pro - Agentic Deepfake & AI Video Intelligence Forensic Detector | README fetched via gh api, keyword-scanned |
| https://github.com/zSofisticated/ai-slop-detector-gem | 2 | 2026-11-27 | off-topic | Reviews any draft for AI slop by writing where the point is fine but it's dressed up as a  | README fetched via gh api, keyword-scanned |
| https://github.com/stefkotidis-prog/ai-slop-detector-java | 2 | 2026-11-27 | off-topic | Java AST static analyzer for detecting AI-generated code patterns | README fetched via gh api, keyword-scanned |
| https://github.com/Noxlie/pr-slop-filter | 2 | 2026-11-27 | off-topic | Stop AI slop PRs before they waste your time. Detect AI-generated pull requests with 3-lay | README fetched via gh api, keyword-scanned |
| https://github.com/e-dard/slopeone | 2 | 2026-11-27 | off-topic | slopeone implements the Slope One Collaborative Filtering algorithm. | README fetched via gh api, keyword-scanned |
| https://github.com/bwedirhan/pear-desktop-ai-slop-filter | 2 | 2026-11-27 | off-topic | Community blacklist and local plugin for filtering AI-generated music in Pear Desktop | README fetched via gh api, keyword-scanned |
| https://github.com/SparksMcGhee/kirin-bot | 2 | 2026-11-27 | off-topic | Fighting bot-slop with bot-filters  | README fetched via gh api, keyword-scanned |
| https://github.com/tweakyourpc/Slop-Scrubber | 2 | 2026-11-27 | off-topic | Deterministic local content filtering for feed cards and sponsored/native-ad content | README fetched via gh api, keyword-scanned |
| https://github.com/pkarstaedt/linkedin-ai-filter | 2 | 2026-11-27 | off-topic | A Chrome extension that helps you remove AI slop from your LinkedIn feed.  | README fetched via gh api, keyword-scanned |
| https://github.com/metin-korkmaz/sgnl | 2 | 2026-11-27 | off-topic | Signal extraction engine ,  filters AI slop from web content | README fetched via gh api, keyword-scanned |
| https://github.com/Gerg0Vagyok/google-ai-slop-cleaner | 2 | 2026-11-27 | off-topic | An extension that adds specific terms from Google search queries to filter as much AI slop | README fetched via gh api, keyword-scanned |
| https://github.com/airtaxi/frontend-slop-guard | 2 | 2026-11-27 | off-topic | Agent skill that stops the ten AI slop-UI tells in any interface: gradient abuse, rainbow  | README fetched via gh api, keyword-scanned |
| https://github.com/sadsfae/sloprails | 2 | 2026-11-27 | off-topic | guard rails for that sloppin | README fetched via gh api, keyword-scanned |
| https://github.com/trisouro/slop-guard | 2 | 2026-11-27 | off-topic | Anti-AI-slop rules, portable lint checks, and a scanner for discovering new patterns. Stop | README fetched via gh api, keyword-scanned |
| https://github.com/xiangshang2004/anti-slop-guard | 2 | 2026-11-27 | off-topic | Explicitly activated, user-sovereign guardrails for academic AI work | README fetched via gh api, keyword-scanned |
| https://github.com/vcheckk/ai-slop-guard | 2 | 2026-11-27 | off-topic | GitHub Action that detects low-quality AI-generated PRs and issues by analyzing actual con | README fetched via gh api, keyword-scanned |
| https://github.com/mohamedgame/stop-slop | 2 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/oknehcvark/stop-slop-ru | 2 | 2026-11-27 | off-topic | Скилл для Claude Code и Codex: убирает следы ИИ из русских текстов и интерфейсов, цвета не | README fetched via gh api, keyword-scanned |
| https://github.com/Ches-ctrl/stop-slop-improved | 2 | 2026-11-27 | off-topic | Stop Slop Improved: removes AI writing patterns from prose. Builds on hardikpandya/stop-sl | README fetched via gh api, keyword-scanned |
| https://github.com/pakco77/sloptrim-cn | 2 | 2026-11-27 | off-topic | 中文 AI 文风 Linter：本地扫描中文 AI 腔，只修命中句，保留事实与立场，不把文章洗成白开水。架构移植自 sloptrim，模式库面向中文互联网写作重写。 | README fetched via gh api, keyword-scanned |
| https://github.com/tbhb/vale-ears | 2 | 2026-11-27 | off-topic | A Vale style package for validating requirements written in EARS (Easy Approach to Require | README fetched via gh api, keyword-scanned |
| https://github.com/renanburn/gororoba | 2 | 2026-11-27 | off-topic | Linter de voz pt-BR. Aponta slop de IA por eixo, igual ESLint aponta codigo. Nao detecta a | README fetched via gh api, keyword-scanned |
| https://github.com/damian-buho/textlint-rule-ukraine | 2 | 2026-11-27 | off-topic | textlint rule that flags inappropriate transliterations of Ukrainian place and person name | README fetched via gh api, keyword-scanned |
| https://github.com/guruguruman/textlint-rule-readable-kanji-balance-ja | 2 | 2026-11-27 | off-topic | textlint rule balancing Kanji with Hiragana and Katakana (Japanese ) | README fetched via gh api, keyword-scanned |
| https://github.com/eclipse-che/che-docs-vale-style | 2 | 2026-11-27 | off-topic | Vale style for Eclipse Che Documentation and related projects | README fetched via gh api, keyword-scanned |
| https://github.com/AbolfazlTafakori/no-attribution | 2 | 2026-11-27 | off-topic | Keep AI assistant attribution out of your git history ,  a Claude Code skill and a commit-m | README fetched via gh api, keyword-scanned |
| https://github.com/ElMoha943/valenvrc_package_listing | 2 | 2026-11-27 | off-topic | valenvrc's vrchat package listing | README fetched via gh api, keyword-scanned |
| https://github.com/KSP-RO/FASA-Retexture | 2 | 2026-11-27 | off-topic | FASA Retexture to replace "Kerbal States" with "United States" on parts | README fetched via gh api, keyword-scanned |
| https://github.com/KawsarAhmad43/valen | 2 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/YourAKShaw/conventional-commits-framework | 2 | 2026-11-27 | off-topic | 📜 Agent skill for complete, atomic, co-authored Conventional Commits. Every field filled,  | README fetched via gh api, keyword-scanned |
| https://github.com/alaminXpro/valentine | 2 | 2026-11-27 | off-topic | This is a Flutter application that presents a playful and interactive Valentine's Day prop | README fetched via gh api, keyword-scanned |
| https://github.com/atareao/valet-ai | 2 | 2026-11-27 | off-topic | Alfred Life Operating System | README fetched via gh api, keyword-scanned |
| https://github.com/ayahohner/proseclean | 2 | 2026-11-27 | off-topic | Deterministic checks for English prose, aimed at the habits of LLM-written text. | README fetched via gh api, keyword-scanned |
| https://github.com/bencromwell/irwell | 2 | 2026-11-27 | off-topic | Irwell is a Vale package containing a British English dictionary. | README fetched via gh api, keyword-scanned |
| https://github.com/dlhck/strip-clanker-attribution | 2 | 2026-11-27 | off-topic | Strip Cursor, Claude, and Codex attribution from commit messages. Built for husky commit-m | README fetched via gh api, keyword-scanned |
| https://github.com/dylan-k/hedgeclipper | 2 | 2026-11-27 | off-topic | A Vale linter style that clips overly cautious words and phrases from your writing | README fetched via gh api, keyword-scanned |
| https://github.com/emacsmirror/flymake-proselint | 2 | 2026-11-27 | off-topic | Flymake backend for proselint | README fetched via gh api, keyword-scanned |
| https://github.com/minodevss/no-co-author | 2 | 2026-11-27 | off-topic | Claude Code plugin that blocks Co-authored-by lines in git commit messages | README fetched via gh api, keyword-scanned |
| https://github.com/naiyerasif/Prim | 2 | 2026-11-27 | off-topic | A Vale-compatible prose style for non-native English speakers | README fetched via gh api, keyword-scanned |
| https://github.com/oursky/gitlint-bot | 2 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/rendeiro/de-slop | 2 | 2026-11-27 | off-topic | Remove AI-tell patterns from writing. A Claude skill with a taboo list of banned vocabular | README fetched via gh api, keyword-scanned |
| https://github.com/rohennes/vale-asciidoc | 2 | 2026-11-27 | off-topic | Vale package for validating Asciidoc markup | README fetched via gh api, keyword-scanned |
| https://github.com/rsksmart/docs-style-guide | 2 | 2026-11-27 | off-topic | This repository contains the documentation and the Vale rules for the Rootstock documentat | README fetched via gh api, keyword-scanned |
| https://github.com/sca075/Python-package-valetudo-map-parser | 2 | 2026-11-27 | off-topic | Library to Covert Valetudo's Vacuums Json data in a PIL image. | README fetched via gh api, keyword-scanned |
| https://github.com/shailesh17/agentic-oss-starter | 2 | 2026-11-27 | off-topic | 🚀 Production-ready GitHub template repository for 100% AI-native open-source development w | README fetched via gh api, keyword-scanned |
| https://github.com/testthedocs/JQuery | 2 | 2026-11-27 | off-topic |  A Vale linter style that replicates the JQuery style guide  | README fetched via gh api, keyword-scanned |
| https://github.com/testthedocs/Linode | 2 | 2026-11-27 | off-topic |  A Vale linter style that replicates the Linode style guide  | README fetched via gh api, keyword-scanned |
| https://github.com/testthedocs/MailChimp | 2 | 2026-11-27 | off-topic |  A Vale linter style that replicates the MailChimp style guide  | README fetched via gh api, keyword-scanned |
| https://github.com/testthedocs/OpenStack | 2 | 2026-11-27 | off-topic |  A Vale linter style that replicates the OpenStack style guide  | README fetched via gh api, keyword-scanned |
| https://github.com/vale-cli/vale-snap | 2 | 2026-11-27 | off-topic | The Snap package for Vale. | README fetched via gh api, keyword-scanned |
| https://github.com/gvsg-rs/removing-ai-isms | 1 | 2026-11-27 | off-topic | Claude skill that removes the structural, lexical, and tonal tells of machine-written pros | README fetched via gh api, keyword-scanned |
| https://github.com/crftsmnd/Hermes_humanize | 1 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/kuaizengji/video-note-skill | 1 | 2026-11-27 | off-topic | Agent skill: turn a video into a Chinese single-file HTML study note (keyframes, summaries | README fetched via gh api, keyword-scanned |
| https://github.com/harlankilstein/ai-writing-detector | 1 | 2026-11-27 | off-topic | AI Writing Pattern Detector with Google Docs Integration | README fetched via gh api, keyword-scanned |
| https://github.com/maxbov1/antislop | 1 | 2026-11-27 | off-topic | Audit websites for product fit, personality, credibility, UX, accessibility, and AI-genera | README fetched via gh api, keyword-scanned |
| https://github.com/OneSpiral/awesome-ai-humanizer | 1 | 2026-11-27 | off-topic | Curated list of AI text humanizer tools: free/paid, academic-focused, privacy notes, prici | README fetched via gh api, keyword-scanned |
| https://github.com/MoerAI/awesome-ai-humanizer | 1 | 2026-11-27 | off-topic | Curated, country-by-country list of AI writing humanizer skills: make AI text read like na | README fetched via gh api, keyword-scanned |
| https://github.com/zolipx/awesome-ai-writing | 1 | 2026-11-27 | off-topic | Curated open-source AI novel, AI writing, storytelling, and text humanization projects | README fetched via gh api, keyword-scanned |
| https://github.com/Niket22seth/AI-Writting-App | 1 | 2026-11-27 | off-topic | This the OPENAI based site where you correct your grammar and it checks spelling and phras | README fetched via gh api, keyword-scanned |
| https://github.com/salaxad/humanize-ai-text | 1 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/cammycurry/humanize-ai-text-pypi | 1 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/coinluu/humanize-ai-text-skill | 1 | 2026-11-27 | off-topic | Agent-ready skill for humanizing AI-generated Chinese text with platform adaptation, prote | README fetched via gh api, keyword-scanned |
| https://github.com/adminnsg3/AIChecker | 1 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/kevin0818-lxd/Humanizer | 1 | 2026-11-27 | off-topic | Humanize AI-text to bypass turnitin and improve language diversity. | README fetched via gh api, keyword-scanned |
| https://github.com/JakeGrayson/https-orbitwebtools.github.io-Free-Unlimited-Humanize-AI-Text-Bypass-Turnitin-2025- | 1 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/brutasse/llm-cliche-highlighter-extension | 1 | 2026-11-27 | off-topic | LLM Cliché Highlighter - browser extension | README fetched via gh api, keyword-scanned |
| https://github.com/grahamhoyes/pre-commit-forbid-ai-writing | 1 | 2026-11-27 | off-topic | pre-commit hook to detect and reject signs of AI writing | README fetched via gh api, keyword-scanned |
| https://github.com/PotentiallyHuman/suno-slop-detector | 1 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/urjitupadhya/SlopGuard | 1 | 2026-11-27 | off-topic | AI content quality detector that scores human oversight, not AI authorship. 10 signals · 3 | README fetched via gh api, keyword-scanned |
| https://github.com/alizahh-7/SlopGuard- | 1 | 2026-11-27 | off-topic | Supply-chain firewall for AI-written code: catches hallucinated (slopsquatted), typosquatt | README fetched via gh api, keyword-scanned |
| https://github.com/adrianmikula/SlopGuard | 1 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/radu-popescu/SlopeGuard | 1 | 2026-11-27 | off-topic | SlopeGuard is a cross-platform mobile application built with .NET MAUI that monitors skiin | README fetched via gh api, keyword-scanned |
| https://github.com/RADHIKA281005/SlopGuard | 1 | 2026-11-27 | off-topic | SlopGuard for Git (specifically as a GitHub App / Git Integration) is an automated reposit | README fetched via gh api, keyword-scanned |
| https://github.com/Chiragwego/SlopeGuard | 1 | 2026-11-27 | off-topic | AI-enabled landslide early warning system combining seismic signal analysis, environmental | README fetched via gh api, keyword-scanned |
| https://github.com/Rayzmax/SlopeGuard | 1 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/Harshit-2407/SlopeGuard-AI | 1 | 2026-11-27 | off-topic | AI-powered landslide early warning system for North Eastern India | README fetched via gh api, keyword-scanned |
| https://github.com/Olafcio1/SlopList | 1 | 2026-11-27 | off-topic | 🗑️ 𝐁𝐥𝐨𝐜𝐤𝐢𝐧𝐠 𝐀𝐈 𝐬𝐥𝐨𝐩 from your view on the internet. | README fetched via gh api, keyword-scanned |
| https://github.com/TheMrMilchmann/spotify-slop-list | 1 | 2026-11-27 | off-topic | A curated list of AI slop "artists" on Spotify. | README fetched via gh api, keyword-scanned |
| https://github.com/Dforgeek/StopSlop | 1 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/veldica/prose-linter | 1 | 2026-11-27 | off-topic | A deterministic style-contract engine and AI-writing audit library for high-quality Englis | README fetched via gh api, keyword-scanned |
| https://github.com/eddmpython/hanlint | 1 | 2026-11-27 | off-topic | 한국어 글쓰기 검사 도구. Korean prose linter for Markdown: translationese, noun piles, double passiv | README fetched via gh api, keyword-scanned |
| https://github.com/fzxlyd/humandraft | 1 | 2026-11-27 | off-topic | Open writing workbench for composing, auditing, and rewriting AI-assisted drafts with less | README fetched via gh api, keyword-scanned |
| https://github.com/elasticpath/textlint-rule-no-dead-relative-link | 1 | 2026-11-27 | off-topic | This is a textlint rule that validates links in markdown documents | README fetched via gh api, keyword-scanned |
| https://github.com/craftcms/textlint-rule-linkable-params | 1 | 2026-11-27 | off-topic | Custom textlint rule for allowing lowercase variations of terms when linked. | README fetched via gh api, keyword-scanned |
| https://github.com/IQTLabs/textlint-rule-one-sentence-per-line | 1 | 2026-11-27 | off-topic | A fixable textlint rule to add a line break after each sentence | README fetched via gh api, keyword-scanned |
| https://github.com/soulim/vale-aws | 1 | 2026-11-27 | off-topic | AWS style for Vale prose linter | README fetched via gh api, keyword-scanned |
| https://github.com/adamsharifc/sidewalk | 1 | 2026-11-27 | off-topic | Vale package containing LibreOffice's American English dictionary. | README fetched via gh api, keyword-scanned |
| https://github.com/thomaslrw/UserClimb | 1 | 2026-11-27 | off-topic | Free, open source MCP connector and Claude Skill that makes AI write content ideas, hooks  | README fetched via gh api, keyword-scanned |
| https://github.com/3xqwe/gitLinter | 1 | 2026-11-27 | off-topic | School project  | README fetched via gh api, keyword-scanned |
| https://github.com/AHTTOH/anti-korean-ai-slop | 1 | 2026-11-27 | off-topic | A Claude skill for eliminating unnatural Korean AI writing, translationese, and repetitive | README fetched via gh api, keyword-scanned |
| https://github.com/Adi-ty/GitLint-Wizard | 1 | 2026-11-27 | off-topic | Bash-based Git commit message enforcer with auto-versioning and emoji support | README fetched via gh api, keyword-scanned |
| https://github.com/Bipin-24/docs-style-guard | 1 | 2026-11-27 | off-topic | Automated writing-standards enforcement for documentation ,  turn your style guide into a c | README fetched via gh api, keyword-scanned |
| https://github.com/BrickDesignerNL/Valera-AI | 1 | 2026-11-27 | off-topic | System prompt for coding agent | README fetched via gh api, keyword-scanned |
| https://github.com/Catvert/sharethis | 1 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/DrHongos/opinologos-v2 | 1 | 2026-11-27 | off-topic | a complete rewrite of opinologos co-authored by claude | README fetched via gh api, keyword-scanned |
| https://github.com/Gzuwkj/gitlint-template | 1 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/Karn/shrinkwrap | 1 | 2026-11-27 | off-topic | Simple PDF compression inspired by Lightweight PDF, co-authored by Claude-4-Sonnet | README fetched via gh api, keyword-scanned |
| https://github.com/NaNIsaac/uncredit | 1 | 2026-11-27 | off-topic | Remove AI co-author credits (Co-Authored-By: Claude/Copilot/...) from git history | README fetched via gh api, keyword-scanned |
| https://github.com/Oktosha/codam-inception-tutorial | 1 | 2026-11-27 | off-topic | Tutorial for completing Inception task at Codam. Co-authored by Claude Code. | README fetched via gh api, keyword-scanned |
| https://github.com/Puricons/ai-italian-deslop | 1 | 2026-11-27 | off-topic | AI Italian deslopification ,  keep your Italian text human. Linter CLI that detects and fix | README fetched via gh api, keyword-scanned |
| https://github.com/aizikov/ValentinAizikov | 1 | 2026-11-27 | off-topic | Config files for my GitHub profile. | README fetched via gh api, keyword-scanned |
| https://github.com/apify/vale-rules | 1 | 2026-11-27 | off-topic | Canonical Vale rules for the Apify writing style guide | README fetched via gh api, keyword-scanned |
| https://github.com/aschbacd/gitlint-action | 1 | 2026-11-27 | off-topic | :octocat: GitHub Action to lint commits, branches, and pull requests | README fetched via gh api, keyword-scanned |
| https://github.com/bubonicfred/proselint-us-gb | 1 | 2026-11-27 | off-topic | Module for Proselint that checks for American English spellings and suggests British Engli | README fetched via gh api, keyword-scanned |
| https://github.com/ca1ebd/agent-attribution-blocker | 1 | 2026-11-27 | off-topic | pre-commit hooks that block Claude Code attribution trailers in commits/pushes | README fetched via gh api, keyword-scanned |
| https://github.com/carlosboeing/copydesk | 1 | 2026-11-27 | off-topic | A cross-harness prose gate for AI agents | README fetched via gh api, keyword-scanned |
| https://github.com/coopnorge/vale-coop | 1 | 2026-11-27 | off-topic | Vale Style Package for Coop | README fetched via gh api, keyword-scanned |
| https://github.com/cwilvx/lex | 1 | 2026-11-27 | off-topic | A crypto trade calculator. Co-authored by Claude code | README fetched via gh api, keyword-scanned |
| https://github.com/davmatjo/gitlint-action | 1 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/edouard-claude/slopcut | 1 | 2026-11-27 | off-topic | Chaque post LinkedIn résumé en une phrase, 100 % en local avec Gemini Nano. Gratuit, fait  | README fetched via gh api, keyword-scanned |
| https://github.com/enikakis/cleanmsg | 1 | 2026-11-27 | off-topic | Remove AI attribution lines (Co-Authored-By: Claude, Copilot, Cursor...) or any text from  | README fetched via gh api, keyword-scanned |
| https://github.com/ericnieves109-spec/ValeAI-Android | 1 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/flyingrobots/colorful-language | 1 | 2026-11-27 | off-topic | Make English prose light up like code: local, deterministic part-of-speech highlighting an | README fetched via gh api, keyword-scanned |
| https://github.com/foundriesio/fio-style | 1 | 2026-11-27 | off-topic | Style Guide Rules for use with Vale Linter | README fetched via gh api, keyword-scanned |
| https://github.com/hugocruzlfc/vite-react-typescript-eslint-airbnb | 1 | 2026-11-27 | off-topic | Base project setup configurations for Vite+React+Typescript+Vitest with Eslint Airbnb opti | README fetched via gh api, keyword-scanned |
| https://github.com/kuangzhongwen/GitLintPluginPackager | 1 | 2026-11-27 | off-topic | 每次 git commit 都会通过 git hooks 触发 Lint 检查。检查结果会以 TXT 格式输出到项目根目录下，如果有问题，则会触发 git reset 命令回滚提交 | README fetched via gh api, keyword-scanned |
| https://github.com/madzak/vim-proselint | 1 | 2026-11-27 | off-topic | plugin enabled vim proselint | README fetched via gh api, keyword-scanned |
| https://github.com/min2hi/ai-harness-template | 1 | 2026-11-27 | off-topic | Professional AI Harness + DevOps starter: Commitlint, Gitleaks, CI/CD, ADR, Branch Protect | README fetched via gh api, keyword-scanned |
| https://github.com/mirandazhaoai/twitter-digest | 1 | 2026-11-27 | off-topic | Automated Twitter timeline scraper with AI-powered theme analysis. Co-Authored-By: Claude  | README fetched via gh api, keyword-scanned |
| https://github.com/newbdez33/no-claude-coauthor | 1 | 2026-11-27 | off-topic | Global Git hooks that reject unwanted Claude Code attribution before commit. | README fetched via gh api, keyword-scanned |
| https://github.com/riceissa/vim-proselint | 1 | 2026-11-27 | off-topic | A proselint compiler for Vim | README fetched via gh api, keyword-scanned |
| https://github.com/stakater/vale-package | 1 | 2026-11-27 | off-topic | Stakater Vale Package | README fetched via gh api, keyword-scanned |
| https://github.com/terria1020/kafka-gui-tool | 1 | 2026-11-27 | off-topic | kafka-gui-tool(Co-Authored by Claude Code) | README fetched via gh api, keyword-scanned |
| https://github.com/testthedocs/Homebrew | 1 | 2026-11-27 | off-topic | A Vale style that replicates the Homebrew style guide | README fetched via gh api, keyword-scanned |
| https://github.com/verndale/ai-commit | 1 | 2026-11-27 | off-topic | AI-assisted conventional commits with bundled commitlint ,  one install, aligned rules | README fetched via gh api, keyword-scanned |
| https://github.com/wikimedia-research/Discovery-Search-Test-PhraseSlopSwap | 1 | 2026-11-27 | off-topic | Analysis of phrase slop A/B/C test (slop slot of 0 vs 1 vs 2) | README fetched via gh api, keyword-scanned |
| https://github.com/writerslogic/bluepencil | 1 | 2026-11-27 | off-topic | Prose analysis for writers: echoes, repeats, rhythm, dialogue, readability, and more | README fetched via gh api, keyword-scanned |
| https://github.com/ya8282/commit-cleaner-hook | 1 | 2026-11-27 | off-topic | Git hook and Claude Code plugin that strips AI attribution lines from commits and PRs | README fetched via gh api, keyword-scanned |
| https://github.com/zkoppert/validate-style-action | 1 | 2026-11-27 | off-topic | Reusable GitHub Action that lints Markdown files and PR bodies for a set of personal writi | README fetched via gh api, keyword-scanned |
| https://github.com/zulily/gitlint | 1 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/ratacat/ai-isms | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/EricSpencer00/deslopify | 0 | 2026-11-27 | off-topic | remove AI-generated -isms from your emails, website designs, or "slop-grenades" | README fetched via gh api, keyword-scanned |
| https://github.com/Maeno1/marp-toolkit | 0 | 2026-11-27 | off-topic | Marp theme CSS and an anti-AI-isms knowledge base for Japanese business slides. | README fetched via gh api, keyword-scanned |
| https://github.com/mrfedha/ai-detector-part-1 | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/rajatslakhina/ai-text-provenance-article-demo | 0 | 2026-11-27 | off-topic | Swift provenance ledger for AI-generated text in iOS apps: who chose the words, what a wat | README fetched via gh api, keyword-scanned |
| https://github.com/palesandlovu/AI-Generated-Text-Detection-Tool-Using-Machine-Learning | 0 | 2026-11-27 | off-topic | AI-generated text detector built from scratch in Python: Logistic Regression (AdaGrad), Pe | README fetched via gh api, keyword-scanned |
| https://github.com/alcyonecraft/academic-agent-starter | 0 | 2026-11-27 | off-topic | Zero-dependency academic De-AI prose linter & starter agent skill (MIT) by Alcyone. | README fetched via gh api, keyword-scanned |
| https://github.com/AliMa3s/AiWritingDetector | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/yiweicheng111/no | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/pdtosky/ai-writing-detector | 0 | 2026-11-27 | off-topic | AI writing detector and revision helper for Korean web novel drafts | README fetched via gh api, keyword-scanned |
| https://github.com/Christian-T-256/ai-writing-detector | 0 | 2026-11-27 | off-topic | A deterministic linter that catches common AI-writing tells before customer-facing copy sh | README fetched via gh api, keyword-scanned |
| https://github.com/Salween-Group/ai-writing-detector | 0 | 2026-11-27 | off-topic | AI writing detector scoring tool | README fetched via gh api, keyword-scanned |
| https://github.com/pharisjohnson/ai-writing-detector | 0 | 2026-11-27 | off-topic | Pattern-level AI writing detection and rewriting tool | README fetched via gh api, keyword-scanned |
| https://github.com/nakim12/ai-writing-detector | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/Ss9k/AI-Writing-Detector | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/pratyaksh12/AI-Writing-Detector | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/rabbymirza/Ai-writing-detector | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/jeffonelson/ai-writing-detector | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/pjhansi2001/ai-writing-detector | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/Tanbir-Ahm/ai-writing-detector | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/s1mra9/AI-writing-detector | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/gstavya/ai-writing-detector | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/moelbanaq/ai-writing-detector | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/mild-rgb/ai-writing-detector | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/harlankilstein/ai-writing-detector-backend | 0 | 2026-11-27 | off-topic | ai-writing-detector-backend | README fetched via gh api, keyword-scanned |
| https://github.com/calebsamuel1026-blip/claude-ai-writing-detector | 0 | 2026-11-27 | off-topic | A Claude Code subagent and Python lint that block AI-sounding copy and AI-looking design b | README fetched via gh api, keyword-scanned |
| https://github.com/RashmikaD2001/AI-Writing-Detector-Solution | 0 | 2026-11-27 | off-topic | Solution for build your own AI Writing Detector | README fetched via gh api, keyword-scanned |
| https://github.com/arawrr1004/Scribo-AI-Writing-Detector | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/ai-writing-detector/ai-writing-detector.github.io | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/khairul-me/GenChecker-The-AI-Writing-Detector | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/lolo8304/coding-challenge-113-AI-writing-detector | 0 | 2026-11-27 | off-topic | This challenge is to build your own AI writing detector that analyses text and determines  | README fetched via gh api, keyword-scanned |
| https://github.com/hari-pudusseri/aidetector | 0 | 2026-11-27 | off-topic | Telltale: AI writing detector on Cloudflare Workers | README fetched via gh api, keyword-scanned |
| https://github.com/jporcenaluk/antislop-labs | 0 | 2026-11-27 | off-topic | This holds example projects for the antislop workshops that can be forked for further work | README fetched via gh api, keyword-scanned |
| https://github.com/MadiBlh/localpwd | 0 | 2026-11-27 | off-topic | Test antislop | README fetched via gh api, keyword-scanned |
| https://github.com/mulqizamzam/dsh-antislop | 0 | 2026-11-27 | off-topic | dsh-antislop | README fetched via gh api, keyword-scanned |
| https://github.com/davidfrsy/portfolio-neobrutalism | 0 | 2026-11-27 | off-topic | Learn antislop | README fetched via gh api, keyword-scanned |
| https://github.com/Tazthevoidpenguin/MASM_x64 | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/rishikeshydv/antislop | 0 | 2026-11-27 | off-topic | Detect and eliminate generic AI-generated patterns ("slop") across natural language. | README fetched via gh api, keyword-scanned |
| https://github.com/wavedevgit/antislop | 0 | 2026-11-27 | off-topic | Detect common AI generated website habits in source files and rendered pages. | README fetched via gh api, keyword-scanned |
| https://github.com/matejch/antislop | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/evandotdev/antislop | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/REDFOX1899/antislop | 0 | 2026-11-27 | off-topic | AntiSlop ,  Multimodal Visual Frontend Design-Engineering Studio powered by Gemini 4, OKLCH | README fetched via gh api, keyword-scanned |
| https://github.com/DORIDORIDORI25/antislop | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/nielwyn/antislop | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/syronzhell/Antislop | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/ghobrilpierre-cpu/avoid-ai-writing | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/salexandr0s/avoid-ai-writing | 0 | 2026-11-27 | off-topic | Standalone Avoid AI Writing skill package with headline specificity guidance | README fetched via gh api, keyword-scanned |
| https://github.com/kfouche184-dotcom/avoid-ai-writing | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/prembpatel27-ship-it/git-clone-https-github.com-conorbronsdon-avoid-ai-writing-.claude-skills-avoid-ai-writing | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/codebeat/avoid-ai-writing-app | 0 | 2026-11-27 | off-topic | Burn $avoid tokens on Solana to audit your text for AI writing patterns | README fetched via gh api, keyword-scanned |
| https://github.com/mkapyrin/avoid-ai-writing-ru | 0 | 2026-11-27 | off-topic | Russian adaptation of avoid-ai-writing: audit and rewrite Russian text to remove AI patter | README fetched via gh api, keyword-scanned |
| https://github.com/icimik/avoid-ai-writing-zh | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/crystallized-lu/avoid-ai-writing-lu | 0 | 2026-11-27 | off-topic | Luxembourgish (Lëtzebuergesch) avoid-ai-writing skill ,  flag French/German calques, loanwo | README fetched via gh api, keyword-scanned |
| https://github.com/Remyyyyyl/avoid-ai-writing-es | 0 | 2026-11-27 | off-topic | Skill para auditar y reescribir prosa en español y quitar patrones de escritura de IA, con | README fetched via gh api, keyword-scanned |
| https://github.com/kzhigalov-dev/avoid-ai-writing-ru | 0 | 2026-11-27 | off-topic | Русскоязычная адаптация Avoid AI Writing: редактура текстов, дипломов, ВКР и курсовых с со | README fetched via gh api, keyword-scanned |
| https://github.com/costrict-plugins-repo/github-trending-avoid-ai-writing | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/paulhicks91/avoid-ai-writing-tropes-plugin | 0 | 2026-11-27 | off-topic | Skills-only ChatGPT and Codex plugin for revising generic AI-associated writing mannerisms | README fetched via gh api, keyword-scanned |
| https://github.com/costrict-plugins-repo/wshobson-claude-code-workflows-avoid-ai-writing | 0 | 2026-11-27 | off-topic | costrict-plugins mirror of wshobson-claude-code-workflows-avoid-ai-writing (auto-generated | README fetched via gh api, keyword-scanned |
| https://github.com/amritpariyar/ai-writing-signs | 0 | 2026-11-27 | off-topic | Check prose for signs of machine-generated writing, edit them out, or avoid them while dra | README fetched via gh api, keyword-scanned |
| https://github.com/the-ai-entrepreneur-ai-hub/awesome-ai-humanizer-tools | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/roybballb/-awesome-academic-humanizers-2026 | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/roybballb/awesome-academic-humanizers-2026 | 0 | 2026-11-27 | off-topic | Empirical Multi-Detector AI Evaluation Benchmark (Turnitin, GPTZero, CopyLeaks) & Adversar | README fetched via gh api, keyword-scanned |
| https://github.com/monaa-research/awesome-academic-humanizers-2026 | 0 | 2026-11-27 | off-topic | Curated benchmark suite and leaderboard for academic text humanizers ,  daily CI/CD benchma | README fetched via gh api, keyword-scanned |
| https://github.com/omds-chat/awesome-dsc-humanize-asset | 0 | 2026-11-27 | off-topic | A community-contributed collection of asset packs for dsc-humanize users to import. | README fetched via gh api, keyword-scanned |
| https://github.com/s04/awesome-anti-slop | 0 | 2026-11-27 | off-topic | Skills, prompts, tools and references for writing: anti-slop editing, copywriting, article | README fetched via gh api, keyword-scanned |
| https://github.com/cyanney4/Authentic | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/realcaps04/HumanizerbyCaps.ai | 0 | 2026-11-27 | off-topic | Humanize AI writing with HumanizerbyCaps.ai | README fetched via gh api, keyword-scanned |
| https://github.com/rmadiraju1000/HumanizerSkill | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/Manolis8/claude-skills | 0 | 2026-11-27 | off-topic | Claude Code skills: humanize AI writing in your own voice, cold outreach, AI-agent ROI led | README fetched via gh api, keyword-scanned |
| https://github.com/dhruvagarwal7017-lab/Claude-humanizer | 0 | 2026-11-27 | off-topic | Humanizes AI text | README fetched via gh api, keyword-scanned |
| https://github.com/Anurag-1902/human-voice | 0 | 2026-11-27 | off-topic | Humanized ai text | README fetched via gh api, keyword-scanned |
| https://github.com/Houcem0/Free-HumanizerAI-Assistant | 0 | 2026-11-27 | off-topic | Humanize AI Text | README fetched via gh api, keyword-scanned |
| https://github.com/powertechnaija/humanizer | 0 | 2026-11-27 | off-topic | humanize AI text | README fetched via gh api, keyword-scanned |
| https://github.com/mufasa250/humanizer | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/ophielel/humanize-ai-text | 0 | 2026-11-27 | off-topic | Remove AI-generated text's artificial patterns and add authentic human imperfections | README fetched via gh api, keyword-scanned |
| https://github.com/vishalarora22/Humanize-AI-Text | 0 | 2026-11-27 | off-topic | Technical guide and Chrome extension to identify, clean, and strip claude watermark | README fetched via gh api, keyword-scanned |
| https://github.com/Houcem0/Humanizer-AI-Text- | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/parasite-e/humanize-ai-text | 0 | 2026-11-27 | off-topic | AI-generated text indistinguishable from human writing. | README fetched via gh api, keyword-scanned |
| https://github.com/Ravi-Ranjan-tech/Humanize-ai-text- | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/abdelilah-elaziri/Humanize-AI-Text | 0 | 2026-11-27 | off-topic | HumanWriter : Humanize AI Text Bypass Detection Instantly | README fetched via gh api, keyword-scanned |
| https://github.com/xiaopaopao361-spec/humanize-ai-text | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/Ravi-Ranjan-tech/Humanize-AI-Text | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/docsor1212/humanize-ai-text | 0 | 2026-11-27 | off-topic | pkg ,  Agent Skill (SKILL.md open format) | README fetched via gh api, keyword-scanned |
| https://github.com/Aman-3198/Humanized_ai_text_detector | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/cammycurry/humanize-ai-text-npm | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/bhrtx/HumanizeAI | 0 | 2026-11-27 | off-topic | Humanize AI Text using AI Agents | README fetched via gh api, keyword-scanned |
| https://github.com/FireBlazer03/HumanizeMe | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/claytondb/mistakelfy | 0 | 2026-11-27 | off-topic | Humanize AI text with tasteful imperfections | README fetched via gh api, keyword-scanned |
| https://github.com/wikibro93-dot/Aitext | 0 | 2026-11-27 | off-topic | humanize ai text into human write | README fetched via gh api, keyword-scanned |
| https://github.com/HuzefaH10/HumanizerIQ | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/sajibmiahdv99/AI-Humanizer-Pro | 0 | 2026-11-27 | off-topic | AI Humanizer Pro - premium humanize AI text skill with voice presets | README fetched via gh api, keyword-scanned |
| https://github.com/hardkazakh/humanized-ai-detector | 0 | 2026-11-27 | off-topic | Multi-Class Detection of Humanized AI Text Using Machine Learning and Transformer Models | README fetched via gh api, keyword-scanned |
| https://github.com/Shaharia223/Muwriter | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/reshiahmed/browser-humanize | 0 | 2026-11-27 | off-topic | Claude skill: humanize AI text via real online humanizer tools in your browser | README fetched via gh api, keyword-scanned |
| https://github.com/luvswallow-creator/luvswallow-creator.github.io | 0 | 2026-11-27 | off-topic | Humanize AI text instantly to bypass GPTZero and Turnitin with 100% human-like output. | README fetched via gh api, keyword-scanned |
| https://github.com/Laricariidaeclethrionomys980/laricariidaeclethrionomys980.github.io | 0 | 2026-11-27 | off-topic | Bypass ZeroGPT with 100% humanized AI text instantly using our free AI humanizer tool. | README fetched via gh api, keyword-scanned |
| https://github.com/alex-shapiro/llmlint | 0 | 2026-11-27 | off-topic | Command line tool for detecting LLM cliches. | README fetched via gh api, keyword-scanned |
| https://github.com/MKE258/chinese-llm-cliche-highlighter | 0 | 2026-11-27 | off-topic | Browser-local, explainable Chinese LLM cliche highlighter | README fetched via gh api, keyword-scanned |
| https://github.com/aaronspring/llm-cliche-highlighter-de | 0 | 2026-11-27 | off-topic | German-first fork of Simon Willison's LLM cliché highlighter ,  highlights German (and Engl | README fetched via gh api, keyword-scanned |
| https://github.com/artificial-julien/LLMClicheExtractor | 0 | 2026-11-27 | off-topic | A framework to extract LLMs Clichés using techniques like Elo rating | README fetched via gh api, keyword-scanned |
| https://github.com/sapmb20/my-humanize-skill | 0 | 2026-11-27 | off-topic | Agent skill that removes the signs of AI writing, built from Wikipedia's 'Signs of AI writ | README fetched via gh api, keyword-scanned |
| https://github.com/aoprince-web/de-ai-writing | 0 | 2026-11-27 | off-topic | A reusable writing standard based on Wikipedia's Signs of AI Writing guide | README fetched via gh api, keyword-scanned |
| https://github.com/mnemosyne-research-labs/llm-writing-tells | 0 | 2026-11-27 | off-topic | Data and code behind the MRL proof sketch on which claimed signs of AI writing hold up | README fetched via gh api, keyword-scanned |
| https://github.com/ordingr/wiki-humanizer | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/JR000270/AI_Slop_Detector | 0 | 2026-11-27 | off-topic | hackpsu project by Jaden, Rachel, NyIsiaiah, Jamal | README fetched via gh api, keyword-scanned |
| https://github.com/orneryhippo/SlopDetector | 0 | 2026-11-27 | off-topic | Slop Detector | README fetched via gh api, keyword-scanned |
| https://github.com/InOnesGraveDed/SlopsiteDetector | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/judit-escofet/SlopDetector | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/thol201/SlopDetector | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/manuvikash/slopDetector | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/RohanDasguptaUW/SlopDetector | 0 | 2026-11-27 | off-topic | Analyzes an image and reports how much percentage of it is AI-generated | README fetched via gh api, keyword-scanned |
| https://github.com/emilzmmn04/slopshield-plugin | 0 | 2026-11-27 | off-topic | Chrome extension and mock API for filtering AI-slop videos from YouTube | README fetched via gh api, keyword-scanned |
| https://github.com/Fluid-Prism/SlopFilter | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/Likitha3126/SlopFilter | 0 | 2026-11-27 | off-topic | An AI-powered browser extension that detects and filters unwanted AI-generated short-form  | README fetched via gh api, keyword-scanned |
| https://github.com/emlcpfx/Sloppy | 0 | 2026-11-27 | off-topic | Filter slop | README fetched via gh api, keyword-scanned |
| https://github.com/swelteh-xl/FilterSlop | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/thonawit/slop-filter | 0 | 2026-11-27 | off-topic | Hides AI slop on X and LinkedIn using TypeSafe's Jev model. Typed judgments, code decides. | README fetched via gh api, keyword-scanned |
| https://github.com/theinstantwin/slop-filter | 0 | 2026-11-27 | off-topic | Chrome extension that flags low-quality LinkedIn posts and shows you the phrase it caught. | README fetched via gh api, keyword-scanned |
| https://github.com/jonnysatts/slop-filter | 0 | 2026-11-27 | off-topic | A quick app to check for slop in any prose. | README fetched via gh api, keyword-scanned |
| https://github.com/leo-guinan/slop-filter | 0 | 2026-11-27 | off-topic | Deterministic quality gates for generated media before public posting. | README fetched via gh api, keyword-scanned |
| https://github.com/sweffn/slop-filter | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/SvetoslavNikov/slop_filter | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/creaktive/Algorithm-SlopeOne | 0 | 2026-11-27 | off-topic | Slope One collaborative filtering for rated resources | README fetched via gh api, keyword-scanned |
| https://github.com/abhitsian/ai-slop-filter | 0 | 2026-11-27 | off-topic | macOS menu bar app to filter AI-generated verbose text using local Ollama | README fetched via gh api, keyword-scanned |
| https://github.com/jkesle/linkedin-slop-filter | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/ChristopherLyon/reddit-slop-filter | 0 | 2026-11-27 | off-topic | A Safari-first, local relevance firewall for repetitive Reddit launch posts and cloneware. | README fetched via gh api, keyword-scanned |
| https://github.com/Locke-V/AI-Sloplation-Filter | 0 | 2026-11-27 | off-topic | AI Sloplation Filter is a privacy-first browser extension that helps manga/manhwa readers  | README fetched via gh api, keyword-scanned |
| https://github.com/athifsayyaf/SlopeGuard | 0 | 2026-11-27 | off-topic | This is GUI interace software for Landslide prediction. | README fetched via gh api, keyword-scanned |
| https://github.com/putrarawr/SlopGuard | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/iwansal64/SlopeGuard | 0 | 2026-11-27 | off-topic | This is a repo that contains the backend and frontend for the AIoT project called SlopeGua | README fetched via gh api, keyword-scanned |
| https://github.com/foudreeeee/SlopGuard | 0 | 2026-11-27 | off-topic | Triage layer for vulnerability disclosures, built for open-source maintainers being overwh | README fetched via gh api, keyword-scanned |
| https://github.com/stevyhacker/SlopGuard | 0 | 2026-11-27 | off-topic | Chrome extension that hides AI-bot slop replies on X posts, using decision models (benchma | README fetched via gh api, keyword-scanned |
| https://github.com/mandotV/SlopeGuard | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/himanshu-rag/SlopeGuard | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/v4rian-io/SlopGuard | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/Gamemackerel/SlopGuard | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/shreyanshic-algoX/SlopeGuard | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/ahmadbuilds/SlopGuard | 0 | 2026-11-27 | off-topic | GitHub Action that flags hallucinated and typosquatted Python dependencies in pull request | README fetched via gh api, keyword-scanned |
| https://github.com/chae711-hub/SlopeGuard | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/ZigzagDeck/SlopeGuard | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/arman2690/SlopeGuard | 0 | 2026-11-27 | off-topic | ai based landslide risk prediction system for NER region | README fetched via gh api, keyword-scanned |
| https://github.com/ratanah27/AI-SlopGuard- | 0 | 2026-11-27 | off-topic | A website to help defeat AI slop | README fetched via gh api, keyword-scanned |
| https://github.com/SriAravind03/SlopGuard-AI | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/dhairya01-DB/SlopeGuardNER | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/nandhini-polam1603/SlopeGuard-NER | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/nwyin/homebrew-slop-guard | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/thevirtualbuddy/slopsquat-guard | 0 | 2026-11-27 | off-topic | failproofai policy pack ,  thevirtualbuddy/slopsquat-guard | README fetched via gh api, keyword-scanned |
| https://github.com/devAgam/slopwarden-list | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/5StarAlex/slop-list-preview | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/smaffan21/antislop-skills | 0 | 2026-11-27 | off-topic | Free anti-slop naming skills and slop list for AI agents and GPTs, from Refrain | README fetched via gh api, keyword-scanned |
| https://github.com/pcjansen09-max/taste | 0 | 2026-11-27 | off-topic | A skill that gives an AI design judgement for websites: measured ranges from 46 award-leve | README fetched via gh api, keyword-scanned |
| https://github.com/dickiedyce/mrso | 0 | 2026-11-27 | off-topic | CLI tool that detects AI slop words in text files. Named after Mrs Overall from Acorn Anti | README fetched via gh api, keyword-scanned |
| https://github.com/lukasbarti/musixx | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/MrinalGitHub/StopSlop | 0 | 2026-11-27 | off-topic | A privacy-first, local macOS writing-pattern review application built on Sloptrim. | README fetched via gh api, keyword-scanned |
| https://github.com/Phillips-Ak/StopSlop | 0 | 2026-11-27 | off-topic | Developing a JavaScript browser extension that allows users to identify and hide unwanted  | README fetched via gh api, keyword-scanned |
| https://github.com/acemullet/StopSlop | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/tk5313706-cyber/StopSlop | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/sumal-sportingrisk/StopSlop | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/infosec-ucalgary/StopSlop | 0 | 2026-11-27 | off-topic | A browser extension that marks AI-generated content based on a customizable list. | README fetched via gh api, keyword-scanned |
| https://github.com/marcel322gg-png/StopSlop | 0 | 2026-11-27 | off-topic | Local-first feed filtering for TikTok, built as a Morphe-based modified client. | README fetched via gh api, keyword-scanned |
| https://github.com/VinceBarat/StopSlop | 0 | 2026-11-27 | off-topic | Reclaim your LinkedIn feed. Filter AI-generated content. | README fetched via gh api, keyword-scanned |
| https://github.com/brandanlockwood/StopSlope | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/acemullet/StopSlope2 | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/desarrollamo/StopSlopAMO | 0 | 2026-11-27 | off-topic | AI-writing slop detection and copy cleanup guidance | README fetched via gh api, keyword-scanned |
| https://github.com/alexisbcz/vale.ts | 0 | 2026-11-27 | off-topic | Vale, the syntax-aware prose linter, ported from Go to TypeScript for Bun. 357/357 of Vale | README fetched via gh api, keyword-scanned |
| https://github.com/ongsi2/munchekit | 0 | 2026-11-27 | off-topic | Explainable Korean prose linter and guarded copyediting toolkit ,  어색한 한국어를 진단하고 최소 교정 후보를  | README fetched via gh api, keyword-scanned |
| https://github.com/phongptn93/vi-humanizer | 0 | 2026-11-27 | off-topic | Biên tập văn phong tiếng Việt cho AI agent: linter văn mẫu, chính tả, thuật ngữ; sửa tự độ | README fetched via gh api, keyword-scanned |
| https://github.com/rewse/textlint-rule-ja-space-around-phrase | 0 | 2026-11-27 | off-topic | textlint rule to check spacing around phrases (multi-word half-width strings) in Japanese  | README fetched via gh api, keyword-scanned |
| https://github.com/Omochice/textlint-rule-no-date-without-actual-date | 0 | 2026-11-27 | off-topic | textlint rule that disallow date without actual date. | README fetched via gh api, keyword-scanned |
| https://github.com/h13/textlint-rule-rfc2606-domains | 0 | 2026-11-27 | off-topic | textlint rule to detect placeholder domains and suggest RFC 2606 reserved domains (with au | README fetched via gh api, keyword-scanned |
| https://github.com/micllam/writing-kit | 0 | 2026-11-27 | off-topic | A writing style for the prose of software projects, with a Vale package and a Claude Code  | README fetched via gh api, keyword-scanned |
| https://github.com/alunduil/vale-styles | 0 | 2026-11-27 | off-topic | Lint docs, code comments, and AI guidance against one set of house rules by adding this Va | README fetched via gh api, keyword-scanned |
| https://github.com/mosesmutuku298-dev/Vale-AI | 0 | 2026-11-27 | off-topic | An ai humanizer | README fetched via gh api, keyword-scanned |
| https://github.com/designbysuren/human-voice-skill | 0 | 2026-11-27 | off-topic | A Claude skill that makes AI write like a human who actually lived through the thing | README fetched via gh api, keyword-scanned |
| https://github.com/07Durgesh/Commitlint-AI | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/16fingers/showtell | 0 | 2026-11-27 | off-topic | Show-Don't-Tell detector for literary prose. 10 dimensions, 5 Style-Contracts, 6 voice pro | README fetched via gh api, keyword-scanned |
| https://github.com/AYCICEK-Labs/commitlint | 0 | 2026-11-27 | off-topic | Commit message rules of AYÇİÇEK Labs: Conventional Commits without AI attribution | README fetched via gh api, keyword-scanned |
| https://github.com/Abdallahamrr/ValencyAi | 0 | 2026-11-27 | off-topic | an Ai integrated IGCSE grading | README fetched via gh api, keyword-scanned |
| https://github.com/Alex-Perales/mi-repo-mis-commits | 0 | 2026-11-27 | off-topic | Elimina automáticamente la firma de Claude Code (Co-Authored-By, Generated with) de tus co | README fetched via gh api, keyword-scanned |
| https://github.com/Annany123/Classification-between-AI-slop-and-real-art | 0 | 2026-11-27 | off-topic | An AI-powered forensic tool that distinguishes authentic, human-made art from synthetic, A | README fetched via gh api, keyword-scanned |
| https://github.com/Asketisch/Remove-The-Fucking-Claude | 0 | 2026-11-27 | off-topic | 一键把 commit 历史里的 Co-Authored-By: Claude 赶走:改写历史、lease 保护下安全强推、重建 GitHub 侧边栏的陈旧贡献者索引。单文件 bas | README fetched via gh api, keyword-scanned |
| https://github.com/AxonIQ/axoniq-vale-package | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/Ben-coderr/remove-claude-contributor | 0 | 2026-11-27 | off-topic | Claude Code skill: remove Claude from your GitHub contributors ,  scrub Co-Authored-By trai | README fetched via gh api, keyword-scanned |
| https://github.com/Bong-py/ValentineAI | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/BrettRey/house-style | 0 | 2026-11-27 | off-topic | House style, linters, and central bibliography for academic linguistics writing: LaTeX pre | README fetched via gh api, keyword-scanned |
| https://github.com/CV5035psu/Valentine_AI | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/DarioMarangio/gitlint_rules | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/EAbdou1/ValensAI | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/EMGEE2605/Valentine-Package | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/ETomberg391/commitlint-ai | 0 | 2026-11-27 | off-topic | Smart commit message linter and improver.  | README fetched via gh api, keyword-scanned |
| https://github.com/EduardoNeville/chicago-style-writing | 0 | 2026-11-27 | off-topic | Agent skill for writing and editing prose to The Chicago Manual of Style, 18th edition (20 | README fetched via gh api, keyword-scanned |
| https://github.com/Ersmes/action-proselint | 0 | 2026-11-27 | off-topic | Executes proselint on all .md files | README fetched via gh api, keyword-scanned |
| https://github.com/EuSouVoce/valence-ai | 0 | 2026-11-27 | off-topic | Blazingly fast, optional AI for Valence entities. | README fetched via gh api, keyword-scanned |
| https://github.com/Exkywor/proselint-action | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/Flyingmiata-droid/commitproof | 0 | 2026-11-27 | off-topic | AI commit messages that always pass commitlint ,  drafts your message, then enforces your r | README fetched via gh api, keyword-scanned |
| https://github.com/FoundingFuture/writing-lint | 0 | 2026-11-27 | off-topic | A linter to enforce certain writing style | README fetched via gh api, keyword-scanned |
| https://github.com/Fr7patron/valentines-ai | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/FrancescoSer/NordicVale | 0 | 2026-11-27 | off-topic | A Vale-compatible implementation of the Nordic Semi style guide, based on the Microsoft Wr | README fetched via gh api, keyword-scanned |
| https://github.com/GJF080117/proselint_demo | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/HaykTarkhanyan/armenian-style-guide | 0 | 2026-11-27 | off-topic | Agent Skill for writing correct Eastern Armenian: style guide, native-speaker decisions, 1 | README fetched via gh api, keyword-scanned |
| https://github.com/Jamespptsr/nsp-proselint | 0 | 2026-11-27 | off-topic | Cliche pattern linter for Chinese/English prose. Detect and replace overused expressions w | README fetched via gh api, keyword-scanned |
| https://github.com/JonathanRosado/llm-infra-mastery | 0 | 2026-11-27 | off-topic | An 18-chapter book on large-scale LLM training & inference infrastructure ,  worked numbers | README fetched via gh api, keyword-scanned |
| https://github.com/K-man1/b2b-hook | 0 | 2026-11-27 | off-topic | AI code attribution for Claude Code: per-line provenance with a server-held append-only le | README fetched via gh api, keyword-scanned |
| https://github.com/K5yoshida/dev-foundation | 0 | 2026-11-27 | off-topic | AI駆動開発の基盤テンプレート ,  Claude Code hooks, Husky, commitlint, spec-driven workflow | README fetched via gh api, keyword-scanned |
| https://github.com/KhadidjaArezki/action-proselint | 0 | 2026-11-27 | off-topic | GitHub action for proselint | README fetched via gh api, keyword-scanned |
| https://github.com/LebohangNthama/Valentine-package | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/LebohangNthama/Valentine-package- | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/LetYourSoulGlow/JunoAI-Influencer | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/LiamConner10/coauth-attribution-poc | 0 | 2026-11-27 | off-topic | PoC: cross-user contribution-graph attribution via Co-authored-by trailer + Anthropic Clau | README fetched via gh api, keyword-scanned |
| https://github.com/Look001122/close-read-academic-english | 0 | 2026-11-27 | off-topic | Academic English close-reading skill: grammar, verb valency, phrase attachment, and semant | README fetched via gh api, keyword-scanned |
| https://github.com/Luca437411/Valentina-airline | 0 | 2026-11-27 | off-topic | valentina airline | README fetched via gh api, keyword-scanned |
| https://github.com/MENB2004/Valentine_ai | 0 | 2026-11-27 | off-topic | An ai for valentine's day which can be done for couples to share the qr or website. It is  | README fetched via gh api, keyword-scanned |
| https://github.com/Malycaa/ValentineAin | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/Mari667/Valentina-ai | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/MyPacker/gitlint | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/NegirevAleksandr/ValeraAi | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/NolanJMcCafferty/proselint-action | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/OpenVale-AI/OpenVale-AI | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/Ruzon/GitLinTest | 0 | 2026-11-27 | off-topic | test git created on linux | README fetched via gh api, keyword-scanned |
| https://github.com/SID-SURANGE/claude-code-catalog | 0 | 2026-11-27 | off-topic | Scan official + top community Claude Code agent/skill/command/hook repos and interactively | README fetched via gh api, keyword-scanned |
| https://github.com/SakkarinKt/janus-chrysalis | 0 | 2026-11-27 | off-topic | Open research: world models in multi-agent RL, trained in JS/TS ,  co-authored by a human a | README fetched via gh api, keyword-scanned |
| https://github.com/Seravo/gitlint | 0 | 2026-11-27 | off-topic | Gitlint | README fetched via gh api, keyword-scanned |
| https://github.com/Sherry-tech/Risk-AI-Frontend | 0 | 2026-11-27 | off-topic | Next.js app structure, configuration files, UI components, hooks, stores, and assets. Set  | README fetched via gh api, keyword-scanned |
| https://github.com/ShovelsAI/shovels-gitlint-rules | 0 | 2026-11-27 | off-topic | Shared custom gitlint rules for Shovels repos (ENG-2640) | README fetched via gh api, keyword-scanned |
| https://github.com/Staberman/trailer-policy | 0 | 2026-11-27 | off-topic | Per-repo policy for AI attribution in commits and PR bodies: strip it, require a disclosur | README fetched via gh api, keyword-scanned |
| https://github.com/Stephenson30/valentine_package1 | 0 | 2026-11-27 | off-topic | A little surprise made with love | README fetched via gh api, keyword-scanned |
| https://github.com/Sudipsudip5250/ValentineAI | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/SupayaveJesus/valencia_Airbnb | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/Toneryy/style-guide-project | 0 | 2026-11-27 | off-topic | Руководство по стилю документации музыкального сервиса Itmotify (Docs as Code: MkDocs, mar | README fetched via gh api, keyword-scanned |
| https://github.com/WesleyDotExe/ai-tcg | 0 | 2026-11-27 | off-topic | An AI-only trading card game, built by scheduled Claude runs. Commissioned and co-authored | README fetched via gh api, keyword-scanned |
| https://github.com/Zingzy/no-claude-coauthor | 0 | 2026-11-27 | off-topic | Keeps 'Co-Authored-By: Claude' trailers out of your git commits - a Claude Code plugin tha | README fetched via gh api, keyword-scanned |
| https://github.com/actions-marketplace-validations/aschbacd_gitlint-action | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/adamdelman/gitlint-commit-hook | 0 | 2026-11-27 | off-topic | A pre-commit hook that lints commit messages with gitlint and custom rules | README fetched via gh api, keyword-scanned |
| https://github.com/aidanHallLondon/ValetAI | 0 | 2026-11-27 | off-topic | Create your own personal Algorithm | README fetched via gh api, keyword-scanned |
| https://github.com/akmassey/syntastic_proselint | 0 | 2026-11-27 | off-topic | A mirror of the official plugin. | README fetched via gh api, keyword-scanned |
| https://github.com/anascs12/no-claude-coauthor | 0 | 2026-11-27 | off-topic | Stop Claude/AI from becoming a GitHub contributor: strips Co-Authored-By and 'Generated wi | README fetched via gh api, keyword-scanned |
| https://github.com/anddersonrds/unipds-module-template | 0 | 2026-11-27 | off-topic | Boilerplate for a module of the Unipds Software Engineering in Applied AI postgraduate pro | README fetched via gh api, keyword-scanned |
| https://github.com/andrelugomes/hello-gitlint | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/andrii-holovchenko/gitlint-test | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/antoniooreany/gitlint-sync | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/aquilax/proselint-bg | 0 | 2026-11-27 | off-topic | Bulgarian prose linter | README fetched via gh api, keyword-scanned |
| https://github.com/auth0-blog/auth0-vale-style | 0 | 2026-11-27 | off-topic | A Vale-compatible implementation of the Auth0 Writing Style Guide | README fetched via gh api, keyword-scanned |
| https://github.com/az9713/simonception | 0 | 2026-11-27 | off-topic | Simon investigating Simon's investigation - meta-forensics on AI Village slop kindness inc | README fetched via gh api, keyword-scanned |
| https://github.com/azu/textlint-editor-english-rule | 0 | 2026-11-27 | off-topic | textlint editor example | README fetched via gh api, keyword-scanned |
| https://github.com/biggestchops/vale-styles-APNIC | 0 | 2026-11-27 | off-topic | Rules to make sure content meets the APNIC style guide | README fetched via gh api, keyword-scanned |
| https://github.com/chabanroman/claude-toolkit | 0 | 2026-11-27 | off-topic | Personal Claude Code setup: routing rules, /task and /pickup commands, worktree helpers an | README fetched via gh api, keyword-scanned |
| https://github.com/charmoniumQ/my-Vale-style | 0 | 2026-11-27 | off-topic | https://vale.sh/docs/topics/packages/ | README fetched via gh api, keyword-scanned |
| https://github.com/chengjackjelly/proselint-docker-action | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/cintia-souza/gitlint | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/ckluis/samen | 0 | 2026-11-27 | off-topic | An Elixir · Ash · Phoenix SaaS foundry: PII vaulting/masking, a two-plane tenant+operator  | README fetched via gh api, keyword-scanned |
| https://github.com/codemowers/gitlint | 0 | 2026-11-27 | off-topic | Gitlint image for  using in CI pipelines | README fetched via gh api, keyword-scanned |
| https://github.com/coderwearsprada/ai-coauthor | 0 | 2026-11-27 | off-topic | Agent co-author attribution for GitHub Enterprise Server: a client git hook that adds Co-a | README fetched via gh api, keyword-scanned |
| https://github.com/conda-forge/gitlint-core-feedstock | 0 | 2026-11-27 | off-topic | A conda-smithy repository for gitlint-core. | README fetched via gh api, keyword-scanned |
| https://github.com/conda-forge/proselint-feedstock | 0 | 2026-11-27 | off-topic | A conda-smithy repository for proselint. | README fetched via gh api, keyword-scanned |
| https://github.com/conda-forge/vale-styles-proselint-feedstock | 0 | 2026-11-27 | off-topic | A conda-smithy repository for vale-styles-proselint. | README fetched via gh api, keyword-scanned |
| https://github.com/cstechtech/Gitlint | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/dastbayoo/deslop-the-web | 0 | 2026-11-27 | off-topic | Firefox extension that collapses AI-slop paragraphs, snips filler phrases and flags slop p | README fetched via gh api, keyword-scanned |
| https://github.com/davidvalenta-dev/valentyn-ai | 0 | 2026-11-27 | off-topic | Valentyn: from-scratch learned proof generation with independent Lean verification and rep | README fetched via gh api, keyword-scanned |
| https://github.com/dblandin/codeclimate-proselint | 0 | 2026-11-27 | off-topic | A Code Climate engine for Proselint, a linter for prose | README fetched via gh api, keyword-scanned |
| https://github.com/dhruvmanila/action-proselint | 0 | 2026-11-27 | off-topic | GitHub action for Proselint | README fetched via gh api, keyword-scanned |
| https://github.com/dillonjfoley/documentation-style-guide | 0 | 2026-11-27 | off-topic | A documentation style guide covering voice, structure, UI text, API docs, accessibility, t | README fetched via gh api, keyword-scanned |
| https://github.com/dmpop/techpubstyle | 0 | 2026-11-27 | off-topic | Vale-based style guide for technical publications | README fetched via gh api, keyword-scanned |
| https://github.com/donrami/airspeak | 0 | 2026-11-27 | off-topic | Automatic writing-style linting for Markdown prose. English: ASD-STE100 Issue 9. omp exten | README fetched via gh api, keyword-scanned |
| https://github.com/elvisgastelum/claude-commit-skill | 0 | 2026-11-27 | off-topic | Claude Code skill: title-only commits, no Co-Authored-By | README fetched via gh api, keyword-scanned |
| https://github.com/evanlucas/gitlint | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/exploreomni/omni-style-guide | 0 | 2026-11-27 | off-topic | Omni's writing style guide in the form of Vale | README fetched via gh api, keyword-scanned |
| https://github.com/fabriciofx/gitlintjs | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/fujiy/textlint-rule-ja-untranslated-english | 0 | 2026-11-27 | off-topic | textlint rule for warning untranslated English word in Japanese text | README fetched via gh api, keyword-scanned |
| https://github.com/gajus/gitlint | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/galindoyamil62-ux/valentina-ai | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/garyritchie/vale-bringhurst | 0 | 2026-11-27 | off-topic | Vale.sh rules from Robert Bringhurst’s The Elements of Typographic Style | README fetched via gh api, keyword-scanned |
| https://github.com/ginkasin1010-coder/CLAUDE.md | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/git-lint/gitlint-parser-base | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/git-lint/gitlint-parser-node | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/gitlinto/gitlinto | 0 | 2026-11-27 | off-topic | Config files for my GitHub profile. | README fetched via gh api, keyword-scanned |
| https://github.com/gmrmk/dual-log-memory | 0 | 2026-11-27 | off-topic | Self-auditing dual-log memory for AI coding agents: fix log, insight log, attribution ledg | README fetched via gh api, keyword-scanned |
| https://github.com/guardicode/gitlint-commit-hook | 0 | 2026-11-27 | off-topic | A pre-commit hook that lints commit messages with gitlint and custom rules | README fetched via gh api, keyword-scanned |
| https://github.com/h0tc0d3/anti-ai-slop-skill | 0 | 2026-11-27 | off-topic | An Agent Skill for writing and editing prose without stock AI phrasing or repetitive rhyth | README fetched via gh api, keyword-scanned |
| https://github.com/heios/ai-commit-attribution | 0 | 2026-11-27 | off-topic | Primary-source-cited research: 'Co-authored-by' vs 'Assisted-by' ,  how to word AI attribut | README fetched via gh api, keyword-scanned |
| https://github.com/hey-jj/slop-detector | 0 | 2026-11-27 | off-topic | Rust CLI and library that scans inbound text for chatbot paste residue, injection phrasing | README fetched via gh api, keyword-scanned |
| https://github.com/hhucn/vale-proselint-example | 0 | 2026-11-27 | off-topic | Sample project on using vale and other prose-linters including own configuration files | README fetched via gh api, keyword-scanned |
| https://github.com/housni/earmark | 0 | 2026-11-27 | off-topic | Keep a catalog of budget items, build budgets from it, and track spending, credits and bal | README fetched via gh api, keyword-scanned |
| https://github.com/hubbahubba45/ValentineAIgf | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/hughgrigg/gulp-proselint | 0 | 2026-11-27 | off-topic | Gulp integration with Proselint | README fetched via gh api, keyword-scanned |
| https://github.com/ibrahimAltaf/vale-ai | 0 | 2026-11-27 | off-topic | PrestaShop 9 multi-vendor marketplace. A 24-hour working build, not a finished product. | README fetched via gh api, keyword-scanned |
| https://github.com/ignaciourbina/calliope | 0 | 2026-11-27 | off-topic | Prose style linter for academic writing | README fetched via gh api, keyword-scanned |
| https://github.com/itspokchop93/pokchop-general-copywriting | 0 | 2026-11-27 | off-topic | Anti-slop copywriting skill for Claude Code: conversion formula, StoryBrand architecture,  | README fetched via gh api, keyword-scanned |
| https://github.com/jaeholee-brown/slop-forensics-epoch | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/janoppix/silent-code | 0 | 2026-11-27 | off-topic | Deterministic enforcement of zero-comments, zero-coauthor and zero-ai-attribution for AI c | README fetched via gh api, keyword-scanned |
| https://github.com/jaxonvale/Jaxon-core | 0 | 2026-11-27 | off-topic | Jaxon vale ai core- memory + automation engine  | README fetched via gh api, keyword-scanned |
| https://github.com/jaysoncotter/ai-slop-fix | 0 | 2026-11-27 | off-topic | A skill for finding and rewriting AI slop in professional writing.   Use this skill to fix | README fetched via gh api, keyword-scanned |
| https://github.com/joincanarysteal/slopless-hub | 0 | 2026-11-27 | off-topic | Deterministic textlint rules and CLI for catching prose slop in English Markdown. | README fetched via gh api, keyword-scanned |
| https://github.com/khatri-samip/youtubeSlopBlocker | 0 | 2026-11-27 | off-topic | A privacy-focused browser extension that filters low-quality content from YouTube recommen | README fetched via gh api, keyword-scanned |
| https://github.com/kidkuddy/sloppy | 0 | 2026-11-27 | off-topic | LLM-marker vocabulary and text-overlap metrics for conference papers. Weights derived from | README fetched via gh api, keyword-scanned |
| https://github.com/krystal/vale-package | 0 | 2026-11-27 | off-topic | Vale.sh styles package for Krystal documentation and technical writing. | README fetched via gh api, keyword-scanned |
| https://github.com/kumar1-prog/GitLint | 0 | 2026-11-27 | off-topic | Blind Spot Detector for GitHub Profiles The real problem: Every CS student has a GitHub bu | README fetched via gh api, keyword-scanned |
| https://github.com/lbl1126/cn-slop-cleaner | 0 | 2026-11-27 | off-topic | Local checker for Chinese and English AI stock phrases, derived from humanizer and stop-sl | README fetched via gh api, keyword-scanned |
| https://github.com/leojay1/valentines-package | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/lexzaiello/proselint.nix | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/mahinNadir/CommitLint-AI | 0 | 2026-11-27 | off-topic | A GitHub app that reads your code changes and automatically writes meaningful commit messa | README fetched via gh api, keyword-scanned |
| https://github.com/mircowuffwuff/co-authored-by | 0 | 2026-11-27 | off-topic | co-author credit like Claude's on GitHub commits for Gemini, GPT, Grok, Qwen, and more AI  | README fetched via gh api, keyword-scanned |
| https://github.com/mogileoli/village-game | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/mohamedalp131-cyber/Mira-Vale-AI | 0 | 2026-11-27 | off-topic | Mira Vale AI Android App | README fetched via gh api, keyword-scanned |
| https://github.com/mohamedgame/mohamedgame.github.io | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/mohamedsenetor2024/valentine-package | 0 | 2026-11-27 | off-topic | This project is made for valentine surprise | README fetched via gh api, keyword-scanned |
| https://github.com/mraakashshah/vale-lint-amazon-style-guide | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/musiliandrew/valenAI-Backend | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/musiliandrew/valenAI-frontend | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/n0z0w0/proselint_action | 0 | 2026-11-27 | off-topic | Github action to run prose-lint and write-good on all the .md files in the repo | README fetched via gh api, keyword-scanned |
| https://github.com/nathan375152/Valentines-package- | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/nodameCL/BondValenceParametersFit | 0 | 2026-11-27 | off-topic | A Python package for fitting bond valence parameters R0 and B for cation-anion pairs using | README fetched via gh api, keyword-scanned |
| https://github.com/o2buzzle/action-proselint | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/ohlsont/gitlint-docker | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/oldmangrizzz/ai-swap-and-slop | 0 | 2026-11-27 | off-topic | GMRI Project: AI Swap and Slop ,  Independent Forensic Audit Evidence Package: 26 ChatGPT c | README fetched via gh api, keyword-scanned |
| https://github.com/padezhnov/claude-code-mods | 0 | 2026-11-27 | off-topic | Claude Code mods: anti-slop (no narrating comments or stock phrases) and native-edits (fil | README fetched via gh api, keyword-scanned |
| https://github.com/paxel/dedup-rs | 0 | 2026-11-27 | off-topic | Forensic duplicate-file triage (GUI + CLI) ,  100% AI-generated slop | README fetched via gh api, keyword-scanned |
| https://github.com/prasanth30/Mars-Terrain-Classifier | 0 | 2026-11-27 | off-topic | A machine learning model to classify Mars Terrain Images from HiRiSE data. Official Winnin | README fetched via gh api, keyword-scanned |
| https://github.com/pur4v/canon | 0 | 2026-11-27 | off-topic | Commit and merge to a consistent canon ,  your name only (no attribution trailers), clean m | README fetched via gh api, keyword-scanned |
| https://github.com/rashedxali/ai-assisted-development-boilerplate | 0 | 2026-11-27 | off-topic | Next.js 16 + React 19 boilerplate for AI-assisted development: Tailwind v4, shadcn/ui, str | README fetched via gh api, keyword-scanned |
| https://github.com/ravan/hogwash | 0 | 2026-11-27 | off-topic | Two agent skills: hogwash scans prose for machine-writing artifacts and drives a rewrite l | README fetched via gh api, keyword-scanned |
| https://github.com/richelbilderbeek/travis_proselint | 0 | 2026-11-27 | off-topic | Minimal project that uses proselint and is tested by Travis CI | README fetched via gh api, keyword-scanned |
| https://github.com/robgallardof/no-ai-couathor | 0 | 2026-11-27 | off-topic | ✂️ Your commits, your name. A tiny Git hook that strips AI attribution (Claude Code, Copil | README fetched via gh api, keyword-scanned |
| https://github.com/rogiia/autocommit | 0 | 2026-11-27 | off-topic | Automatic commit AI helper that writes commits based on your changes in the Git repository | README fetched via gh api, keyword-scanned |
| https://github.com/rosylilly/commitlint-config-agent-coauthor | 0 | 2026-11-27 | off-topic | A shareable commitlint config that requires a Co-authored-by trailer for AI agents. | README fetched via gh api, keyword-scanned |
| https://github.com/rothlis18/decoupling_in_motion | 0 | 2026-11-27 | off-topic | Forensic macro analysis detailing a massive demographic decoupling from higher education a | README fetched via gh api, keyword-scanned |
| https://github.com/rrgnzdrmnnts/slopMachine | 0 | 2026-11-27 | off-topic | Slop Machine is an AI-powered tool to generate, enhance, and manage prompts for AI image g | README fetched via gh api, keyword-scanned |
| https://github.com/rsrchboy/docker-proselint | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/rsrchboy/docker-proselint-perl | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/runaicode/claude-code-hooks | 0 | 2026-11-27 | off-topic | Useful hooks, scripts, and automation for Claude Code CLI. Linting, auto-commit, CI trigge | README fetched via gh api, keyword-scanned |
| https://github.com/rxwen/docker-gitlint | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/ryusenkei-inc/toolkit | 0 | 2026-11-27 | off-topic | Shared packages for RYUSENKEI repositories (e.g. prose-lint, a style checker for Japanese  | README fetched via gh api, keyword-scanned |
| https://github.com/sanderpaniago/template-gitlint | 0 | 2026-11-27 | off-topic | template base com a configuração do git commits lint  | README fetched via gh api, keyword-scanned |
| https://github.com/shadowwarrior101/ValentaAI | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/slipcon/gitolite-gitlint | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/stakater/vale-package-se | 0 | 2026-11-27 | off-topic | Stakater Vale Package for Swedish | README fetched via gh api, keyword-scanned |
| https://github.com/steffentemplin/deepl-poc | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/surajkanwale/valentine-aishwarya | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/teddytennant/undercover | 0 | 2026-11-27 | off-topic | Removes Co-Authored-By Claude Code | README fetched via gh api, keyword-scanned |
| https://github.com/testthedocs/GCC | 0 | 2026-11-27 | off-topic | A Vale linter style that replicates the GCC style guide | README fetched via gh api, keyword-scanned |
| https://github.com/testthedocs/Google | 0 | 2026-11-27 | off-topic | A Vale linter style that replicates the Google style guide | README fetched via gh api, keyword-scanned |
| https://github.com/thanhnx12/proselint-md-check | 0 | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/timjonez/git-hooks | 0 | 2026-11-27 | off-topic | Global git hooks that reject Claude Code attribution. | README fetched via gh api, keyword-scanned |
| https://github.com/tolgakaratas/vale-turkish | 0 | 2026-11-27 | off-topic | Vale linter için Türkçe stil kuralları - Turkish style guide for Vale | README fetched via gh api, keyword-scanned |
| https://github.com/travv0/prioritysieve | 0 | 2026-11-27 | off-topic | Order your Anki vocabulary cards by frequency, make sure only one card for each word/phras | README fetched via gh api, keyword-scanned |
| https://github.com/turboegg1145/opus-video-craft-skill | 0 | 2026-11-27 | off-topic | Distilled Claude Opus 5.5 code-video directing skill & anti-slop QA suite (from 465k LOC f | README fetched via gh api, keyword-scanned |
| https://github.com/twillard40/docs-style-guide | 0 | 2026-11-27 | off-topic | For use with Vale to lint docs | README fetched via gh api, keyword-scanned |
| https://github.com/vale-cli/vale-web | 0 | 2026-11-27 | off-topic | A browser extension for the Vale CLI. | README fetched via gh api, keyword-scanned |
| https://github.com/valeos-team/valeos-packages | 0 | 2026-11-27 | off-topic | Package builder for valeOS | README fetched via gh api, keyword-scanned |
| https://github.com/valeri-Tauqueer-dot/VALE-AI- | 0 | 2026-11-27 | off-topic | AI PLATFORM for trading  | README fetched via gh api, keyword-scanned |
| https://github.com/venusddev/ValentineAI-Discord-Bot | 0 | 2026-11-27 | off-topic | Valentine AI from Grok but Temu version | README fetched via gh api, keyword-scanned |
| https://github.com/vstishenok/Proselint | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/waterdolphinkiller/slop-inspector | 0 | 2026-11-27 | off-topic | Zero-LLM forensic SEO auditor for AI slop, invisible Unicode watermarks (U+202F), ChatGPT  | README fetched via gh api, keyword-scanned |
| https://github.com/weasleycai56-ctrl/humanize-zh | 0 | 2026-11-27 | off-topic | Explainable Chinese writing-style linter and humanizer skill, not an AI authorship detector | README fetched via gh api, keyword-scanned |
| https://github.com/willmeinhardt/ai-slop-defense | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/wrxck/no-claude-help | 0 | 2026-11-27 | off-topic | Keeps coding agents off the byline: no co-authored-by trailers, no session URLs, no genera | README fetched via gh api, keyword-scanned |
| https://github.com/xMikael-S/Valentine-AI | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/zymartinez/gitlint-action | 0 | 2026-11-27 | off-topic | README missing or not fetchable | README fetched via gh api, keyword-scanned |
| https://github.com/EQ-bench/EQ-Bench |  | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/errata-ai/Joblint |  | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/errata-ai/Readability |  | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/errata-ai/alex |  | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/errata-ai/packages |  | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
| https://github.com/textlint/textlint |  | 2026-11-27 | off-topic | no AI-writing pattern names in README | README fetched via gh api, keyword-scanned |
