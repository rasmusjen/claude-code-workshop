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

- Create only the files and folders listed here. Do not invent anything extra.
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

(Only keep the folder rules that apply to the chosen type. For example, `research` has no `data/raw/`.)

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

1. Go through the done checks one by one. For each one, check it and show me the evidence: a file path, a few lines of output, a number. If a check fails, fix the cause and check again. If you cannot fix it, stop and ask me.
2. Tell me what to open or look at myself. Then wait until I say the phase is OK.
3. After my OK, append an entry to docs/PROGRESS.md (date, phase, what was done, decisions, open issues, next phase), and tick the phase in the phase index of docs/PLAN.md.
4. End with one line: "Phase done. Run /clear, then /continue."
````

### Next step (tell the user this when you are done)

> The project is scaffolded. Next, plan the work:
> 1. Press **Shift+Tab** until the status line shows **plan mode**.
> 2. Send the planning prompt (at the end of WORKFLOW.md, or in the workshop guide), starting with "I want to ...".
> 3. Answer my questions. When the plan is ready, approve it.

---

## For the human: the planning prompt

Use this after the scaffold, in plan mode. Replace the text in `[...]`.

```text
I want to [goal, for whom, what material is already in this folder].

Interview me with the AskUserQuestion tool about my data, choices, edge cases and what "done" looks like. Skip obvious questions. Do not write the plan until the interview is finished.

Then write the plan as small phases, each small enough for one session. For each phase give: goal, files it touches, 1-3 done checks I can see (a file, a figure, a number), and what is out of scope. Put the riskiest unknowns first.

Phase 0: save the plan to docs/PLAN.md in the format described in CLAUDE.md, add a first entry to docs/PROGRESS.md, then stop.
```
