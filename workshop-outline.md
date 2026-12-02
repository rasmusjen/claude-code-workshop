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

## Before the workshop (prerequisites)

Sent to participants in advance. **TBD**: exact wording and install steps per platform.

- Claude Code installed and able to log in (Windows, macOS or Linux; one install path per platform). **TBD**: licence or access route.
- A terminal they can open (PowerShell on Windows, Terminal on macOS/Linux).
- Git installed (needed for the workflow; see the scaffolding block). **TBD**: confirm.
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
5. Show the basics: how permissions are asked, how to stop, how to exit.

**Checkpoint**: everyone sees the Claude Code prompt in their own folder. Facilitators help anyone who is stuck.

**TBD**: exact commands for Windows, macOS and Linux (to be written as a guide in this repo).

## 3. The workflow in a nutshell (10 min)

A very short tour of the facilitator's own workflow. Not a deep dive: participants see the shape of it, then use it in block 5.

Outline of the idea (details **TBD**):

1. **Scope**: say what the project is and what "done" looks like.
2. **Plan**: write the plan to a file before doing any work.
3. **Execute in phases**: one phase at a time, with only the context that phase needs.
4. **Check**: tests, QC and review after each phase.
5. **Record**: keep notes and decisions in files, so a fresh session can pick up where the last one stopped.

Short live demo of the same loop on a small example. **TBD**: choose the example (for instance, tidy and plot a small flux time series).

## 4. Scaffold your project (15 min)

**TBD**: content to be provided by the facilitator. Not started on purpose.

Placeholder for what this block will do:

- Set up a project folder with the minimal structure and instruction files.
- Provide a generic scaffold that fits code, data, research and management projects.
- Participants copy the scaffold and adapt it to their own project.

**Checkpoint**: everyone has a project folder, with the scaffold, open in Claude Code.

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
1. **Plan (about 15 min)**: describe the goal, agree a plan with Claude, save it to a file. Do not execute yet.
2. **Execute (about 30 min)**: work through the plan one phase at a time. Clear or restart the session between phases when helpful, and point Claude to the plan file.
3. **Check (about 15 min)**: run the checks. Ask for a review of the result. Look at it yourself.
4. **Record (about 5 min)**: update the notes so the project can be picked up later.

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
| Introduction slides (block 1) | To do |
| Install and terminal guide, per platform | To do |
| Workflow overview and demo (block 3) | **TBD**, waiting for facilitator input |
| Project scaffold and its walkthrough guide (block 4) | **TBD**, waiting for facilitator input |
| Starter tasks and small example data (block 5) | To do |
| Participant checklist for the hands-on phase | To do |
| Handout: vocabulary table | To do |

## Open questions

1. How do participants get access to Claude Code (licence, account, cost)?
2. Which data may participants bring, given university policy?
3. Which operating systems will be used, and is the install done before the day?
4. Is git required for the workflow, or optional?
5. How many helpers are available for the hands-on block?
6. Should the hands-on block have one shared example project as a fallback?
