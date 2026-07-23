#!/usr/bin/env python3
"""
new_day.py — scaffold a day's folder for the 90-day DSA + System Design plan.

Usage:
    python scripts/new_day.py 1
    python scripts/new_day.py 7 --force   # overwrite existing files

It reads curriculum/curriculum.json and creates:
    days/dayNN/README.md
    days/dayNN/dsa/<Problem>.java   (one stub per assigned problem)
    days/dayNN/system-design/notes.md
    days/dayNN/summary.md

Existing files are left untouched unless --force is given.
"""
import argparse
import datetime as _dt
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent
CURRICULUM = ROOT / "curriculum" / "curriculum.json"


def load_day(day_num: int) -> dict:
    if not CURRICULUM.exists():
        sys.exit(f"❌ Curriculum not found at {CURRICULUM}")
    data = json.loads(CURRICULUM.read_text(encoding="utf-8"))
    for entry in data["days"]:
        if entry["day"] == day_num:
            return entry
    sys.exit(f"❌ Day {day_num} is not in the curriculum (valid: 1–{len(data['days'])}).")


def write(path: Path, content: str, force: bool) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and not force:
        return f"  • skipped (exists): {path.relative_to(ROOT)}"
    path.write_text(content, encoding="utf-8")
    return f"  ✓ wrote: {path.relative_to(ROOT)}"


def java_stub(day: int, p: dict) -> str:
    cls = p["className"]
    return f"""/*
 * Day {day} — {p['name']} ({p['difficulty']})
 * Source: {p['source']}
 * Link:   {p['link']}
 *
 * Problem summary:
 *   TODO: read the link, then write the key points/constraints here in your words.
 *
 * Plan (fill as you go):
 *   [ ] Understand problem + do 1 example by hand
 *   [ ] Brute force idea + its time/space complexity
 *   [ ] Optimal idea + its time/space complexity
 *   [ ] Code it, then test edge cases (empty, 1 element, duplicates, negatives)
 *
 * Final complexity:
 *   Time:  O(?)
 *   Space: O(?)
 */
import java.util.*;

public class {cls} {{

    // TODO: paste the method signature from LeetCode and implement it below.
    // Example: public int[] solve(int[] nums, int target) {{ ... }}

    public static void main(String[] args) {{
        {cls} sol = new {cls}();
        // TODO: add a couple of example tests and print the results.
        System.out.println("Day {day}: {p['name']} — implement the solution above, then test here.");
    }}
}}
"""


def build_readme(entry: dict) -> str:
    day = entry["day"]
    problems = entry.get("problems", [])
    if problems:
        lines = []
        for i, p in enumerate(problems, 1):
            lines.append(
                f"### {i}. {p['name']} — {p['difficulty']}  ·  _{p['source']}_\n"
                f"🔗 {p['link']}  \n"
                f"➡️ Solve in `dsa/{p['className']}.java`\n"
            )
        problem_block = "\n".join(lines)
    else:
        problem_block = (
            "> Problems for this topic are assigned live. Type **`day "
            f"{day}`** to your assistant to get 4 curated problems, **or** pick 4 "
            f"for **{entry['dsaTopic']}** yourself from `resources/dsa-sheets.md` "
            "(Striver / Love Babbar / NeetCode / LC150) and add your `.java` files in `dsa/`.\n"
        )

    return f"""# 📅 Day {day} — {entry['phase']}

> **Today:** {entry['dsaTopic']} (DSA) + {entry['sdTopic']} (System Design)
> **Time budget:** ~3 hours

## ⏱️ Schedule
| Time | Block |
|------|-------|
| 0:00–0:15 | Warm-up: re-solve 1 problem from yesterday from memory |
| 0:15–2:00 | DSA — 4 problems (below) |
| 2:00–2:10 | Break |
| 2:10–2:55 | System Design — {entry['sdTopic']} |
| 2:55–3:00 | Fill `summary.md`, generate PDF, commit & push |

## 🧮 DSA — {entry['dsaTopic']}
{problem_block}

_Method: see the 25-minute solving routine in `resources/dsa-sheets.md`._

## 🏛️ System Design — {entry['sdTopic']}
{entry['sdFocus']}

Write notes in `system-design/notes.md`. Use the HLD/LLD framework in
`resources/system-design-resources.md`.

## ✅ Done when
- [ ] All 4 problems solved & tested (or watched, then re-coded from memory)
- [ ] Read `solutions/SOLUTIONS.md` (brute + optimal) after your own attempt
- [ ] System design notes written in your own words
- [ ] `summary.md` filled in + marked done
- [ ] PDF generated (`python scripts/generate_pdf.py {day}`) & pushed to GitHub
"""


def build_solutions(entry: dict) -> str:
    day = entry["day"]
    problems = entry.get("problems", [])
    header = (
        f"# 🧠 Day {day} — Solutions & Approaches\n\n"
        "> Study doc + revision sheet. For each problem: brute force -> optimal ->\n"
        "> full Java code -> complexity -> how to explain it in an interview.\n"
        "> **Attempt each problem yourself first** (in `dsa/`), THEN read this.\n\n"
    )
    if not problems:
        return header + (
            "_Full worked solutions are added when you start this day. Type "
            f"`day {day}` to your assistant to fill them in._\n"
        )
    blocks = []
    for i, p in enumerate(problems, 1):
        blocks.append(
            f"## {i}. {p['name']} ({p['difficulty']})\n"
            f"🔗 {p['link']}  ·  _{p['source']}_\n\n"
            "**Problem (in one line):** TODO\n\n"
            "### 🐌 Brute force\n- Idea: TODO\n- Time: O(?) · Space: O(?)\n\n"
            "### ⚡ Optimal\n- Idea / pattern: TODO\n- Time: O(?) · Space: O(?)\n\n"
            "```java\n// TODO: full runnable optimal solution\n```\n\n"
            "### 🎤 How to explain in the interview\n"
            "1. Restate + clarify constraints.\n"
            "2. Brute force + its complexity.\n"
            "3. Key insight that unlocks the optimal.\n"
            "4. Walk the optimal on a small example.\n"
            "5. Final complexity + edge cases.\n\n"
            "### 🔑 Pattern to remember\nTODO\n"
        )
    return header + "\n---\n\n".join(blocks)


def build_notes(entry: dict) -> str:
    return f"""# 🏛️ System Design Notes — Day {entry['day']}: {entry['sdTopic']}

**Focus:** {entry['sdFocus']}

## What is it? (in my own words)


## Why does it matter / what problem does it solve?


## Key points
- 
- 
- 

## Diagram / mental model
```
(sketch the architecture or flow here)
```

## Trade-offs / when to use (and when NOT to)
- 

## Real-world examples
- 

## One-line takeaway I must remember

"""


def build_summary(entry: dict) -> str:
    today = _dt.date.today().isoformat()
    problems = entry.get("problems", [])
    rows = []
    for i in range(1, 5):
        name = problems[i - 1]["name"] if i - 1 < len(problems) else ""
        diff = problems[i - 1]["difficulty"] if i - 1 < len(problems) else ""
        rows.append(f"| {i} | {name} | {diff} | Yes / No | | |")
    table = "\n".join(rows)

    return f"""# 📝 Day {entry['day']} Summary — {today}

**Topics:** {entry['dsaTopic']} · {entry['sdTopic']}
**Time spent:** ___ hours

## 🧮 DSA — Problems solved
| # | Problem | Difficulty | Solved solo? | Time complexity | Space |
|---|---------|-----------|--------------|-----------------|-------|
{table}

### 💡 Key DSA learnings (in my own words)
- 
- 

### 🔁 Problems to revisit
- 

## 🏛️ System Design — {entry['sdTopic']}
### Key points I learned
- 
- 
- 

### Trade-offs / when to use
- 

## 🎯 Tomorrow's focus
- 

## 😅 Mistakes / confusions to clear up
- 
"""


def main() -> None:
    ap = argparse.ArgumentParser(description="Scaffold a day's folder.")
    ap.add_argument("day", type=int, help="Day number (1-90)")
    ap.add_argument("--force", action="store_true", help="Overwrite existing files")
    args = ap.parse_args()

    entry = load_day(args.day)
    day_dir = ROOT / "days" / f"day{args.day:02d}"

    results = []
    results.append(write(day_dir / "README.md", build_readme(entry), args.force))
    results.append(write(day_dir / "solutions" / "SOLUTIONS.md", build_solutions(entry), args.force))

    problems = entry.get("problems", [])
    if problems:
        for p in problems:
            results.append(
                write(day_dir / "dsa" / f"{p['className']}.java", java_stub(args.day, p), args.force)
            )
    else:
        results.append(
            write(
                day_dir / "dsa" / "README.md",
                f"# Day {args.day} — {entry['dsaTopic']}\n\n"
                "Add your 4 solution files here (e.g. `MyProblem.java`).\n"
                "Pick problems from `resources/dsa-sheets.md` for this topic, "
                "or ask your assistant `day "
                f"{args.day}` for a curated set.\n",
                args.force,
            )
        )

    results.append(write(day_dir / "system-design" / "notes.md", build_notes(entry), args.force))
    results.append(write(day_dir / "summary.md", build_summary(entry), args.force))

    print(f"\n📅 Day {args.day} — {entry['phase']}")
    print(f"   DSA: {entry['dsaTopic']}")
    print(f"   System Design: {entry['sdTopic']}\n")
    print("\n".join(results))
    print(f"\n➡️  Open days/day{args.day:02d}/README.md to begin. Good luck! 💪")


if __name__ == "__main__":
    main()
