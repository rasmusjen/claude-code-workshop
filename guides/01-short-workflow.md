# The short workflow: scaffold, plan, build

Four steps take you from an empty folder to a planned project that Claude builds one phase at a time.

```mermaid
flowchart LR
  A["1 Folder +<br/>WORKFLOW.md"] --> B["2 Scaffold<br/>one prompt"]
  B --> C["3 Plan<br/>Claude interviews you"]
  C --> D["4 Build<br/>one phase at a time"]
  D -->|next phase| D
  D --> Z([Done])

  classDef setup fill:#eef2f7,stroke:#5b6b82,color:#222;
  classDef plan fill:#fff4d6,stroke:#b58900,color:#222;
  classDef build fill:#e9f6ec,stroke:#2f7d4a,color:#222;
  class A,B setup;
  class C plan;
  class D build;
```

**The one idea to remember:** Claude forgets the chat, but it never forgets files. So the plan and the progress live in files:

| File | What it holds | Who changes it |
|---|---|---|
| `CLAUDE.md` | Rules Claude reads at the start of every session | You (Claude writes the first version) |
| `docs/PLAN.md` | The goal and the phases, with a tick box per phase | Claude, after you approve the plan |
| `docs/PROGRESS.md` | One short entry per finished phase | Claude, at the end of each phase |

---

## Step 1: Make a folder and get WORKFLOW.md

Open a terminal (Windows: **PowerShell**; macOS and Linux: **Terminal**). A new terminal starts in your home folder, which is a good place for the project. Type each line and press Enter.

**Windows (PowerShell)**

```powershell
mkdir soiltemp-2024
cd soiltemp-2024
curl.exe -L -o WORKFLOW.md https://raw.githubusercontent.com/rasmusjen/claude-code-workshop/main/templates/WORKFLOW.md
```

**macOS / Linux**

```bash
mkdir soiltemp-2024
cd soiltemp-2024
curl -L -o WORKFLOW.md https://raw.githubusercontent.com/rasmusjen/claude-code-workshop/main/templates/WORKFLOW.md
```

| Command | What it does |
|---|---|
| `mkdir soiltemp-2024` | Makes a new folder. Use your own project name, with no spaces. |
| `cd soiltemp-2024` | Moves you into that folder. Claude only sees the folder you are in. |
| `curl ... -o WORKFLOW.md <url>` | Downloads the scaffold template into the folder |

On Windows, type `curl.exe` (not `curl`), so the real download tool runs.

> ✅ **Checkpoint:** type `ls` and press Enter. You should see `WORKFLOW.md`.

---

## Step 2: Scaffold the project with one prompt

Start Claude Code:

```bash
claude
```

Claude Code asks **"Do you trust the files in this folder?"**. It is your own new folder, so choose **Yes**.

Send **one** of these prompts. Change the last part to your own project. No project of your own? Use one of the [starter tasks](#starter-tasks-no-project-of-your-own).

```text
Read WORKFLOW.md and scaffold this project. Type: data. Project: document and QC my 2024 soil temperature logger files.
```

```text
Read WORKFLOW.md and scaffold this project. Type: coding. Project: clean and plot half-hourly CO2 flux data for a field report.
```

```text
Read WORKFLOW.md and scaffold this project. Type: research. Project: write a structured literature summary on Arctic shrub expansion.
```

Claude Code starts in **auto mode**: it creates the project files without asking you each time. The helper files go in the protected `.claude/` folder, so Claude may ask before it writes those. If it asks, choose **Yes** (or the option that allows it for the whole session).

You should now have this (example for type `data`):

```text
soiltemp-2024/
├─ WORKFLOW.md
├─ CLAUDE.md                     rules Claude reads every session
├─ docs/
│  ├─ PLAN.md                    empty until Step 3
│  └─ PROGRESS.md                empty log
├─ data/raw/  data/processed/  metadata/
└─ .claude/
   ├─ skills/                    commands you type
   │  ├─ continue/               /continue      start the next phase
   │  ├─ finish-phase/           /finish-phase  check and close a phase
   │  ├─ review/                 /review        independent review
   │  ├─ research/               /research      look something up
   │  ├─ check-sources/          /check-sources check that references are real
   │  └─ write-docs/             /write-docs    write documentation
   └─ agents/                    helpers with their own fresh context
      ├─ reviewer.md             checks a phase (Opus)
      ├─ researcher.md           web and literature lookups (Sonnet)
      ├─ docs-writer.md          README, metadata, methods text (Sonnet)
      ├─ citation-checker.md     checks papers, data and software references (Sonnet)
      └─ data-qc.md              specialist for your project type (Sonnet)
```

| Type | Project folders |
|---|---|
| `coding` | `data/raw/` `scripts/` `output/` |
| `research` | `literature/` `notes/` `drafts/` |
| `data` | `data/raw/` `data/processed/` `metadata/` |

| Type | Specialist helper |
|---|---|
| `coding` | `code-checker`: runs your scripts and checks the output |
| `research` | `claim-checker`: checks that every claim is backed by the source it cites |
| `data` | `data-qc`: checks row counts, gaps, value ranges, units and metadata |

> ✅ **Checkpoint:** type `/` in Claude Code. The list should show `/continue`, `/finish-phase`, `/review`, `/research`, `/check-sources` and `/write-docs`.
> Not there? Type `/exit`, then start `claude` again.

**Add your own material.** Have data, notes or PDFs already? Copy them into the new folders: data into `data/raw/`, papers into `literature/`. To open the project folder in your file manager (File Explorer or Finder), ask Claude:

```text
Open this folder in my file manager.
```

Then copy your files in as you normally would.

---

## Step 3: Plan, and let Claude interview you

Planning is the step with the biggest payoff. You do not write a specification: Claude asks you questions.

```mermaid
flowchart LR
  M["/model opusplan<br/>/effort high"] --> A["Shift+Tab<br/>until plan mode"]
  A --> B["Send the<br/>planning prompt"]
  B --> C["Answer<br/>Claude's questions"]
  C --> D["Read the plan<br/>and approve"]
  D --> E["Phase 0 saves<br/>docs/PLAN.md"]
```

1. Choose the model and effort for planning. Type these two commands, pressing **Enter** after each:

   ```text
   /model opusplan
   /effort high
   ```

   `opusplan` uses Opus, the strongest model, while you plan, and Sonnet, which is faster, while Claude builds. `high` effort makes Claude think longer before it answers. [Work faster](#work-faster-models-effort-modes-and-helpers) explains more.

2. Press **Shift+Tab** until the status line at the bottom says **plan mode**. In plan mode Claude can read and ask, but it cannot change files.
3. Send the planning prompt. Replace the text in `[...]`:

   ```text
   I want to [goal, for whom, what material is already in this folder].

   Interview me with the AskUserQuestion tool about my data, choices, edge cases and what "done" looks like. Skip obvious questions. Do not write the plan until the interview is finished.

   Then write the plan as small phases, each small enough for one session. For each phase give: goal, files it touches, 1-3 done checks I can see (a file, a figure, a number), and what is out of scope. Put the riskiest unknowns first.

   Phase 0: save the plan to docs/PLAN.md in the format described in CLAUDE.md, add a first entry to docs/PROGRESS.md, then stop.
   ```

   Example of a filled-in first line:
   `I want to clean and plot half-hourly CO2 flux data from data/raw/flux_2024.csv for a field report.`

4. Answer the questions. They appear as multiple-choice boxes. Pick an option with the arrow keys and Enter, or choose **Other** to type your own answer.
5. Read the plan. Is it wrong? Say so and Claude revises it. Is it right? Approve it, and if the dialog offers to **clear context**, take that option.
6. Claude runs Phase 0: it saves the plan to `docs/PLAN.md`, writes a first line in `docs/PROGRESS.md`, and stops.

**A good done check is something you can see.**

| ❌ Can't be checked | ✅ Can be checked |
|---|---|
| "The data is cleaned" | "`data/processed/flux_2024_clean.csv` exists, with a `qc_flag` column" |
| "Nice plot" | "`output/flux_2024.png` shows daily mean NEE for June-August" |
| "Literature covered" | "`notes/summary.md` has one row per paper, 15 papers or more" |

> ✅ **Checkpoint:** open `docs/PLAN.md`. It starts with a phase index like
> `- [x] P0 Save the plan` and `- [ ] P1 ...`.

---

## Step 4: Build one phase at a time

Each phase gets a fresh, empty conversation. The commands from the scaffold do the talking for you.

Before the first phase, set the effort back to normal. Building a well-planned phase does not need long thinking, and it is faster:

```text
/effort medium
```

```mermaid
flowchart TD
  A["/clear<br/>fresh conversation"] --> B["/continue<br/>Claude says which phase is next"]
  B --> C["You: go ahead"]
  C --> D["Claude builds the phase<br/>(you watch; Esc to stop)"]
  D --> E["/finish-phase<br/>reviewer + specialist check,<br/>Claude shows evidence"]
  E --> F{"You look:<br/>is it OK?"}
  F -->|no: say what is wrong| D
  F -->|OK| G["Claude logs PROGRESS.md<br/>and ticks the phase"]
  G -->|next phase| A

  classDef you fill:#fff4d6,stroke:#b58900,color:#222;
  class C,F you;
```

| You type | What happens |
|---|---|
| `/clear` | Empties the conversation. The files stay. |
| `/continue` | Claude reads PLAN and PROGRESS, tells you the next phase and its done checks, and waits. |
| `go ahead` | Claude builds the phase. In auto mode it does routine steps without asking. |
| `/finish-phase` | The reviewer and the specialist check the phase in their own fresh context. Claude shows you the evidence for each done item and their findings. Then it asks you to look. |
| `OK` | Claude writes a PROGRESS entry and ticks the phase in PLAN. |

Watch the first minute of each phase. If Claude heads the wrong way, press **Esc** at once and say what you want instead.

> ✅ **Checkpoint:** after your first `/finish-phase`, P1 is ticked in `docs/PLAN.md` and `docs/PROGRESS.md` has a new entry for P1.

**Stopping in the middle of a phase?** Don't run `/finish-phase`. Send this instead, so the next session knows where to pick up:

```text
We stop here for today. Add a short entry to docs/PROGRESS.md: what is done in this phase, what is left, and any open issues. Do not tick the phase.
```

Next time: open a terminal, `cd` into the project folder, start `claude`, and type `/continue`.

---

## Work faster: models, effort, modes and helpers

The workflow runs without changing anything here. These settings make it faster and better, and they save your usage limit.

### Choose the model and effort

A **model** is the AI that does the work. Bigger models think better, but they are slower and use more of your usage limit. **Effort** sets how long Claude thinks before it answers.

**Three rules are enough for the workshop:**

1. Use `/model opusplan` once. It uses Opus, the strongest model, in plan mode, and Sonnet, which is faster, while Claude builds. Set `/effort high` for planning (Step 3) and `/effort medium` for building (Step 4).
2. Stuck on something hard, such as a tricky bug or a statistics choice? Write `ultrathink` anywhere in your message. Claude thinks much longer, for that one message only.
3. Claude says you hit your Opus limit? Type `/model sonnet` and keep working.

The helpers choose their own model: the reviewer uses Opus, the others use Sonnet.

| Type | What it does |
|---|---|
| `/model` | Opens the model list. Pick a model with the arrow keys and **Enter**. |
| `/effort` | Opens a slider for the effort level. `/effort high` or `/effort medium` sets it straight away. |
| `ultrathink` in a message | Extra-deep thinking for that one message |
| `/usage` | Shows how much of your usage limit you have used |

Do not use `/fast` in the workshop. It costs extra usage credits.

### Modes: Shift+Tab

The **mode** decides how much Claude may do without asking. Press **Shift+Tab** to move to the next mode. The status line at the bottom shows the current one.

```mermaid
flowchart LR
  A["auto<br/>(start mode)"] --> B["manual"]
  B --> C["accept edits"]
  C --> D["plan"]
  D --> A
```

| Mode | What Claude may do | Use it for |
|---|---|---|
| **auto** | Routine steps run without asking. A safety check blocks risky actions or asks you first. | Building phases (the normal mode) |
| **manual** | Asks before every edit and every command | When you want to approve each step |
| **accept edits** | Edits files without asking, asks before commands | Rarely needed in this workshop |
| **plan** | Reads and asks questions, but cannot change files | Planning (Step 3) and plan changes |

Auto mode is not a guarantee. Watch what Claude does, and press **Esc** if it heads the wrong way.

### Helpers: skills and subagents

Your project comes with ready-made helpers in `.claude/`:

- A **skill** is a command you type, such as `/review`. Its instructions are in `.claude/skills/<name>/SKILL.md`.
- A **subagent** is a helper with its own, fresh context. It does one job and reports back with a short summary, so your main conversation stays small and focused. Its instructions are in `.claude/agents/<name>.md`, including the model it uses.

| Command | Helper | Use it when | Example |
|---|---|---|---|
| `/review` | `reviewer` (Opus) | You want a second opinion in the middle of a phase. `/finish-phase` runs it on its own. | `/review check the unit conversions` |
| `/research <question>` | `researcher` (Sonnet) | You need facts from the web or the literature. The answer is saved in `docs/research/`. | `/research Which gap-filling methods are used for Arctic CO2 flux data?` |
| `/check-sources [file]` | `citation-checker` (Sonnet) | You want to know that every paper, dataset and package in a file is real, has a working DOI or a version, and is not retracted. `/finish-phase` runs it when a phase added references. | `/check-sources drafts/intro.md` |
| `/write-docs <what>` | `docs-writer` (Sonnet) | You need a README, metadata or a methods paragraph written from your files | `/write-docs variable descriptions for metadata/` |
| (automatic) | your specialist (Sonnet) | `/finish-phase` runs it next to the reviewer | – |

Open any of these files to see exactly what the helper is told to do. They are plain text, and you can change them.

### Scientific integrity rules

`CLAUDE.md` has a section called **Scientific integrity**. Claude reads it in every session. In short:

- Claude must never invent a reference, DOI, number or result. If it cannot check something, it says so.
- Papers and datasets are cited with a DOI link (`https://doi.org/...`). Claude looks up every DOI before using it, checks that title, author and year match, and does not cite retracted papers as support.
- Software is cited with its version and its own citation, for example `citation("mgcv")` in R.
- Every number and figure must come from a script or file in the project, and failed checks are reported too.

These rules lower the risk of errors. They do not remove it. You are still responsible for every reference and claim in your work, so open the DOI links yourself before you submit anything.

---

## Starter tasks: no project of your own?

Pick one of these. None of them needs data of your own: in the coding and data tasks, the first phase makes a small synthetic (made-up) dataset, and `_synthetic` in the file name shows that it is not real data.

Use the scaffold prompt in Step 2. In Step 3, use the first line below in place of the `I want to [...]` line of the planning prompt.

**Coding: clean and plot CO2 flux data**

```text
Read WORKFLOW.md and scaffold this project. Type: coding. Project: clean and plot half-hourly CO2 flux data for a field report.
```

```text
I want to clean and plot half-hourly CO2 flux data for a field report. I have no data yet: the first phase makes a synthetic file, data/raw/flux_2024_synthetic.csv, for June-August 2024, with short gaps and a 6-day sensor outage.
```

**Data: document and QC soil temperature loggers**

```text
Read WORKFLOW.md and scaffold this project. Type: data. Project: document and QC my 2024 soil temperature logger files.
```

```text
I want to document and QC soil temperature logger files from 2024. I have no files yet: the first phase makes hourly synthetic files for three loggers, data/raw/logger1_synthetic.csv to logger3_synthetic.csv, one with a clock offset and one with a two-week gap.
```

**Research: literature summary on Arctic shrub expansion**

```text
Read WORKFLOW.md and scaffold this project. Type: research. Project: write a structured literature summary on Arctic shrub expansion.
```

```text
I want a structured literature summary on Arctic shrub expansion: 10-15 peer-reviewed papers, one row each with region, method and main finding, as a basis for a short introduction.
```

---

## If something goes wrong

| Problem | Do this |
|---|---|
| Claude is doing the wrong thing | Press **Esc**. Then type a short correction, for example: `Stop. The plan says P2 only makes the plot. Do not change the QC step.` |
| You want to undo Claude's last edits | Type `/rewind` (or press **Esc** twice when the input line is empty) and pick the point to go back to. |
| The plan no longer fits | Switch to plan mode (**Shift+Tab**) and send the prompt below. |
| Claude forgot the plan | You are in an old conversation. Type `/clear`, then `/continue`. |
| Claude makes the same mistake twice | Ask: `Add a rule to CLAUDE.md so you don't do this again.` |

```text
The plan no longer fits. What I found: [one or two sentences].
Interview me briefly if you need decisions. Then change only the phases that are affected, and keep the finished ones.
Phase 0 of the change: update docs/PLAN.md, add a line to docs/PROGRESS.md, and stop.
```

---

## Cheat sheet

| Key or command | What it does |
|---|---|
| **Shift+Tab** | Switch mode: auto → manual → accept edits → plan |
| **Esc** | Stop Claude now |
| `/rewind` or **Esc Esc** | Undo: go back to an earlier point |
| `/clear` | Fresh, empty conversation (files stay) |
| `/continue` | Start the next phase |
| `/finish-phase` | Check and close the current phase (with the reviewer and the specialist) |
| `/review` | Independent review by the reviewer helper |
| `/research <question>` | Look something up; the answer is saved in `docs/research/` |
| `/check-sources [file]` | Check that every reference in a file is real and correctly cited |
| `/write-docs <what>` | Write a README, metadata or methods text |
| `/model opusplan` | Opus plans, Sonnet builds |
| `/effort high` / `/effort medium` | Think longer (planning) / normal (building) |
| `ultrathink` | Write it in a message for extra-deep thinking |
| `/compact` | Shrink a long conversation in the middle of a phase |
| `/exit` | Leave Claude Code |

**Next:** to keep a full history of every change, add git. See the [optional git supplement](02-git-supplement.md).
