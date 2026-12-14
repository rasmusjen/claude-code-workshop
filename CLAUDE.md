# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Purpose

This repository holds guides, presentation material and scaffolding for a hands-on workshop on Claude Code CLI workflows. The workshop is for the Section for Arctic Ecosystem Ecology, Department of Ecoscience, Aarhus University. It runs as a guided tour: participants follow along in their own terminal while the material is presented.

The core guide shows how to set up a working directory and start or scaffold a project. It covers three kinds of project:
- **Coding**: scripts and analysis code
- **Research**: literature, notes and manuscripts
- **Data management**: organising, documenting and versioning datasets

The repository is mainly documentation and templates, not a software project. There is no lint or test step. The only build step is the slide deck: after editing `slides/build_intro.py`, run `python slides/build_intro.py` (needs `pip install python-pptx`) and commit the new `slides/01-introduction.pptx`.

## Audience — write for them

Most participants are researchers who are **new to Claude Code and not used to working in a terminal**. When you write or edit material:

- Show every command exactly as it should be typed, in a code block, and say what it does and what output to expect.
- Don't assume knowledge of shell basics (`cd`, paths, environment variables, git). Explain them briefly the first time, or link to an earlier step.
- Participants may use Windows, macOS or Linux. Where commands differ (PowerShell vs. bash/zsh, path separators, install steps), give each variant, or state clearly which platform a step assumes.
- Prefer one short, working path through a task over a list of alternatives. Put advanced options in clearly marked optional sections.
- Use examples from the section's own domain (Arctic ecology field data, sensor and flux time series, R/Python analysis, manuscripts) rather than generic software examples.
- Each guide should work as a step the presenter can show live. Use numbered steps and checkpoints ("you should now see …") so participants who fall behind can catch up.

## Scaffolds and templates

The scaffold template, `templates/WORKFLOW.md`, is teaching material: participants download it, and Claude builds their project's `CLAUDE.md`, folders, skills and subagents from it. Keep it:
- Minimal and commented, so every file is understandable at a glance.
- Generic: no personal paths, usernames, emails or institution-internal URLs.
- In line with what the guides describe. If you change the scaffold, update the guide that walks through it, and vice versa.

## Keep these in sync

The same content appears in several places. When you change one, check the others:

- `guides/01-short-workflow.md` and `site/short-workflow.html` (the web version). The HTML is a fragment without `<head>`: the artifact host and the Pages build (`.github/workflows/pages.yml`) both wrap it in the same shell. After changing the HTML, a push to `main` republishes it on GitHub Pages (https://rasmusjen.github.io/claude-code-workshop/, open to everyone). Also republish it to the existing artifact URL (org members only). Both links are in `README.md` and `workshop-outline.md`.
- The commands, helpers and folder tree in `templates/WORKFLOW.md`, guide 01, the web version, the outline (blocks 3-4) and slides 8 and 11.
- The planning prompt, which appears word for word in `templates/WORKFLOW.md`, guide 01 and the web version.
- The schedule in `workshop-outline.md` and on slide 2.

## Changelog

Record every change in `CHANGELOG.md`, under today's date (newest first), grouped as Added, Changed, Fixed or Removed. Use the `changelog` skill (`/changelog`) to write the entry from the branch's changes. A PreToolUse hook (`.claude/hooks/check-changelog.sh`) blocks `git commit` until the branch updates `CHANGELOG.md`; add `[skip changelog]` to the commit message only for commits that need no entry.
