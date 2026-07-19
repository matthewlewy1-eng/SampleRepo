# The Coding Universe — a beginner's map 🗺️

You asked how to structure your "coding environment universe." This guide is
that map. Read it in pieces — you don't need all of it in one sitting. Come
back to it whenever a word or tool confuses you.

---

## 1. The big picture: how the pieces fit together

Think of coding like a **woodworking workshop**. There are a handful of tools,
and each has one job. Once you know what each one is *for*, the whole thing
stops feeling mysterious.

| The tool | The workshop analogy | What it actually is |
|----------|----------------------|---------------------|
| **Your computer** | The workshop building | Where everything happens. |
| **The language (Python)** | The material you build with (the wood) | The set of words and rules you write instructions in. |
| **The interpreter** | The machine that turns your plans into a real object | The program that *runs* your Python code. Installing "Python" installs this. |
| **A code editor (VS Code)** | Your workbench | The app where you actually type and edit code. |
| **The terminal** | The intercom you use to give orders | A text window where you type commands like `python hello.py`. |
| **Git** | A time machine for your project | Saves snapshots of your work so you can undo, compare, and never lose progress. |
| **GitHub** | An off-site storage unit + gallery | A website that stores your project in the cloud, backs it up, and lets others see it. |
| **A repository ("repo")** | One project's drawer in the workshop | A single project folder that git is tracking. `SampleRepo` is a repo. |

The everyday rhythm is just: **type code in the editor → run it in the terminal
→ save a snapshot with git → send it to GitHub.** That's the whole loop. You'll
repeat it thousands of times, and it becomes second nature fast.

---

## 2. Git and GitHub (the part everyone finds confusing at first)

These two have similar names but do different jobs.

- **Git** runs on *your computer*. It's a "save game" system for code. Every
  time you reach a good stopping point, you take a snapshot called a **commit**.
  You can always travel back to any past commit. This means you can experiment
  fearlessly — if you break something, you rewind.

- **GitHub** is a *website* (github.com). It stores a copy of your repo in the
  cloud. Think of it as Google Drive, but built specifically for code. It's your
  backup, and it's how you'd share code or work with other people someday.

A few words you'll keep hearing:

| Word | Meaning |
|------|---------|
| **commit** | A saved snapshot of your project, with a short message describing what changed. |
| **push** | Upload your local commits to GitHub. |
| **pull** | Download commits from GitHub to your computer. |
| **branch** | A parallel copy of your project where you can try things without disturbing the main version. (This project is on a branch called `claude/coding-setup-environment-ajx4tn`.) |
| **clone** | Download a whole repo from GitHub onto your computer for the first time. |

You do **not** need to memorize git commands. In the beginning you'll use maybe
five of them, listed in section 5.

---

## 3. Setting up your own computer

Right now this project lives in the cloud. To code on your *own* machine, you'll
install three free things. Do these once and you're set for years.

### Step A — Install Python
- Go to **python.org/downloads**, download the latest version, run the installer.
- **Windows users:** on the first installer screen, check the box that says
  **"Add Python to PATH"** before clicking Install. This one checkbox prevents
  the most common beginner headache.
- Verify it worked: open a terminal (see Step C) and type `python --version`
  (or `python3 --version`). You should see a version number.

### Step B — Install a code editor: VS Code
- Go to **code.visualstudio.com**, download, install.
- Open it, click the Extensions icon on the left (four little squares), search
  for **"Python"** (by Microsoft), and click Install. This makes VS Code
  understand and help you write Python.

### Step C — Find your terminal
- **Mac:** press `Cmd + Space`, type "Terminal", hit Enter. (Or use the one
  built into VS Code: menu **Terminal → New Terminal**.)
- **Windows:** search the Start menu for "PowerShell". (Or use VS Code's
  built-in terminal, same menu as above.)
- The terminal always shows you which folder it's "standing in." Commands like
  `python hello.py` only work when the terminal is standing in the folder that
  contains `hello.py`.

### Step D (optional, for later) — Install git
- Git often comes with VS Code / macOS already. Check by typing `git --version`
  in a terminal. If it's missing, get it from **git-scm.com**.

### Step E — Get THIS project onto your computer
Once git is installed, in a terminal type:
```bash
git clone https://github.com/matthewlewy1-eng/samplerepo.git
cd samplerepo
```
`clone` downloads it; `cd` ("change directory") walks the terminal into the
folder. Now `python hello.py` will run the code you're reading about.

---

## 4. What makes a *well-structured* repo

You asked about structuring things properly. Here are the habits that separate a
tidy project from a messy one — this repo already follows all of them:

1. **A README** at the top that explains what the project is and how to run it.
   It's the front door; write it for a stranger (or future you).
2. **A `.gitignore`** so junk files and secrets never get saved into git.
3. **Group related files into folders** (notice `data/` holds the data). As
   projects grow, common folders are `src/` for code, `data/` for data,
   `tests/` for tests.
4. **A `requirements.txt`** listing external packages, so anyone can recreate
   your setup with one command.
5. **Small, frequent commits** with clear messages ("add step analyzer" beats
   "stuff"). Each commit is a checkpoint you might want to return to.
6. **Never commit secrets** — passwords, API keys. That's what `.env` +
   `.gitignore` are for.

---

## 5. The five git commands you'll actually use at first

Run these in a terminal that's standing inside your project folder:

```bash
git status              # What have I changed? (run this constantly — it's free)
git add .               # Stage all my changes, getting them ready to save
git commit -m "message" # Save a snapshot, with a short note describing it
git push                # Upload my snapshots to GitHub
git pull                # Download the latest snapshots from GitHub
```

A normal work session looks like: edit files → `git status` to see what changed
→ `git add .` → `git commit -m "what I did"` → `git push`. That's it.

---

## 6. Virtual environments (a concept for a little later)

When you start installing packages like `pandas`, you'll want each project to
have its *own* isolated set of packages so they don't clash. That isolated set
is called a **virtual environment**. You don't need it yet, but here's the recipe
for when you do:

```bash
python -m venv .venv          # create a virtual environment in a .venv folder
# Turn it on:
source .venv/bin/activate     # Mac/Linux
.venv\Scripts\activate        # Windows
pip install -r requirements.txt   # install this project's packages into it
```
(The `.venv/` folder is already in `.gitignore`, so it won't clutter your repo.)

---

## 7. Your learning roadmap

A realistic order of things to learn. Don't rush — spend real time playing at
each step. Building tiny things beats watching endless tutorials.

**Phase 1 — Get comfortable (you're here)**
- [ ] Run `hello.py` and `analyze_steps.py`; read every line.
- [ ] Change values and re-run to see what happens. Break things on purpose.
- [ ] Learn the core building blocks: variables, strings, numbers, lists,
      `if` statements, `for` loops, and functions.

**Phase 2 — Make it yours**
- [ ] Install Python + VS Code locally (section 3) and clone this repo.
- [ ] Write a small script that solves a real annoyance in your life
      (rename a batch of files, add up expenses, etc.).
- [ ] Commit and push your changes with git (section 5).

**Phase 3 — Toward data & AI**
- [ ] Install `pandas` and re-do the step analysis with it.
- [ ] Try `matplotlib` to draw a chart from your data.
- [ ] Explore Jupyter notebooks — a popular tool for data work.

**Good free resources:** the official Python Tutorial (docs.python.org/3/tutorial),
"Automate the Boring Stuff with Python" (free online, perfect for your goals),
and freeCodeCamp.

---

*You don't have to understand all of this today. Bookmark it, run the code, and
come back one section at a time. Every professional started exactly where you
are now.*
