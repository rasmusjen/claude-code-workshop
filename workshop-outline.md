# Workshop outline (preliminary)

**Claude Code CLI: from unstructured vibe coding to structured project workflows**
Section for Arctic Ecosystem Ecology, Department of Ecoscience, Aarhus University

> Status: **preliminary draft**. Timings and wording will change. Sections marked **TBD** are waiting for input.

## At a glance

| | |
|---|---|
| **Length** | 2 h (120 min) |
| **Audience** | 10-15 researchers, mostly new to Claude Code and the terminal |
| **Format** | Guided tour: short presentation blocks, then hands-on work in your own terminal |
| **Central question** | How far can we get in 2 hours, on a project of your own choice? |
| **Main message** | Moving from unstructured vibe coding to a structured workflow is simple. It lets you plan clearly, move fast, and build checks into the process. |

## Learning goals

By the end of the session participants can:

1. Explain in a few sentences what Claude Code is and how context goes in and out.
2. Open a terminal, start Claude Code in a project folder, and run a session.
3. Set up a project folder with the structure and instructions that Claude Code reads.
4. Plan a task first and execute it later, with checks along the way.
5. Control how much context Claude gets for each phase of a task.
6. Choose a model and effort level for the task at hand, switch modes, and use the project's skills and subagents (review, research, docs writing).

## Before the workshop (prerequisites)

Sent to participants in advance. Install steps per platform: [Part A of the install and terminal guide](guides/00-install-and-terminal.md#part-a-install-and-log-in-before-the-workshop).

- Claude Code installed and able to log in (Windows, macOS or Linux; one install path per platform). **TBD**: licence or access route.
- A terminal they can open (PowerShell on Windows, Terminal on macOS/Linux).
- `curl` available (built into Windows 10/11, macOS and most Linux), to download the scaffold template.
- Git is **optional**. The core workflow does not need it; see [the git supplement](guides/02-git-supplement.md).
- **A project idea**, and ideally a small amount of their own material to bring: a dataset, a script that needs work, a manuscript draft, a literature question. Keep it small enough to make progress in about an hour.
- Do not bring sensitive or restricted data. **TBD**: check the university's data and AI policy and add a short rule here.

## Schedule

| Time | Min | Block | Mode |
|---|---|---|---|
| 0:00-0:10 | 10 | 1. Introduction | Presentation |
| 0:10-0:20 | 10 | 2. Terminal and first session | Live, follow along |
| 0:20-0:30 | 10 | 3. The workflow in a nutshell | Presentation + demo |
| 0:30-0:45 | 15 | 4. Scaffold your project | Live, follow along |
| 0:45-1:50 | 65 | 5. Hands-on: your own project | Individual, facilitators circulate |
| 1:50-2:00 | 10 | 6. Show and tell and wrap-up | Plenary |

Block 5 takes all the remaining time. If setup problems eat time at the start, shorten block 6 first (fewer demos), never block 5.

---

## 1. Introduction (max 10 min)

Slides only. No typing yet.

### 1.1 What is Claude Code? (2 min)
- An AI assistant that runs in your terminal and works directly on the files in a folder.
- It can read files, write and edit files, and run commands, not only chat.
- It works on code, but equally on text, notes, data files and documents.

### 1.2 How does it work: context in, context out (2 min)
- **Context in**: what Claude can see at any moment: your instructions, the conversation so far, the files it has read, the output of commands it ran, and any standing instructions (such as a `CLAUDE.md` file).
- **Context out**: what Claude produces: text, edits to files, commands to run.
- The context window is **finite**, and quality drops when it is full or cluttered. The core skill is giving Claude **the right context, at the right time**.
- Simple picture to draw: a box labelled "context window" with arrows in and out.

### 1.3 What is the terminal? (1 min)
- A text window where you type commands instead of clicking.
- Why Claude Code lives there: it gives direct, scriptable access to your files and tools, on any machine.
- One sentence on the folder you are "in" (the working directory), because Claude only sees that folder.
- Hands-on follows in block 2.

### 1.4 Why use the Claude Code CLI for projects? (2 min)
- **One way of working across project types**:
  - Code: scripts and analysis (R, Python)
  - Project management: planning, notes, documentation
  - Data analysis and data management: organising, documenting, versioning
  - Research writing: literature, notes, manuscripts
- **Plan now, execute later.** Write down a clear plan, then carry it out in separate steps.
- **Dose the context.** Use slash commands, linked documents and instructions files so that each task or phase gets only the context it needs. This is context engineering in practice.
- **Checks built in.** Tests, quality control and review are part of the workflow, not an afterthought.

### 1.5 Vocabulary: five phrases you will hear (3 min)
One slide, one line each. Examples from our field where possible.

| Term | One-line meaning | Example |
|---|---|---|
| **Vibe coding** | Describing what you want in loose, natural language and accepting what comes back, with little structure or checking | "Make me a plot of the flux data" and hoping |
| **Prompt engineering** | Writing a single instruction carefully so the answer is better | Specifying variables, units, plot type and output format in one message |
| **Context engineering** | Designing everything Claude sees: instructions, files, plans, tools, and what is left out | A `CLAUDE.md` that describes your site, variables and conventions |
| **Agent** | An AI that works in a loop: it decides on a step, uses a tool, looks at the result, and continues | Claude reads your data, runs a script, sees an error, fixes it |
| **Agent harness** | The software around the model that provides the tools, permissions, memory and loop. Claude Code is a harness | Reading files, running commands, asking permission before editing |

**Message to land**: most people start at vibe coding, and that is fine. This workshop is about **not getting stuck at that first step**. Going from vibe coding to a structured workflow is a small move, and it gives a clear plan, faster progress and built-in checks.

---

## 2. Terminal and first session (10 min)

Goal: everyone has Claude Code running in an empty or example folder.

1. Open the terminal (one variant per platform).
2. Create a folder for the workshop and move into it (`mkdir`, `cd`; explain each in one line).
3. Start Claude Code (`claude`) and log in if needed.
4. Send one simple prompt, such as asking Claude what it can see in the folder.
5. Show the basics: auto mode (the start mode on Team/Enterprise: routine steps run without asking, risky ones are checked), how to stop, how to exit.

**Checkpoint**: everyone sees the Claude Code prompt in their own folder. Facilitators help anyone who is stuck.

Material: [Part B of the install and terminal guide](guides/00-install-and-terminal.md#part-b-terminal-basics-and-a-first-session-block-2), with commands for Windows, macOS and Linux.

## 3. The workflow in a nutshell (10 min)

A very short tour of the facilitator's own workflow. Not a deep dive: participants see the shape of it, then use it in blocks 4 and 5. Material: [guides/01-short-workflow.md](guides/01-short-workflow.md) and its [visual web version](https://claude.ai/artifact/JfwDG1FbJW5abwB4Gv79TY) (source: `site/short-workflow.html`).

The four steps:

1. **Folder + template**: make a project folder and download `WORKFLOW.md`.
2. **Scaffold**: one prompt makes Claude build `CLAUDE.md`, `docs/PLAN.md`, `docs/PROGRESS.md`, the project folders, six commands (`/continue`, `/finish-phase`, `/review`, `/research`, `/check-sources`, `/write-docs`), five helper subagents (`reviewer`, `researcher`, `citation-checker`, `docs-writer`, plus a specialist for the project type) and scientific integrity rules in `CLAUDE.md`.
3. **Plan**: in plan mode, Claude interviews you and writes the plan as small phases, each with done checks you can see. Phase 0 saves it to `docs/PLAN.md`.
4. **Build, one phase at a time**: `/clear` → `/continue` → "go ahead" → `/finish-phase` (reviewer and specialist check, Claude shows evidence, you look, Claude logs progress) → repeat. Before planning: `/model opusplan` (Opus plans, Sonnet builds) and `/effort high`.

The point to land: the chat is forgotten, files are not. The plan and the progress live in files, so every phase can start from a fresh session.

Short live demo of the loop: clean and plot half-hourly CO2 flux data from `data/raw/flux_2024.csv` for a field report. **TBD**: prepare the small example file.

## 4. Scaffold your project (15 min)

Participants follow Steps 1 and 2 of [the short workflow guide](guides/01-short-workflow.md).

1. Make a project folder and download [`templates/WORKFLOW.md`](templates/WORKFLOW.md) with one `curl` command (Windows and macOS/Linux variants in the guide).
2. Start `claude` and send one prompt: `Read WORKFLOW.md and scaffold this project. Type: <coding|research|data>. Project: <one line>.`
3. Copy their own material (data, notes, PDFs) into the new folders.

**Checkpoint**: typing `/` in Claude Code shows `/continue`, `/finish-phase`, `/review`, `/research`, `/check-sources` and `/write-docs`. If not, `/exit` and start `claude` again.

## 5. Hands-on: your own project (65 min)

The main part of the workshop.

### Choosing a project (done in block 4, finalised here)
Each participant works on their own project. Examples across the three project types:

| Type | Example starting points |
|---|---|
| **Coding** | Clean and plot a CO2 flux time series; turn a messy script into a reusable function; write tests for a processing step |
| **Research** | Build a structured literature summary on a topic; outline a manuscript section; turn field notes into a methods draft |
| **Data management** | Document a dataset (metadata, variable descriptions); reorganise a folder of sensor files; set up versioning for a dataset |

If someone has no idea: offer two or three ready-made starter tasks. **TBD**: prepare these (ideally with small example data in the repo).

### Suggested flow for the 65 minutes
1. **Plan (about 15 min)**: Step 3 of the guide. `/model opusplan` and `/effort high`, plan mode, the planning prompt, answer the interview, approve. Phase 0 saves `docs/PLAN.md`. Do not build yet.
2. **Toolbox talk (5 min, at the first check-in)**: slides 9-12 of `slides/01-introduction.pptx`: model and effort, modes, the helpers in the project (skills and subagents), and a one-slide look at hooks, MCP and plugins. Material: the "Work faster" section of the guide.
3. **Build (about 35 min)**: Step 4 of the guide, `/effort medium`, then one phase at a time: `/clear` → `/continue` → "go ahead" → `/finish-phase`. Each `/finish-phase` checks the done items and logs progress, so checking and recording happen inside the loop.
4. **Wrap up your project (about 10 min)**: finish or pause the current phase with `/finish-phase`, so `docs/PROGRESS.md` shows where to pick up later.

### Facilitation
- With 10-15 participants, at least two people circulating (**TBD**: helpers).
- Check-in about every 15 minutes (at roughly 15, 30, 45 and 60 minutes): "Where are you? Who is stuck?"
- Encourage pairs to share problems and tricks.
- Remind people to look for the first plan file, the first check, and the first thing Claude got wrong.

## 6. Show and tell and wrap-up (10 min)

**Show and tell (about 6 min)**
- 2-3 volunteers show their screen for about 2 minutes each: goal, what worked, what did not.
- Question to the room: how far did we get in 2 hours?

**Wrap-up (about 4 min)**
- Recap the workflow: scope, plan, execute in phases, check, record.
- Where to find this material (this repository) and how to continue alone.
- Where to ask for help afterwards. **TBD**: channel or contact.
- Optional feedback form. **TBD**.

---

## Materials to prepare

| Item | Status |
|---|---|
| Introduction slides (block 1) and toolbox slides (block 5 check-in) | Done: `slides/01-introduction.pptx` (built by `slides/build_intro.py`); slides 1-8 intro, 9-12 toolbox |
| Install and terminal guide, per platform | Draft: `guides/00-install-and-terminal.md` |
| Workflow guide (blocks 3-5) | Draft: `guides/01-short-workflow.md` + web version |
| Project scaffold template (block 4) | Draft: `templates/WORKFLOW.md` |
| Optional git supplement | Draft: `guides/02-git-supplement.md` |
| Demo example data (block 3) | To do |
| Make the repository public, so the `curl` download works | To do, before the workshop |
| Starter tasks and small example data (block 5) | To do |
| Participant checklist for the hands-on phase | To do |
| Handout: vocabulary table | To do |

## Open questions

1. How do participants get access to Claude Code (licence, account, cost)?
2. Which data may participants bring, given university policy?
3. Which operating systems will be used, and is the install done before the day?
4. ~~Is git required for the workflow, or optional?~~ Decided: optional, see the git supplement.
5. How many helpers are available for the hands-on block?
6. Should the hands-on block have one shared example project as a fallback?
