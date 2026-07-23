#!/usr/bin/env python3
"""
generate_tracker.py — build an Excel progress tracker from the curriculum.

Creates tracker/DSA-SystemDesign-Tracker.xlsx with 4 sheets:
  1. Dashboard              — auto-calculating progress stats
  2. DSA Tracker            — 360 rows (90 days x 4 problems), dropdowns + colour
  3. System Design Tracker  — 90 rows
  4. Resources              — curated free DSA + System Design links

Usage:
    python scripts/generate_tracker.py            # won't overwrite an existing file
    python scripts/generate_tracker.py --force    # regenerate (WIPES your progress!)

Dependency:  python -m pip install openpyxl
"""
import argparse
import json
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent
CURRICULUM = ROOT / "curriculum" / "curriculum.json"
OUT = ROOT / "tracker" / "DSA-SystemDesign-Tracker.xlsx"

# ---- styling ----------------------------------------------------------------
NAVY = "0B5394"
HEADER_FONT = Font(color="FFFFFF", bold=True, size=11)
HEADER_FILL = PatternFill("solid", fgColor=NAVY)
TITLE_FONT = Font(color=NAVY, bold=True, size=16)
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
LEFT = Alignment(horizontal="left", vertical="center", wrap_text=True)
LINK_FONT = Font(color="0563C1", underline="single")
THIN = Side(style="thin", color="D0D0D0")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
GREEN = PatternFill("solid", fgColor="C6EFCE")   # Done
YELLOW = PatternFill("solid", fgColor="FFEB9C")  # In Progress
ORANGE = PatternFill("solid", fgColor="FFD9B3")  # Revisit


def style_header(ws, ncols, row=1):
    for c in range(1, ncols + 1):
        cell = ws.cell(row=row, column=c)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = CENTER
        cell.border = BORDER


def set_widths(ws, widths):
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w


def add_dropdown(ws, col_letter, options, last_row):
    dv = DataValidation(type="list", formula1=f'"{options}"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"{col_letter}2:{col_letter}{last_row}")


# ---- sheet builders ---------------------------------------------------------
def build_dsa(ws, days):
    headers = ["Day", "Phase", "DSA Topic", "#", "Problem", "Difficulty", "Source",
               "Link", "Status", "Solved Solo?", "Time Complexity", "Date Done",
               "Revisit?", "Notes"]
    ws.append(headers)
    style_header(ws, len(headers))

    for entry in days:
        problems = entry.get("problems", [])
        for i in range(4):
            p = problems[i] if i < len(problems) else None
            row = [
                entry["day"], entry["phase"], entry["dsaTopic"], i + 1,
                p["name"] if p else "(assigned on this day)",
                p["difficulty"] if p else "",
                p["source"] if p else "",
                "", "Not Started", "", "", "", "No", "",
            ]
            ws.append(row)
            r = ws.max_row
            if p:
                link_cell = ws.cell(row=r, column=8, value="Open ↗")
                link_cell.hyperlink = p["link"]
                link_cell.font = LINK_FONT
                link_cell.alignment = CENTER

    last = ws.max_row
    for r in range(2, last + 1):
        for c in range(1, len(headers) + 1):
            cell = ws.cell(row=r, column=c)
            cell.border = BORDER
            cell.alignment = CENTER if c in (1, 4, 6, 9, 10, 12, 13) else LEFT

    add_dropdown(ws, "I", "Not Started,In Progress,Done", last)
    add_dropdown(ws, "J", "Yes,No", last)
    add_dropdown(ws, "M", "Yes,No", last)

    rng = f"A2:N{last}"
    ws.conditional_formatting.add(rng, FormulaRule(formula=['$I2="Done"'], fill=GREEN))
    ws.conditional_formatting.add(rng, FormulaRule(formula=['$I2="In Progress"'], fill=YELLOW))
    ws.conditional_formatting.add(rng, FormulaRule(formula=['$M2="Yes"'], fill=ORANGE))

    set_widths(ws, [5, 26, 30, 4, 34, 10, 16, 8, 13, 12, 16, 12, 9, 30])
    ws.freeze_panes = "E2"
    ws.auto_filter.ref = f"A1:N{last}"
    return last


def build_sd(ws, days):
    headers = ["Day", "Phase", "System Design Topic", "Focus / What to learn",
               "Status", "Confidence", "Date Done", "Notes"]
    ws.append(headers)
    style_header(ws, len(headers))

    for entry in days:
        ws.append([
            entry["day"], entry["phase"], entry["sdTopic"], entry.get("sdFocus", ""),
            "Not Started", "", "", "",
        ])

    last = ws.max_row
    for r in range(2, last + 1):
        for c in range(1, len(headers) + 1):
            cell = ws.cell(row=r, column=c)
            cell.border = BORDER
            cell.alignment = CENTER if c in (1, 5, 6, 7) else LEFT

    add_dropdown(ws, "E", "Not Started,In Progress,Done", last)
    add_dropdown(ws, "F", "Low,Medium,High", last)
    ws.conditional_formatting.add(
        f"A2:H{last}", FormulaRule(formula=['$E2="Done"'], fill=GREEN))
    ws.conditional_formatting.add(
        f"A2:H{last}", FormulaRule(formula=['$E2="In Progress"'], fill=YELLOW))

    set_widths(ws, [5, 26, 34, 52, 13, 12, 12, 32])
    ws.freeze_panes = "C2"
    ws.auto_filter.ref = f"A1:H{last}"
    return last


def build_resources(ws):
    headers = ["Category", "Resource", "Link", "Notes"]
    ws.append(headers)
    style_header(ws, len(headers))

    rows = [
        ("DSA — Sheet", "Striver A2Z DSA Sheet", "https://takeuforward.org/strivers-a2z-dsa-course/strivers-a2z-dsa-course-sheet-2/", "Best step-by-step for beginners"),
        ("DSA — Sheet", "Striver SDE Sheet", "https://takeuforward.org/interviews/strivers-sde-sheet-top-coding-interview-problems/", "Interview crunch (79 problems)"),
        ("DSA — Sheet", "Love Babbar 450 (GfG)", "https://www.geeksforgeeks.org/dsa/dsa-sheet-by-love-babbar/", "Classic 450 tracker"),
        ("DSA — Sheet", "NeetCode 150", "https://neetcode.io/practice", "Pattern-based mastery"),
        ("DSA — Sheet", "NeetCode Roadmap", "https://neetcode.io/roadmap", "Visual topic order"),
        ("DSA — Sheet", "LeetCode Top Interview 150", "https://leetcode.com/studyplan/top-interview-150/", "Official interview set"),
        ("DSA — Sheet", "LeetCode 75", "https://leetcode.com/studyplan/leetcode-75/", "Shorter core set"),
        ("DSA — Video", "Striver (takeUforward) YouTube", "https://www.youtube.com/@takeUforward", "Free video solutions"),
        ("DSA — Video", "NeetCode YouTube", "https://www.youtube.com/@NeetCode", "Clear explanations"),
        ("DSA — Video", "Aditya Verma (DP/Recursion)", "https://www.youtube.com/@AdityaVermaTheProgrammingLord", "Best DP & recursion playlists"),
        ("SD — Core", "System Design Primer (GitHub)", "https://github.com/donnemartin/system-design-primer", "The classic free repo"),
        ("SD — Core", "ByteByteGo Blog", "https://blog.bytebytego.com/", "Great visual explanations"),
        ("SD — Core", "Hello Interview — SD in a Hurry", "https://www.hellointerview.com/learn/system-design/in-a-hurry/introduction", "Free structured guide"),
        ("SD — Core", "roadmap.sh — System Design", "https://roadmap.sh/system-design", "Topic roadmap"),
        ("SD — Video", "Gaurav Sen YouTube", "https://www.youtube.com/@gkcs", "Beginner-friendly SD"),
        ("SD — Video", "ByteByteGo YouTube", "https://www.youtube.com/@ByteByteGo", "Animated deep dives"),
        ("SD — Video", "System Design Interview YouTube", "https://www.youtube.com/@SystemDesignInterview", "Full mock designs"),
        ("SD — Video", "codeKarle YouTube", "https://www.youtube.com/@codeKarle", "Real interview designs"),
        ("SD — Video", "Tech Dummies (Narendra L)", "https://www.youtube.com/@TechDummiesNarendraL", "Detailed case studies"),
        ("SD — LLD", "Concept && Coding (LLD in Java)", "https://www.youtube.com/@ConceptandCoding", "Low-level design in Java"),
        ("SD — LLD", "Awesome Low Level Design (GitHub)", "https://github.com/ashishps1/awesome-low-level-design", "LLD problems + solutions"),
        ("SD — LLD", "Refactoring Guru — Design Patterns", "https://refactoring.guru/design-patterns", "Patterns w/ Java examples"),
        ("SD — Extra", "Awesome Scalability (GitHub)", "https://github.com/binhnguyennus/awesome-scalability", "Huge curated list"),
        ("SD — Extra", "High Scalability blog", "http://highscalability.com/", "Real architecture write-ups"),
        ("SD — Book", "Designing Data-Intensive Applications", "https://dataintensive.net/", "The SD bible (Kleppmann)"),
    ]
    for cat, name, link, note in rows:
        ws.append([cat, name, "Open ↗", note])
        r = ws.max_row
        lc = ws.cell(row=r, column=3)
        lc.hyperlink = link
        lc.font = LINK_FONT
        lc.alignment = CENTER
        for c in range(1, 5):
            ws.cell(row=r, column=c).border = BORDER
            if c != 3:
                ws.cell(row=r, column=c).alignment = LEFT
    set_widths(ws, [16, 42, 10, 40])
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:D{ws.max_row}"


def build_dashboard(ws, dsa_last, sd_last):
    ws.merge_cells("A1:C1")
    ws["A1"] = "📊 DSA + System Design — Progress Dashboard"
    ws["A1"].font = TITLE_FONT
    ws["A1"].alignment = LEFT

    def label(cell, text, bold=True, color=None):
        ws[cell] = text
        ws[cell].font = Font(bold=bold, color=color or "000000")

    label("A3", "🧮 DSA Problems", color=NAVY)
    label("A4", "Total", False); ws["B4"] = 360
    label("A5", "Completed", False)
    ws["B5"] = f'=COUNTIF(\'DSA Tracker\'!I2:I{dsa_last},"Done")'
    label("A6", "Completion", False)
    ws["B6"] = "=IFERROR(B5/B4,0)"; ws["B6"].number_format = "0.0%"
    label("A7", "In Progress", False)
    ws["B7"] = f'=COUNTIF(\'DSA Tracker\'!I2:I{dsa_last},"In Progress")'
    label("A8", "To Revisit", False)
    ws["B8"] = f'=COUNTIF(\'DSA Tracker\'!M2:M{dsa_last},"Yes")'

    label("A10", "🏛️ System Design Topics", color=NAVY)
    label("A11", "Total", False); ws["B11"] = 90
    label("A12", "Completed", False)
    ws["B12"] = f'=COUNTIF(\'System Design Tracker\'!E2:E{sd_last},"Done")'
    label("A13", "Completion", False)
    ws["B13"] = "=IFERROR(B12/B11,0)"; ws["B13"].number_format = "0.0%"

    label("A15", "Days completed (SD done)", False)
    ws["B15"] = "=B12"
    label("A16", "Days remaining", False)
    ws["B16"] = "=B11-B12"

    ws["A18"] = ("Tip: update the 'DSA Tracker' and 'System Design Tracker' sheets as "
                 "you go — these numbers recalculate automatically.")
    ws["A18"].font = Font(italic=True, color="666666")

    set_widths(ws, [30, 14, 4])
    for r in range(3, 17):
        ws[f"B{r}"].alignment = CENTER


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true", help="Overwrite existing tracker (wipes progress)")
    args = ap.parse_args()

    if not CURRICULUM.exists():
        sys.exit(f"❌ Curriculum not found: {CURRICULUM}")
    if OUT.exists() and not args.force:
        sys.exit(f"⚠️  {OUT.relative_to(ROOT)} already exists. Use --force to regenerate "
                 "(this WIPES your tracked progress).")

    days = json.loads(CURRICULUM.read_text(encoding="utf-8"))["days"]

    wb = Workbook()
    dash = wb.active
    dash.title = "Dashboard"
    dsa_ws = wb.create_sheet("DSA Tracker")
    sd_ws = wb.create_sheet("System Design Tracker")
    res_ws = wb.create_sheet("Resources")

    dsa_last = build_dsa(dsa_ws, days)
    sd_last = build_sd(sd_ws, days)
    build_resources(res_ws)
    build_dashboard(dash, dsa_last, sd_last)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT)
    print(f"✅ Tracker created: {OUT.relative_to(ROOT)}")
    print(f"   DSA rows: {dsa_last - 1}  ·  System Design rows: {sd_last - 1}")


if __name__ == "__main__":
    main()
