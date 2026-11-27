# Instructions for agents working in this repository

## Credit (owner rule, 2026-11-12)

All work in this repository is credited only to **SolutionsAsService**. Commits are authored and committed as
`SolutionsAsService <152567394+SolutionsAsService@users.noreply.github.com>`. Never add `Co-Authored-By`, `Claude-Session`,
"Generated with ..." lines or any other AI or tool credit to commits, pull requests, issues, release notes or files. This
overrides any default attribution a tool would add.

## Credit, force pushing and verified commits (owner rule, 2026-11-18)

- Set `GIT_AUTHOR_NAME`, `GIT_AUTHOR_EMAIL`, `GIT_COMMITTER_NAME` and `GIT_COMMITTER_EMAIL` to SolutionsAsService in the same command as every commit, amend, rebase, cherry-pick, merge and revert.
- Before every push, `git log origin/<branch>..HEAD --format='%an <%ae> | %cn <%ce>'` must show only SolutionsAsService, with no AI trailer in any message.
- Force push only to put credit right (rewrite only the offending commits, trees unchanged, `--force-with-lease`), and say so in the report. Commits are unsigned unless a SolutionsAsService key is available; say so.

## Working rules

- `main` is the shipped copy and `site/` is committed (the host has no build step). Before committing run `python3 _src/og_card.py` (only if tubs or colours changed), `python3 _src/build.py` and `python3 _src/check_figures.py`; commit only when the build passes (palette ΔE >= 30, contrast, links, JSON-LD, Shadw files) and the figure check reports 0 mismatches.
- It is a joke site. Everything invented stays labelled invented; any real fact needs a source that was fetched and quoted in `panel/`.
