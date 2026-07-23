# 🚀 DSA + System Design — 90 Day Prep

A structured, day-by-day plan to crack **product-based company** interviews.
**Language:** Java · **Level:** Beginner → Job-ready · **Daily commitment:** ~3 hours · **Duration:** 90 days

> **How you use this:** Each day, open this project and tell your assistant `day 1`, `day 2`, … and you'll get exactly what to study for that day. At the end of the day, generate a PDF of what you learned and push your update to GitHub.

---

## 📌 The Daily Flow (read this once)

```
1. Open this folder in VS Code.
2. Type to your assistant:  day 5      (whatever day you're on)
   → You get: 4 DSA problems + 1 System Design topic + a 3-hour schedule,
     PLUS a full SOLUTIONS.md (brute + optimal + code) and SD notes with diagrams.
3. Attempt the 4 problems yourself in  days/dayNN/dsa/*.java
4. Check  days/dayNN/solutions/SOLUTIONS.md  for the best approach + interview tips.
5. Read + write SD notes in  days/dayNN/system-design/notes.md
6. Mark done in  days/dayNN/summary.md , tick  PROGRESS.md , add tough ones to REVISION.md.
7. Generate today's PDF:   python scripts/generate_pdf.py 5
8. Commit & push to GitHub (keeps your green streak alive).
```

That's it. Repeat daily. Advance one day at a time.

---

## 🗂️ Folder Structure

```
dsa-prep/
├── README.md                  ← you are here (the hub)
├── PROGRESS.md                ← 90-day checklist — tick as you go
├── REVISION.md                ← spaced-repetition tracker for tough problems
├── curriculum/
│   ├── 00-master-plan.md      ← full 90-day plan (topics per day)
│   └── curriculum.json        ← machine-readable plan (drives the scripts)
├── days/
│   └── dayNN/
│       ├── README.md          ← that day's plan + schedule
│       ├── dsa/               ← your Java solutions (stubs w/ hints + tests)
│       ├── solutions/         ← SOLUTIONS.md: brute+optimal+code+interview tips
│       ├── system-design/     ← SD notes w/ diagrams + how to present
│       └── summary.md         ← end-of-day recap (goes into the PDF)
├── resources/
│   ├── dsa-sheets.md          ← Striver, Love Babbar, NeetCode, LC150 links
│   ├── system-design-resources.md
│   └── java-templates.md      ← reusable Java patterns/snippets
├── templates/                 ← templates used to scaffold each new day
├── scripts/
│   ├── new_day.py             ← scaffolds a new day's folder
│   ├── generate_pdf.py        ← makes a PDF of a day's learning
│   ├── generate_tracker.py    ← builds the Excel progress tracker
│   └── requirements.txt
├── tracker/                   ← DSA-SystemDesign-Tracker.xlsx (360 problems + 90 SD)
└── pdfs/                      ← generated PDFs land here
```

---

## 🎯 What the 90 Days Cover

| Phase | Days | DSA Focus | System Design Focus |
|------|------|-----------|---------------------|
| 1. Foundations | 1–12 | Arrays, Math, Recursion, Sorting, Strings | SD Fundamentals (client-server, scaling, LB, DNS) |
| 2. Arrays & Search | 13–24 | Two pointers, Sliding window, Binary search | Databases, Indexing, Caching, CAP |
| 3. LL / Stack / Queue | 25–36 | Linked lists, Stacks, Queues, Monotonic stack | Building blocks (Kafka, CDN, rate limiting) |
| 4. Trees & Backtracking | 37–52 | Recursion, Backtracking, Trees, BST, Heaps, Tries | HLD Designs I (TinyURL, Chat, News Feed…) |
| 5. Graphs & Greedy | 53–68 | BFS/DFS, Topo sort, Dijkstra, MST, Greedy | HLD Designs II (Twitter, Uber, Payments…) |
| 6. Dynamic Programming | 69–82 | 1D/2D DP, Knapsack, LCS, LIS, DP on grids | LLD + OOP + Design patterns (Parking lot…) |
| 7. Mastery & Mocks | 83–90 | Bit manip, Math, Hard revision, Mock interviews | Estimation, trade-offs, mock interviews |

Full details: [curriculum/00-master-plan.md](curriculum/00-master-plan.md)

**Sheets we pull from:** Striver A2Z/SDE · Love Babbar 450 · NeetCode 150 · LeetCode 150.
Links: [resources/dsa-sheets.md](resources/dsa-sheets.md)

---

## 🐍 One-time Setup (PDF generator)

You picked the **Python** PDF generator. Install its dependencies once:

```powershell
cd c:\Users\Vishnu.Bharadwaj\dsa-prep
python -m pip install -r scripts/requirements.txt
```

Then generate any day's PDF:

```powershell
python scripts/generate_pdf.py 1     # makes pdfs/Day01_Summary.pdf
```

> If the PDF library fails to install on your machine, the script automatically
> falls back to producing a nicely-styled **HTML** file you can open in a browser
> and **Print → Save as PDF** (Ctrl + P). Zero friction either way.

---

## 🐙 Push Daily Updates to GitHub (make your profile shine)

### One-time setup
1. Create a new **empty** repo on GitHub named e.g. `dsa-system-design-prep`
   (do **not** let GitHub add a README — this project already has one).
2. ⚠️ **Make commits count on your profile:** GitHub only greens your contribution
   graph if the commit email is a **verified email on your GitHub account**. Your
   current git email is a work email, so set your personal one for this repo:
   ```powershell
   git config user.email "your-personal-email@example.com"
   git config user.name "vis243"
   ```
   (Tip: use your GitHub *noreply* email from GitHub → Settings → Emails if you
   prefer to keep your real email private.)
3. The repo is already initialised & committed locally on `main`, with the remote
   set to your GitHub. Just push:

```powershell
cd c:\Users\Vishnu.Bharadwaj\dsa-prep
git push -u origin main
```

### Every day (30 seconds)
```powershell
git add .
git commit -m "Day 05: Recursion + Backtracking | SD: DNS"
git push
```

Daily commits = a green contribution graph + a public, well-organized prep repo
recruiters can actually browse. Keep the commit messages descriptive (topic names).

---

## 💻 Track From Your Personal Laptop Too

Because everything lives in GitHub, syncing to another machine is easy.

**First time on the personal laptop:**
```bash
git clone https://github.com/<your-username>/dsa-system-design-prep.git
cd dsa-system-design-prep
python -m pip install -r scripts/requirements.txt   # for PDFs
```

**Every session (golden rule):**
```bash
git pull        # ALWAYS pull first — get the latest before you start
# ... do the day's work ...
git add .
git commit -m "Day 06: Hashing | SD: Load Balancing"
git push        # push when you finish
```

> 🔑 **Rule of thumb:** `git pull` *before* you start, `git push` *after* you finish,
> on **every** device. This prevents merge conflicts between your work laptop and
> personal laptop. If you ever forget and get a conflict, don't panic — the files
> are simple text; keep both changes and re-commit.

You can literally continue on your personal laptop by typing `day 7` to your
assistant there — the curriculum and your progress are all in the repo.

---

## ✅ Track Your Progress

Open [PROGRESS.md](PROGRESS.md) and tick each day off as you finish it. It doubles
as a quick "where am I?" dashboard.

---

## 🧭 Quick Commands Cheat-Sheet

| I want to… | Command |
|-----------|---------|
| Start a new day's folder | `python scripts/new_day.py 7` |
| Make a PDF of a day | `python scripts/generate_pdf.py 7` |
| See the full plan | open [curriculum/00-master-plan.md](curriculum/00-master-plan.md) |
| See my progress | open [PROGRESS.md](PROGRESS.md) |
| Track all 360 problems | open `tracker/DSA-SystemDesign-Tracker.xlsx` |
| Rebuild the tracker (⚠️ wipes progress) | `python scripts/generate_tracker.py --force` |
| Save & publish today | `git add . && git commit -m "Day 07 ..." && git push` |

Now go type **`day 1`** and let's begin. 💪
