# Changelog

All notable changes to the workshop material. Newest first. Each change is listed under the date it was made, grouped as Added, Changed, Fixed or Removed. Numbers like (#5) are pull requests.

## 2026-12-14

### Added

- The web version of the short workflow is now on GitHub Pages at https://rasmusjen.github.io/claude-code-workshop/, open to everyone, also to attendees outside the Aarhus University Claude organisation. A workflow (`.github/workflows/pages.yml`) republishes it on every push to `main` that changes `site/`, and wraps the page in the same shell as the Claude artifact, so both look the same. (#10)

### Changed

- `README.md` and the outline link to the GitHub Pages version first, and keep the Claude artifact as a second link for organisation members. `CLAUDE.md` says how both are republished. (#10)
- The Pages workflow uses the current releases of the GitHub actions (checkout v7, configure-pages v6, upload-pages-artifact v5, deploy-pages v5). They run on Node.js 24, so the run log no longer warns that Node.js 20 is deprecated. (#11)

## 2026-12-04

### Added

- Guide 01 and the web page: three starter tasks (coding, data, research) for participants without a project. They need no data of your own: the first phase makes a small synthetic dataset. (#9)
- Guide 01 and the web page: what to do when you stop in the middle of a phase, how to open the project folder to add your own material, and the "trust this folder" question in Step 2. (#9)
- Git supplement: set your git name and email once, so the first commit does not fail. (#9)
- `CLAUDE.md`: a "Keep these in sync" list, and how to rebuild the slides. (#9)

- Scaffold: a "Scientific integrity" section in the project's `CLAUDE.md`. Claude must never invent a reference, DOI or result. It must cite papers and datasets with a DOI link that it has checked in Crossref or DataCite, must not cite retracted papers as support, must cite software with its version and own citation, and must make every number come from a script or file in the project. (#8)
- Scaffold: a `/check-sources [file]` command and a `citation-checker` helper for every project type. The helper checks that each paper, dataset and software reference is real and correctly cited. `/finish-phase` runs it when a phase added references. (#8)
- Guide 01 and the web page explain the integrity rules and `/check-sources`, and remind participants that they are still responsible for every reference. (#8)

### Changed

- Scaffold: the `researcher` helper checks every DOI before listing a source, and says whether it read the abstract or the full text. (#8)
- Scaffold: the research specialist is now `claim-checker`. It checks that each claim is supported by the source it cites, is not overstated, and is not copied too closely. Guide 01, the web page, the outline and slides 8 and 11 now show six commands and the new helpers. (#8)
- `README.md` is shorter and written for participants: what the workshop is about, what you learn, how to get started, and links to the material. Maintenance notes stay in `CLAUDE.md`. (#7)
- Release candidate: the outline is no longer a draft. Open TBDs, open questions and the "materials to prepare" status list are removed, and the outline lists the material per block instead. Guides and outline now assume Aarhus University Claude accounts (Team or Enterprise), and no longer mention facilitators or helpers. (#9)
- Guide 01, the web page and slide 9: the "Work faster" section is cut down to three rules and four commands. The per-task model table and the model-picker shortcuts are gone. (#9)
- Guide 00 and the outline: for a coding or data project, have R or Python installed if your project uses them. (#9)

### Fixed

- The published web page was out of date (no `/check-sources`, no integrity rules, old research specialist). It is republished from `site/short-workflow.html`. (#9)
- Auto mode is the start mode on every plan, not only Team/Enterprise (outline, slide 10 notes). Writes to `.claude/` may go through the safety check instead of a question, so guide 01 now says Claude "may ask". (#9)
- Removed the Alt+M shortcut for switching modes on Windows. It is not in the Claude Code documentation. (#9)
- Guide 01: after the first `/finish-phase`, `docs/PROGRESS.md` has a new P1 entry (not "one entry": Phase 0 already wrote one). `Esc Esc` opens rewind only when the input line is empty. (#9)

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
