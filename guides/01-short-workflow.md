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

Open a terminal (Windows: **PowerShell**; macOS: **Terminal**). Type each line and press Enter.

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

Have data or notes already? Copy them into the folder now, or after Step 2 into `data/raw/` or `literature/`.

---

## Step 2: Scaffold the project with one prompt

Start Claude Code:

```bash
claude
```

Send **one** of these prompts. Change the last part to your own project.

```text
Read WORKFLOW.md and scaffold this project. Type: data. Project: document and QC my 2024 soil temperature logger files.
```

```text
Read WORKFLOW.md and scaffold this project. Type: coding. Project: clean and plot half-hourly CO2 flux data for a field report.
```

```text
Read WORKFLOW.md and scaffold this project. Type: research. Project: write a structured literature summary on Arctic shrub expansion.
```

Claude asks before it creates files. Choose **Yes** (or "Yes, allow all edits during this session"). The two command files go in the protected `.claude/` folder, so Claude asks once more for those. Choose **Yes** again.

You should now have this (example for type `data`):

```text
soiltemp-2024/
├─ WORKFLOW.md
├─ CLAUDE.md                     rules Claude reads every session
├─ docs/
│  ├─ PLAN.md                    empty until Step 3
│  └─ PROGRESS.md                empty log
├─ data/raw/  data/processed/  metadata/
└─ .claude/skills/
   ├─ continue/SKILL.md          the /continue command
   └─ finish-phase/SKILL.md      the /finish-phase command
```

| Type | Project folders |
|---|---|
| `coding` | `data/raw/` `scripts/` `output/` |
| `research` | `literature/` `notes/` `drafts/` |
| `data` | `data/raw/` `data/processed/` `metadata/` |

> ✅ **Checkpoint:** type `/` in Claude Code. The list should show `/continue` and `/finish-phase`.
> Not there? Type `/exit`, then start `claude` again.

---

## Step 3: Plan, and let Claude interview you

Planning is the step with the biggest payoff. You do not write a specification: Claude asks you questions.

```mermaid
flowchart LR
  A["Shift+Tab<br/>until plan mode"] --> B["Send the<br/>planning prompt"]
  B --> C["Answer<br/>Claude's questions"]
  C --> D["Read the plan<br/>and approve"]
  D --> E["Phase 0 saves<br/>docs/PLAN.md"]
```

1. Press **Shift+Tab** until the status line at the bottom says **plan mode**. In plan mode Claude can read and ask, but it cannot change files.
2. Send the planning prompt. Replace the text in `[...]`:

   ```text
   I want to [goal, for whom, what material is already in this folder].

   Interview me with the AskUserQuestion tool about my data, choices, edge cases and what "done" looks like. Skip obvious questions. Do not write the plan until the interview is finished.

   Then write the plan as small phases, each small enough for one session. For each phase give: goal, files it touches, 1-3 done checks I can see (a file, a figure, a number), and what is out of scope. Put the riskiest unknowns first.

   Phase 0: save the plan to docs/PLAN.md in the format described in CLAUDE.md, add a first entry to docs/PROGRESS.md, then stop.
   ```

   Example of a filled-in first line:
   `I want to clean and plot half-hourly CO2 flux data from data/raw/flux_2024.csv for a field report.`

3. Answer the questions. They appear as multiple-choice boxes. Pick an option with the arrow keys and Enter, or choose **Other** to type your own answer.
4. Read the plan. Is it wrong? Say so and Claude revises it. Is it right? Approve it, and if the dialog offers to **clear context**, take that option.
5. Claude runs Phase 0: it saves the plan to `docs/PLAN.md`, writes a first line in `docs/PROGRESS.md`, and stops.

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

Each phase gets a fresh, empty conversation. The two commands from the scaffold do the talking for you.

```mermaid
flowchart TD
  A["/clear<br/>fresh conversation"] --> B["/continue<br/>Claude says which phase is next"]
  B --> C["You: go ahead"]
  C --> D["Claude builds the phase<br/>(you watch; Esc to stop)"]
  D --> E["/finish-phase<br/>Claude checks each done item"]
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
| `go ahead` | Claude builds the phase. It asks before it edits files or runs commands. |
| `/finish-phase` | Claude checks each done item and shows you the evidence. Then it asks you to look. |
| `OK` | Claude writes a PROGRESS entry and ticks the phase in PLAN. |

Watch the first minute of each phase. If Claude heads the wrong way, press **Esc** at once and say what you want instead.

> ✅ **Checkpoint:** after your first `/finish-phase`, P1 is ticked in `docs/PLAN.md` and `docs/PROGRESS.md` has one entry.

---

## If something goes wrong

| Problem | Do this |
|---|---|
| Claude is doing the wrong thing | Press **Esc**. Then type a short correction, for example: `Stop. The plan says P2 only makes the plot. Do not change the QC step.` |
| You want to undo Claude's last edits | Press **Esc** twice (or type `/rewind`) and pick the point to go back to. |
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
| **Shift+Tab** | Switch mode: normal → accept edits → plan mode |
| **Esc** | Stop Claude now |
| **Esc Esc** or `/rewind` | Undo: go back to an earlier point |
| `/clear` | Fresh, empty conversation (files stay) |
| `/continue` | Start the next phase |
| `/finish-phase` | Check and close the current phase |
| `/compact` | Shrink a long conversation in the middle of a phase |
| `/exit` | Leave Claude Code |

**Next:** to keep a full history of every change, add git. See the [optional git supplement](02-git-supplement.md).
