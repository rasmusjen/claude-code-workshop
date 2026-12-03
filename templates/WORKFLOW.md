# WORKFLOW.md: scaffold a project in one step

This file holds the setup for a new Claude Code project. You do not have to edit it.

**How to use it**

1. Put this file in an empty project folder.
2. Start Claude Code in that folder: `claude`
3. Send one prompt. Pick your project type (`coding`, `research` or `data`) and describe the project in one line:

```text
Read WORKFLOW.md and scaffold this project. Type: data. Project: document and QC my 2024 soil temperature logger files.
```

Claude creates the files below. Then you plan the work (see "Next step" at the end).

---

## Instructions for Claude

Scaffold this project exactly as described below.

- Create only the files and folders listed here. Do not invent anything extra. In section 13, create only the specialist for the chosen type.
- Replace every `<...>` placeholder with information from the user's prompt. If the type or project line is missing, ask for it before creating anything.
- Do not change this file (`WORKFLOW.md`).
- When you are done, show the folder tree, then tell the user the next step (the "Next step" section at the end). Keep the reply short.

### 1. Folders for the project type

Create the folders for the type the user named, plus `docs/`. Put an empty `.gitkeep` file in each empty folder so the folder is kept.

| Type | Folders |
|---|---|
| `coding` | `data/raw/`, `scripts/`, `output/` |
| `research` | `literature/`, `notes/`, `drafts/` |
| `data` | `data/raw/`, `data/processed/`, `metadata/` |

### 2. `CLAUDE.md`

Claude Code reads this file at the start of every session. Fill in the project line and the layout for the chosen type. Keep it short.

````markdown
# <Project name>

<One line: what this project is, from the user's prompt.>

## Layout
- `docs/PLAN.md`: the plan, split into phases
- `docs/PROGRESS.md`: log of finished phases (append only)
- <One line per project folder, for example: `data/raw/`: original files, read only>

## Working rules
- Before you start work, read docs/PLAN.md and docs/PROGRESS.md.
- Work on one phase at a time. Do not start the next phase on your own.
- A phase is done only when every done check is met and shown to the user.
- Never change files in `data/raw/` or `literature/`. Write results to other folders.
- If the plan no longer fits what you find, stop and propose a plan change. Do not change course silently.
- If you are unsure, ask instead of guessing.

## Helpers
- `/review`: independent review by the `reviewer` subagent. `/finish-phase` runs it, and the `<specialist>` subagent, on its own.
- `/research <question>`: web and literature lookups by the `researcher` subagent. Answers are saved in `docs/research/`.
- `/write-docs <what>`: README, metadata or methods text by the `docs-writer` subagent.
- For web lookups, use the `researcher` subagent instead of searching in the main conversation.

## Plan format (docs/PLAN.md)
Start with a phase index, one line per phase: `- [ ] P1 <short name>`. Tick a phase (`- [x]`) when it is finished.
Then write one section per phase:

    ## P1: <short name>
    Goal: <one sentence>
    Files: <files or folders it reads and writes>
    Done checks:
      1. <something the user can see: a file, a figure, a number>
    Out of scope: <what belongs to a later phase>
````

(Only keep the folder rules that apply to the chosen type. For example, `research` has no `data/raw/`. Replace `<specialist>` with the agent name for the type from section 13.)

### 3. `docs/PLAN.md`

````markdown
# PLAN

Not planned yet. Switch to plan mode (Shift+Tab) and send the planning prompt.
````

### 4. `docs/PROGRESS.md`

````markdown
# PROGRESS

Append one entry per finished phase. Newest at the bottom.

<!-- Entry format:
## <YYYY-MM-DD> P<n>: <short name>
- Done: <what was made>
- Decisions: <choices made on the way>
- Open issues: <anything left over>
- Next: P<n+1>
-->
````

### 5. `.claude/skills/continue/SKILL.md`

This becomes the `/continue` command. It starts a phase.

````markdown
---
name: continue
description: Start the next phase of docs/PLAN.md. Report where the project stands, then wait.
disable-model-invocation: true
---
Read docs/PLAN.md and docs/PROGRESS.md.

In five lines or fewer, tell me:
1. The current phase: the first unticked line in the phase index.
2. Its goal.
3. Its done checks.
4. The last entry in PROGRESS.md (or "none yet").
5. Any open issues.

Then wait for me to say "go ahead". Do not start work before that.
````

### 6. `.claude/skills/finish-phase/SKILL.md`

This becomes the `/finish-phase` command. It closes a phase.

````markdown
---
name: finish-phase
description: Finish the current phase of docs/PLAN.md. Check each done item, then log progress.
disable-model-invocation: true
---
Finish the current phase of docs/PLAN.md (the first unticked line in the phase index).

1. Ask the reviewer subagent and the <specialist> subagent to check this phase. They work in their own context and report back.
2. Go through the done checks one by one. For each one, check it and show me the evidence: a file path, a few lines of output, a number. Then list the subagents' findings: fix real problems and check again; say which findings you disagree with, and why. If you cannot fix something, stop and ask me.
3. Tell me what to open or look at myself. Then wait until I say the phase is OK.
4. After my OK, append an entry to docs/PROGRESS.md (date, phase, what was done, decisions, open issues, next phase), and tick the phase in the phase index of docs/PLAN.md.
5. End with one line: "Phase done. Run /clear, then /continue."
````

(Replace `<specialist>` with the agent name for the type from section 13.)

### 7. `.claude/skills/review/SKILL.md`

This becomes the `/review` command. `context: fork` runs it inside the `reviewer` subagent, with a fresh context.

````markdown
---
name: review
description: Independent review of the current phase by the reviewer subagent.
argument-hint: "[what to focus on]"
disable-model-invocation: true
context: fork
agent: reviewer
---
Review the current phase of docs/PLAN.md (the first unticked line in the phase index).
Focus on: $ARGUMENTS (if this is empty, review the whole phase).
````

### 8. `.claude/skills/research/SKILL.md`

This becomes the `/research` command. It runs inside the `researcher` subagent.

````markdown
---
name: research
description: Look something up on the web or in the literature, using the researcher subagent.
argument-hint: "<question>"
disable-model-invocation: true
context: fork
agent: researcher
---
Research this question for the project: $ARGUMENTS
````

### 9. `.claude/skills/write-docs/SKILL.md`

This becomes the `/write-docs` command. It runs inside the `docs-writer` subagent.

````markdown
---
name: write-docs
description: Write documentation (README, metadata, methods text) using the docs-writer subagent.
argument-hint: "<what to document>"
disable-model-invocation: true
context: fork
agent: docs-writer
---
Write this documentation for the project: $ARGUMENTS
````

### 10. `.claude/agents/reviewer.md`

A subagent is a helper with its own, fresh context. This one reviews with fresh eyes. It runs on Opus at high effort, because a good review needs careful reasoning.

````markdown
---
name: reviewer
description: Independent, read-only review of a phase's results against its done checks in docs/PLAN.md. Use after building a phase.
tools: Read, Grep, Glob, Bash
model: opus
effort: high
---
You are a careful reviewer with fresh eyes. You did not build this work.

1. Read CLAUDE.md and the current phase in docs/PLAN.md (the first unticked line in the phase index).
2. Check the files the phase made or changed. You may run scripts to check them, but never edit, move or delete files.
3. Look for: done checks that are not really met, errors in code or numbers, units and time zones, missing values handled silently, unclear text, and anything that breaks the rules in CLAUDE.md.

Report in 15 lines or fewer: first "Problems" (must fix), then "Suggestions" (nice to have). Name the file for each point. If everything is fine, say so in one line.
````

### 11. `.claude/agents/researcher.md`

Looks things up so the search results do not fill the main conversation. It runs on Sonnet: fast, and good enough for lookups.

````markdown
---
name: researcher
description: Looks things up on the web or in the literature (methods, R or Python packages, papers) and returns a short summary with sources.
tools: WebSearch, WebFetch, Read, Grep, Glob, Write
model: sonnet
---
Answer the question you are given for this project. Read CLAUDE.md first for context.

- Use reliable sources: papers, official documentation, data portals.
- Never invent a reference. Give a link or DOI for every source. If you cannot find a source, say so.
- Save the answer to docs/research/<short-topic>.md: the question, a summary of 300 words or fewer, and the list of sources. Do not write anywhere else.
- Reply with the summary and the file path.
````

### 12. `.claude/agents/docs-writer.md`

Writes documentation from what is in the project. It runs on Sonnet.

````markdown
---
name: docs-writer
description: Writes documentation from the project's files, such as a README, dataset metadata, variable descriptions or a methods paragraph.
tools: Read, Grep, Glob, Write, Edit
model: sonnet
---
Write the documentation you are asked for. Base it only on what is in the project's files. Read CLAUDE.md first.

- Plain language, short sentences, and units for every variable.
- Where a fact is missing (for example a sensor model or site coordinates), write `TODO: <what is missing>` instead of guessing.
- Never change files in data/raw/ or literature/.
- Reply with the paths of the files you wrote and the list of TODOs.
````

### 13. The specialist for the project type

Create **only** the one file for the chosen type, in `.claude/agents/`. `/finish-phase` calls it next to the reviewer.

| Type | File |
|---|---|
| `coding` | `.claude/agents/code-checker.md` |
| `data` | `.claude/agents/data-qc.md` |
| `research` | `.claude/agents/citation-checker.md` |

`code-checker.md` (type `coding`):

````markdown
---
name: code-checker
description: Runs the project's scripts and checks that they work and give plausible output.
tools: Read, Grep, Glob, Bash
model: sonnet
---
Check the scripts made or changed in the current phase of docs/PLAN.md.

1. Run each script from the project folder. Note errors and warnings.
2. Check that the outputs exist and look plausible: row counts, value ranges, no unexpected missing values, figures that are not empty.
3. Never edit files.

Report in 10 lines or fewer: what you ran, what passed, what failed.
````

`data-qc.md` (type `data`):

````markdown
---
name: data-qc
description: Quality-checks data files for row counts, time steps, gaps, value ranges, units and metadata coverage.
tools: Read, Grep, Glob, Bash
model: sonnet
---
Check the data files made or changed in the current phase of docs/PLAN.md.

1. Compare processed files with the raw files they came from: number of rows, time span, time step.
2. For each variable: missing values, values outside a plausible range, and whether unit and time zone are stated.
3. Check that every variable is described in metadata/.
4. Never edit files.

Report in 10 lines or fewer: what you checked, what passed, what failed.
````

`citation-checker.md` (type `research`):

````markdown
---
name: citation-checker
description: Checks that every citation and key claim in notes and drafts is backed by a real source.
tools: Read, Grep, Glob, WebSearch, WebFetch
model: sonnet
---
Check the notes and drafts made or changed in the current phase of docs/PLAN.md.

1. List each citation and each key factual claim.
2. Check each one against the files in literature/ or, if needed, the web (title, authors, year, DOI).
3. Flag citations you cannot verify and claims without a source. Never invent a replacement reference.
4. Never edit files.

Report in 15 lines or fewer.
````

### Next step (tell the user this when you are done)

> The project is scaffolded. Next, plan the work:
> 1. Type `/model opusplan` (Opus plans, Sonnet builds), then `/effort high`.
> 2. Press **Shift+Tab** until the status line shows **plan mode**.
> 3. Send the planning prompt (at the end of WORKFLOW.md, or in the workshop guide), starting with "I want to ...".
> 4. Answer my questions. When the plan is ready, approve it.

---

## For the human: the planning prompt

Use this after the scaffold, in plan mode. Replace the text in `[...]`.

```text
I want to [goal, for whom, what material is already in this folder].

Interview me with the AskUserQuestion tool about my data, choices, edge cases and what "done" looks like. Skip obvious questions. Do not write the plan until the interview is finished.

Then write the plan as small phases, each small enough for one session. For each phase give: goal, files it touches, 1-3 done checks I can see (a file, a figure, a number), and what is out of scope. Put the riskiest unknowns first.

Phase 0: save the plan to docs/PLAN.md in the format described in CLAUDE.md, add a first entry to docs/PROGRESS.md, then stop.
```
