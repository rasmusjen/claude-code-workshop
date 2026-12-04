# Optional: add git to the workflow

> **Optional.** The workflow in [the short workflow guide](01-short-workflow.md) works without git. Add git when the basic loop feels natural.

**Why bother?** `/rewind` only undoes Claude's own edits in the current conversation. Git keeps a saved snapshot (a *commit*) after every phase, so you can always see what changed and go back to any phase.

```mermaid
flowchart LR
  P1["P1 done"] -->|commit| C1(("snapshot 1"))
  P2["P2 done"] -->|commit| C2(("snapshot 2"))
  P3["P3 done"] -->|commit| C3(("snapshot 3"))
  C1 --- C2 --- C3
```

## Step 1: Check that git is installed

```bash
git --version
```

You should see something like `git version 2.47.0`. If you see an error instead, install git from [git-scm.com](https://git-scm.com/downloads) and open a new terminal.

**First time you use git on this computer?** Tell git your name and email. Git writes them into every snapshot. Use your own name and email, keep the quotes, and run each line once:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.org"
```

Nothing is printed. Without this, the first commit in Step 2 fails with `Please tell me who you are`.

## Step 2: Turn the project folder into a git repository

Run this once, inside the project folder, after the scaffold (Step 2 of the guide):

```bash
git init
```

You should see `Initialized empty Git repository in ...`.

Ask Claude to make the first snapshot:

```text
Make a .gitignore that ignores data/raw/ and large output files, then commit everything with the message "chore: scaffold project".
```

## Step 3: Commit at the end of every phase

Add one step to `.claude/skills/finish-phase/SKILL.md`, so `/finish-phase` saves a snapshot for you. Ask Claude:

```text
Edit .claude/skills/finish-phase/SKILL.md: after step 4, add a step that commits all changes with a message like "docs: P1 read and check logger files".
```

> ✅ **Checkpoint:** after your next `/finish-phase`, run `git log --oneline`. You should see one line per finished phase.

## Useful git commands

| Command | What it does |
|---|---|
| `git status` | Shows which files changed since the last commit |
| `git log --oneline` | Lists the snapshots, newest first |
| `git diff` | Shows exactly what changed (press `q` to leave) |

## Later: GitHub

When you want a backup online or want to share with colleagues, you can push the repository to GitHub. A common setup is one branch and one pull request per phase. That is beyond this workshop. Ask Claude to walk you through it when you need it.
