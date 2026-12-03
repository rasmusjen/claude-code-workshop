# Before you start: install Claude Code and use the terminal

This guide has two parts:

| Part | When | Time |
|---|---|---|
| **[A. Install and log in](#part-a-install-and-log-in-before-the-workshop)** | **Before the workshop**, at your own desk | 15 min |
| **[B. Terminal basics and a first session](#part-b-terminal-basics-and-a-first-session-block-2)** | In the workshop (block 2), together | 10 min |

You do not need any terminal experience. Type each command exactly as shown and press **Enter** after each line.

Each step gives commands for **Windows** and for **macOS / Linux**. Use the one for your computer.

---

## Part A: Install and log in (before the workshop)

**What you need**

- Windows 10 (version 1809 or newer) or Windows 11, macOS 13 or newer, or a recent Linux (for example Ubuntu 20.04 or newer)
- 4 GB of memory (RAM) or more, and an internet connection
- A Claude account that includes Claude Code. The free Claude plan does not include it.
- No administrator rights and no git needed

### A1. Open a terminal

A **terminal** is a window where you type commands instead of clicking. Every computer has one built in.

| Computer | How to open it |
|---|---|
| **Windows** | Click **Start**, type `PowerShell`, and click **Windows PowerShell**. Do *not* choose "Run as administrator". |
| **macOS** | Press **Cmd+Space**, type `Terminal`, and press **Enter**. |
| **Linux** | Press **Ctrl+Alt+T**, or find **Terminal** in your applications menu. |

> ✅ **Checkpoint:** you see a window with a line that ends in `>` (Windows) or `%` or `$` (macOS/Linux), and a blinking cursor. That line is the **prompt**: the terminal is waiting for you to type.
>
> Windows example: `PS C:\Users\you>`  
> macOS example: `you@MacBook ~ %`

### A2. Install Claude Code

Copy the command for your computer, paste it into the terminal, and press **Enter**.

**Windows (PowerShell)**

```powershell
irm https://claude.ai/install.ps1 | iex
```

**macOS / Linux**

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

The command downloads the official installer from Anthropic (the company behind Claude) and runs it. You will see a few lines of progress text. It takes about a minute.

The two commands are **not** interchangeable. If you see `A parameter cannot be found that matches parameter name 'fsSL'`, you pasted the macOS/Linux command into PowerShell: use the Windows command instead.

> **Pasting into a terminal:** on Windows, right-click in the PowerShell window (or press **Ctrl+V**). On macOS, press **Cmd+V**. On Linux, press **Ctrl+Shift+V**.

### A3. Check that it worked

**Close the terminal window and open a new one** (see A1). A new window picks up the newly installed program. Then type:

```bash
claude --version
```

> ✅ **Checkpoint:** you see a version number, for example `2.1.211 (Claude Code)`. Your number may be different.
>
> Do you see `not recognized` or `command not found` instead? See [If something goes wrong](#if-something-goes-wrong).

### A4. Log in

Type:

```bash
claude
```

The first time, Claude Code asks a few setup questions. Press **Enter** to accept the suggested answer for anything you are unsure about (such as the colour theme). Then it asks how to log in:

1. Choose to log in with your **Claude account** (subscription). Claude Pro, Max, Team and Enterprise accounts all work.
2. Your web browser opens. Log in and approve access.
3. Go back to the terminal. When it says **Login successful**, press **Enter**.

The browser did not open? Press **c** in the terminal to copy the login address, then paste it into your browser. If the browser shows a code, copy it and paste it into the terminal where it says `Paste code here if prompted`.

> **TBD (facilitators):** which account participants use (licence, cost, access route) will be added here.

Claude Code may then ask **"Do you trust the files in this folder?"**. You are in your home folder now, which is fine for this test. Choose **Yes**.

> ✅ **Checkpoint:** you see a box with a `>` prompt at the bottom. Claude Code is running and waiting for a message.

### A5. Leave Claude Code

Type:

```text
/exit
```

and press **Enter**. You are back at the normal terminal prompt. You can close the window.

### Ready for the workshop?

- [ ] `claude --version` shows a version number
- [ ] `claude` starts without asking you to log in again
- [ ] You have a small project idea, and maybe some material for it (a dataset, a script, a draft). No sensitive or restricted data.

---

## Part B: Terminal basics and a first session (block 2)

We do this part together in the workshop.

### Key idea: the folder you are "in"

The terminal is always "in" one folder. This folder is called the **working directory**, and the prompt shows it:

```text
PS C:\Users\you\claude-workshop>        (Windows)
you@MacBook claude-workshop %           (macOS)
```

When you start Claude Code, **it can only see the folder you are in** (and the folders inside it). So you always move into your project folder first, then start `claude`.

### Five commands are enough

These commands work the same way in PowerShell, macOS and Linux:

| Command | What it does | Example |
|---|---|---|
| `pwd` | **p**rint **w**orking **d**irectory: shows which folder you are in | `pwd` |
| `ls` | **l**i**s**t the files and folders here | `ls` |
| `mkdir` | **m**a**k**e a new **dir**ectory (folder) | `mkdir claude-workshop` |
| `cd` | **c**hange **d**irectory: move into a folder | `cd claude-workshop` |
| `cd ..` | Move up one level, to the parent folder | `cd ..` |

**Three tricks that save typing:**

- Press **Tab** to finish a file or folder name. Type `cd cla` and press **Tab**.
- Press the **Up arrow** to get your previous command back.
- Avoid spaces in folder names. Use `flux-2024`, not `flux 2024`.

**Paths look different:** Windows writes `C:\Users\you\claude-workshop` with backslashes. macOS and Linux write `/Users/you/claude-workshop` with forward slashes. `~` means your home folder on all three.

### B1. Make a practice folder and move into it

Open a terminal (see [A1](#a1-open-a-terminal)) and type these lines one at a time:

```bash
cd ~
mkdir claude-workshop
cd claude-workshop
pwd
```

| Line | What it does |
|---|---|
| `cd ~` | Goes to your home folder, so everyone starts from the same place |
| `mkdir claude-workshop` | Makes a new, empty folder called `claude-workshop` |
| `cd claude-workshop` | Moves into it |
| `pwd` | Shows where you are now |

> ✅ **Checkpoint:** `pwd` shows a path that ends in `claude-workshop`.

### B2. Start Claude Code

```bash
claude
```

Claude Code asks **"Do you trust the files in this folder?"**. This is your own new folder, so choose **Yes**.

> ✅ **Checkpoint:** you see the Claude Code box with a `>` prompt at the bottom.

### B3. Send your first message

Type this and press **Enter**:

```text
What can you see in this folder?
```

Claude answers that the folder is empty. It can only see `claude-workshop`, not the rest of your computer.

### B4. Let Claude make a file

Type:

```text
Create a file called notes.md with three short sentences about what an eddy covariance flux tower measures.
```

Claude Code starts in **auto mode** (the status line at the bottom shows the mode). In auto mode Claude does routine steps, like creating a file in your folder, **without asking**. A built-in safety check stops actions that look risky, or asks you first.

When Claude does ask, you see what it wants to do and a short list of choices, for example:

| Choice | What it means |
|---|---|
| **Yes** | Allow this one action |
| **Yes, and don't ask again …** | Allow this kind of action for the rest of the session |
| **No** | Refuse. You can then type what Claude should do instead. |

Use the **arrow keys** and **Enter** to choose. You can switch modes with **Shift+Tab**; the [short workflow guide](01-short-workflow.md#modes-shifttab) explains the modes.

> ✅ **Checkpoint:** Claude says it created `notes.md`. Ask `What files are in this folder now?` and it lists `notes.md`.

### B5. Stop, get help, and leave

| Key or command | What it does |
|---|---|
| **Esc** | Stop Claude in the middle of an answer. Then type a correction. |
| `/` | Shows the list of commands. Keep typing to filter it. |
| `/help` | Shows help |
| `/exit` | Leave Claude Code and go back to the terminal. Pressing **Ctrl+C** twice does the same. |

Try it: type `/exit` and press **Enter**. Then type `ls`.

> ✅ **Checkpoint:** you are back at the terminal prompt, and `ls` shows `notes.md`. The file stays on your computer after Claude Code exits.

**Next:** go back to your home folder with `cd ~`, then follow [the short workflow guide](01-short-workflow.md) to set up your own project.

---

## If something goes wrong

| Problem | Do this |
|---|---|
| `claude` is `not recognized` (Windows) or `command not found` (macOS/Linux) | Close **all** terminal windows and open a new one. Still failing? Run the install command from [A2](#a2-install-claude-code) again and read the last lines it prints. If it says Claude Code is installed but **not in your PATH** (the list of places the terminal looks for programs), follow the fix below. |
| `A parameter cannot be found that matches parameter name 'fsSL'` | You used the macOS/Linux command in Windows PowerShell. Use the Windows command from [A2](#a2-install-claude-code). |
| `'irm' is not recognized` | You are in the old Command Prompt, not PowerShell. Open **Windows PowerShell** (see [A1](#a1-open-a-terminal)). |
| The install fails with `403`, `unexpected token '<'` or certificate errors | The university network or a proxy may be blocking the download. Try another network (for example eduroam or home), or ask IT. |
| The browser does not open when you log in | Press **c** in the terminal to copy the login address and paste it into your browser. |
| `Not logged in` or `Login expired` | Type `/login` inside Claude Code and log in again. |
| Something else is wrong | Run `claude doctor` in the terminal. It checks your installation and lists problems. Show the output to a facilitator. |
| You typed a command and nothing seems to happen | The command may still be running. Wait a few seconds. To cancel a terminal command, press **Ctrl+C**. |
| You are in the wrong folder | Type `/exit` to leave Claude Code, `cd` to the right folder, and start `claude` again. |
| The text is too small | Windows/Linux: **Ctrl** and **+**. macOS: **Cmd** and **+**. |

### Fix: add Claude Code to your PATH (Windows)

Paste these two lines into PowerShell, one at a time, and press **Enter** after each:

```powershell
$currentPath = [Environment]::GetEnvironmentVariable('PATH', 'User')
[Environment]::SetEnvironmentVariable('PATH', "$currentPath;$env:USERPROFILE\.local\bin", 'User')
```

They add the folder where Claude Code was installed to your PATH. Nothing is printed. Close PowerShell, open a new window, and try `claude --version` again.

On macOS or Linux, the installer prints the exact line to run if this is needed. Copy that line, run it, and open a new terminal.

### Updating Claude Code

Claude Code updates itself in the background. To update by hand, run `claude update` in the terminal.

Official help: [setup](https://code.claude.com/docs/en/setup) and [troubleshooting installation](https://code.claude.com/docs/en/troubleshoot-install).
