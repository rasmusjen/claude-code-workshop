# Claude Code workshop

**Claude Code CLI: from unstructured vibe coding to structured project workflows**

This repository holds the material for a 2-hour, hands-on workshop for the Section for Arctic Ecosystem Ecology, Department of Ecoscience, Aarhus University. It is written for researchers who are new to Claude Code and to the terminal.

Participants follow along in their own terminal, on a small project of their own: a coding, research or data project. By the end they can:

- start Claude Code in a project folder and run a session;
- scaffold a project with one prompt (`CLAUDE.md`, a plan, a progress log, commands and helper subagents);
- plan the work in phases, then build it one phase at a time, with checks along the way;
- choose a model, effort level and mode for the task, and use the project's helpers for review, research and documentation.

## How to use it

### Participants

1. **Before the workshop:** follow [Part A of the install guide](guides/00-install-and-terminal.md#part-a-install-and-log-in-before-the-workshop) to install Claude Code and log in (about 15 minutes).
2. **In the workshop:** follow [the short workflow guide](guides/01-short-workflow.md), step by step. Prefer a visual version? Use the [web page](https://claude.ai/artifact/JfwDG1FbJW5abwB4Gv79TY).

You do not need to download this repository. Step 1 of the workflow guide downloads the one file you need, the scaffold template:

```bash
curl -L -o WORKFLOW.md https://raw.githubusercontent.com/rasmusjen/claude-code-workshop/main/templates/WORKFLOW.md
```

On Windows, type `curl.exe` instead of `curl`.

### Facilitators

- Schedule, flow and facilitator notes: [workshop-outline.md](workshop-outline.md).
- The slide deck is built from a Python script. To rebuild it after a change:

  ```bash
  pip install python-pptx
  python slides/build_intro.py
  ```

  This writes `slides/01-introduction.pptx`. The deck uses the AU Passata font, which only shows if it is installed.

## What is in it

| File | What it is |
|---|---|
| [guides/00-install-and-terminal.md](guides/00-install-and-terminal.md) | **Before the workshop.** Install Claude Code, log in, and learn the terminal basics |
| [guides/01-short-workflow.md](guides/01-short-workflow.md) | **Start here in the workshop.** Scaffold, plan and build a project in four steps |
| [guides/02-git-supplement.md](guides/02-git-supplement.md) | Optional: add git to the workflow |
| [templates/WORKFLOW.md](templates/WORKFLOW.md) | The one-step scaffold template that participants download |
| [site/short-workflow.html](site/short-workflow.html) | Source of the visual web version of guide 01 ([published page](https://claude.ai/artifact/JfwDG1FbJW5abwB4Gv79TY)) |
| [slides/01-introduction.pptx](slides/01-introduction.pptx) | Slide deck: introduction (slides 1-8) and toolbox (slides 9-12) |
| [slides/build_intro.py](slides/build_intro.py) | Script that builds the slide deck |
| [workshop-outline.md](workshop-outline.md) | Schedule, learning goals and facilitator notes |
| [CHANGELOG.md](CHANGELOG.md) | What changed, and when |
| [CLAUDE.md](CLAUDE.md) | Instructions for Claude Code when it works on this repository |

## Maintaining this repository

- Work on a branch and open a pull request into `main`.
- Record every change in [CHANGELOG.md](CHANGELOG.md). In Claude Code, run `/changelog` to write the entry from the branch's changes.
- A Claude Code hook ([.claude/hooks/check-changelog.sh](.claude/hooks/check-changelog.sh), set up in [.claude/settings.json](.claude/settings.json)) stops Claude from committing until the branch updates `CHANGELOG.md`. For a commit that needs no entry, put `[skip changelog]` in the commit message.
- If you change the scaffold template, update the guides, the web page and the slides that describe it, and the other way round.
