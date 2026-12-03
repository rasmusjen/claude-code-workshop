# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Purpose

This repository holds guides, presentation material and scaffolding for a hands-on workshop on Claude Code CLI workflows. The workshop is for the Section for Arctic Ecosystem Ecology, Department of Ecoscience, Aarhus University. It runs as a guided tour: participants follow along in their own terminal while the material is presented.

The core guide shows how to set up a working directory and start or scaffold a project. It covers three kinds of project:
- **Coding**: scripts and analysis code
- **Research**: literature, notes and manuscripts
- **Data management**: organising, documenting and versioning datasets

The repository is mainly documentation and templates, not a software project. There is no build, lint or test step unless one is added later.

## Audience — write for them

Most participants are researchers who are **new to Claude Code and not used to working in a terminal**. When you write or edit material:

- Show every command exactly as it should be typed, in a code block, and say what it does and what output to expect.
- Don't assume knowledge of shell basics (`cd`, paths, environment variables, git). Explain them briefly the first time, or link to an earlier step.
- Participants may use Windows, macOS or Linux. Where commands differ (PowerShell vs. bash/zsh, path separators, install steps), give each variant, or state clearly which platform a step assumes.
- Prefer one short, working path through a task over a list of alternatives. Put advanced options in clearly marked optional sections.
- Use examples from the section's own domain (Arctic ecology field data, sensor and flux time series, R/Python analysis, manuscripts) rather than generic software examples.
- Each guide should work as a step a facilitator can present live. Use numbered steps and checkpoints ("you should now see …") so participants who fall behind can catch up.

## Scaffolds and templates

Example project scaffolds (folder layouts, starter `CLAUDE.md` files, `.claude/` settings, etc.) are teaching material that participants copy into their own projects. Keep them:
- Minimal and commented, so every file is understandable at a glance.
- Generic: no personal paths, usernames, emails or institution-internal URLs.
- In line with what the guides describe. If you change a scaffold, update the guide that walks through it, and vice versa.

## Changelog

Record every change in `CHANGELOG.md`, under today's date (newest first), grouped as Added, Changed, Fixed or Removed. Use the `changelog` skill (`/changelog`) to write the entry from the branch's changes. A PreToolUse hook (`.claude/hooks/check-changelog.sh`) blocks `git commit` until the branch updates `CHANGELOG.md`; add `[skip changelog]` to the commit message only for commits that need no entry.
