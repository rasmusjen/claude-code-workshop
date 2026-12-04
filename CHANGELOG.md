# Changelog

All notable changes to the workshop material. Newest first. Each change is listed under the date it was made, grouped as Added, Changed, Fixed or Removed. Numbers like (#5) are pull requests.

## 2026-12-04

### Added

- Scaffold: a "Scientific integrity" section in the project's `CLAUDE.md`. Claude must never invent a reference, DOI or result. It must cite papers and datasets with a DOI link that it has checked in Crossref or DataCite, must not cite retracted papers as support, must cite software with its version and own citation, and must make every number come from a script or file in the project. (#8)
- Scaffold: a `/check-sources [file]` command and a `citation-checker` helper for every project type. The helper checks that each paper, dataset and software reference is real and correctly cited. `/finish-phase` runs it when a phase added references. (#8)
- Guide 01 and the web page explain the integrity rules and `/check-sources`, and remind participants that they are still responsible for every reference. (#8)

### Changed

- Scaffold: the `researcher` helper checks every DOI before listing a source, and says whether it read the abstract or the full text. (#8)
- Scaffold: the research specialist is now `claim-checker`. It checks that each claim is supported by the source it cites, is not overstated, and is not copied too closely. Guide 01, the web page, the outline and slides 8 and 11 now show six commands and the new helpers. (#8)
- `README.md` is shorter and written for participants: what the workshop is about, what you learn, how to get started, and links to the material. Maintenance notes stay in `CLAUDE.md`.

## 2026-12-03

### Added

- `README.md` rewritten as the entry point: what the workshop is, how participants and facilitators use the material, and what each file is.
- This changelog, a `/changelog` skill that writes entries from a branch's changes, and a hook that stops Claude from committing until `CHANGELOG.md` is updated.
- Advice on which model and effort level to use for which task, with the commands and shortcuts to switch, and an overview of modes, in a new "Work faster" section of guide 01 and the web page (#5).
- Scaffold: three new commands (`/review`, `/research`, `/write-docs`) and helper subagents (`reviewer`, `researcher`, `docs-writer`, plus one specialist per project type: `code-checker`, `data-qc` or `citation-checker`) (#5).
- Toolbox slides 9-12: model and effort, modes, helpers, and hooks, MCP and plugins (#5).
- Install and terminal guide, `guides/00-install-and-terminal.md`: install and log in before the workshop, terminal basics and a first session in block 2 (#4).

### Changed

- The repository is public, so participants can download `templates/WORKFLOW.md` with `curl`.
- `/finish-phase` first asks the reviewer and the specialist subagent to check the phase, then shows the evidence together with their findings (#5).
- Guide 00, guide 01 and slide 3 describe auto mode: routine steps run without asking, risky ones are checked (#5).
- Workshop outline: new learning goal 6, and block 5 now has a 5-minute toolbox talk between planning and building (#5).

## 2026-12-02

### Added

- Introduction slides for block 1, `slides/01-introduction.pptx`, and the script that builds them, `slides/build_intro.py` (#3).
- One-step scaffold template `templates/WORKFLOW.md`, the short workflow guide `guides/01-short-workflow.md`, its web version `site/short-workflow.html`, and the optional git supplement `guides/02-git-supplement.md` (#2).
- Preliminary workshop outline, `workshop-outline.md`, and `CLAUDE.md` with the workshop's purpose and writing conventions (#1).
