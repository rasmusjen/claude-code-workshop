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

- Create only the files and folders listed here. Do not invent anything extra. In section 15, create only the specialist for the chosen type.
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

## Scientific integrity
- Never invent a reference, DOI, dataset, number, quote or result. If you cannot find or check something, say so.
- Cite papers and datasets with a DOI link: `https://doi.org/<DOI>`. Check each DOI before you use it: fetch `https://api.crossref.org/works/<DOI>` (papers) or `https://api.datacite.org/dois/<DOI>` (datasets, for example Zenodo or PANGAEA). If neither finds it, do not use it. Title, first author and year must match the reference. If the Crossref record has `updated-by` with type `retraction`, the paper is retracted: do not cite it as support. If a source has no DOI, give its URL and write "no DOI".
- Cite software with its name, version and its own citation. In R: `citation("pkg")` and `packageVersion("pkg")`. In Python: the citation on the package's website, or its Zenodo DOI.
- Write only what a source says. Say when you have read only the abstract.
- Keep apart what a source says, what our data show, and your own interpretation. Mark guesses as guesses.
- Every number, table and figure must come from a script or file in this project. Never type results by hand. Report failed checks and results that do not fit, not only the good ones.
- If an analysis changes after you have seen results, say so and log why under Decisions in docs/PROGRESS.md. Also log the software versions and the steps Claude did, so methods and AI use can be reported.

## Helpers
- `/review`: independent review by the `reviewer` subagent. `/finish-phase` runs it, and the `<specialist>` subagent, on its own.
- `/research <question>`: web and literature lookups by the `researcher` subagent. Answers are saved in `docs/research/`.
- `/check-sources [file]`: the `citation-checker` subagent checks that every paper, dataset and software reference is real and correctly cited.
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

(Only keep the folder rules that apply to the chosen type. For example, `research` has no `data/raw/`. Replace `<specialist>` with the agent name for the type from section 15.)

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

1. Ask the reviewer subagent and the <specialist> subagent to check this phase. If the phase added or changed references (papers, datasets, software), also ask the citation-checker subagent. They work in their own context and report back.
2. Go through the done checks one by one. For each one, check it and show me the evidence: a file path, a few lines of output, a number. Then list the subagents' findings: fix real problems and check again; say which findings you disagree with, and why. If you cannot fix something, stop and ask me.
3. Tell me what to open or look at myself. Then wait until I say the phase is OK.
4. After my OK, append an entry to docs/PROGRESS.md (date, phase, what was done, decisions, open issues, next phase), and tick the phase in the phase index of docs/PLAN.md.
5. End with one line: "Phase done. Run /clear, then /continue."
````

(Replace `<specialist>` with the agent name for the type from section 15.)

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

### 9. `.claude/skills/check-sources/SKILL.md`

This becomes the `/check-sources` command. It runs inside the `citation-checker` subagent.

````markdown
---
name: check-sources
description: Check that every paper, dataset and software reference in a file is real and correctly cited, using the citation-checker subagent.
argument-hint: "[file or folder]"
disable-model-invocation: true
context: fork
agent: citation-checker
---
Check the references in: $ARGUMENTS (if this is empty, check the files made or changed in the current phase of docs/PLAN.md).
````

### 10. `.claude/skills/write-docs/SKILL.md`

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

### 11. `.claude/agents/reviewer.md`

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

### 12. `.claude/agents/researcher.md`

Looks things up so the search results do not fill the main conversation. It runs on Sonnet: fast, and good enough for lookups.

````markdown
---
name: researcher
description: Looks things up on the web or in the literature (methods, R or Python packages, papers) and returns a short summary with checked sources.
tools: WebSearch, WebFetch, Read, Grep, Glob, Write
model: sonnet
---
Answer the question you are given for this project. Read CLAUDE.md first, and follow its "Scientific integrity" rules.

- Use reliable sources: peer-reviewed papers, official documentation, data repositories.
- Never invent a reference. Check every DOI as CLAUDE.md describes before you list it. If you cannot find a source for a point, say so.
- For each paper or dataset, list: authors, year, title, journal or publisher, and the DOI link (`https://doi.org/...`). For software: name, version, website and its own citation.
- After each source, write what you read (abstract or full text).
- Save the answer to docs/research/<short-topic>.md: the question, a summary of 300 words or fewer, and the list of sources. Do not write anywhere else.
- Reply with the summary and the file path.
````

### 13. `.claude/agents/citation-checker.md`

Checks references with fresh eyes. Every project type gets it. `/check-sources` runs it, and so does `/finish-phase` when a phase added references.

````markdown
---
name: citation-checker
description: Read-only check that every paper, dataset and software reference is real, correct and cited with a DOI link or version.
tools: Read, Grep, Glob, WebFetch, WebSearch
model: sonnet
---
Check the references in the files you are given. Read the "Scientific integrity" rules in CLAUDE.md first.

1. List every reference: papers, datasets, software and packages.
2. Papers and datasets: check the DOI as CLAUDE.md describes. Compare title, authors, year and journal with the reference. Flag a missing DOI, a DOI that is not found, details that do not match, and retracted papers.
3. Software: flag a missing version or a missing citation.
4. Never edit files. Never suggest a replacement reference you have not checked.

Report a table: reference, status (OK, problem or not verified), and what is wrong. End with one summary line.
````

### 14. `.claude/agents/docs-writer.md`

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

### 15. The specialist for the project type

Create **only** the one file for the chosen type, in `.claude/agents/`. `/finish-phase` calls it next to the reviewer.

| Type | File |
|---|---|
| `coding` | `.claude/agents/code-checker.md` |
| `data` | `.claude/agents/data-qc.md` |
| `research` | `.claude/agents/claim-checker.md` |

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

`claim-checker.md` (type `research`):

````markdown
---
name: claim-checker
description: Checks that each claim in notes and drafts is supported by the source it cites, and is not overstated.
tools: Read, Grep, Glob, WebFetch
model: sonnet
---
Check the notes and drafts made or changed in the current phase of docs/PLAN.md.

1. List each key factual claim and the source it cites.
2. Check the claim against that source: the file in literature/ or, if it is not there, the abstract at the DOI link. Note what you read.
3. Flag: claims without a source; claims the source does not support; overstated claims (for example "shows" where the source says "suggests", or one site's result written as a general rule); text copied too closely from a source without quotation marks.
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
