---
name: changelog
description: Add entries to CHANGELOG.md for the changes on the current branch. Use before committing, or when the check-changelog hook says CHANGELOG.md is not updated.
argument-hint: "[extra notes about the change]"
---
Update CHANGELOG.md for the changes on this branch.

1. Find what changed: run `git diff --stat main...HEAD`, `git status --short` and, where the summary is unclear, `git diff main...HEAD` and `git diff HEAD` for the files involved.
2. Read CHANGELOG.md. Find the section for today's date (`## YYYY-MM-DD`, newest first). If there is none, add it above the newest date.
3. Under that date, add one line per change a reader would notice, in the right group: `### Added`, `### Changed`, `### Fixed` or `### Removed` (keep that order, and only the groups you need).
   - Plain language, one sentence. Name the file or the feature, and say what it means for participants or the presenter.
   - Group small edits that belong together into one line. Leave out pure typo fixes.
   - Do not repeat a line that is already there. Update it instead, if this branch changes the same thing again.
   - If the branch already has a pull request (`gh pr view --json number`), end the line with its number, for example `(#7)`.
4. Use these notes too, if any: $ARGUMENTS
5. Change nothing else. Show me the lines you added.
