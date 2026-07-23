#!/usr/bin/env python3
"""
generate_pdf.py — build a PDF of everything you learned on a given day.

Usage:
    python scripts/generate_pdf.py 1

It combines these (if present) into one document:
    days/dayNN/README.md
    days/dayNN/solutions/SOLUTIONS.md
    days/dayNN/system-design/notes.md
    days/dayNN/summary.md
    (+ a list of your dsa/*.java solution files)

Output:  pdfs/DayNN_Summary.pdf

Dependencies (install once):  python -m pip install -r scripts/requirements.txt
If the PDF library isn't available, the script falls back to writing a styled
HTML file you can open and print to PDF (Ctrl + P → Save as PDF).
"""
import argparse
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent

CSS = """
@page { size: A4; margin: 1.6cm; }
body { font-family: Helvetica, Arial, sans-serif; font-size: 11px; color: #1a1a1a; line-height: 1.5; }
h1 { font-size: 20px; color: #0b5394; border-bottom: 2px solid #0b5394; padding-bottom: 4px; }
h2 { font-size: 15px; color: #0b5394; margin-top: 18px; border-bottom: 1px solid #ccc; padding-bottom: 2px; }
h3 { font-size: 13px; color: #333; margin-top: 12px; }
code { background: #f2f2f2; padding: 1px 4px; font-family: Consolas, monospace; font-size: 10px; }
pre { background: #f6f8fa; border: 1px solid #ddd; padding: 8px; font-family: Consolas, monospace;
      font-size: 10px; white-space: pre-wrap; }
table { border-collapse: collapse; width: 100%; margin: 8px 0; }
th, td { border: 1px solid #bbb; padding: 4px 6px; text-align: left; font-size: 10px; }
th { background: #eaf2fb; }
blockquote { border-left: 3px solid #0b5394; margin: 8px 0; padding: 4px 10px; color: #444; background: #f7fafd; }
hr { border: none; border-top: 1px solid #ccc; margin: 16px 0; }
a { color: #0b5394; text-decoration: none; }
.footer { margin-top: 24px; font-size: 9px; color: #888; text-align: center; }
"""


def collect_markdown(day_dir: Path, day_num: int) -> str:
    parts = []
    order = [
        ("Plan", day_dir / "README.md"),
        ("Solutions & Approaches", day_dir / "solutions" / "SOLUTIONS.md"),
        ("System Design Notes", day_dir / "system-design" / "notes.md"),
        ("Daily Summary", day_dir / "summary.md"),
    ]
    for _label, path in order:
        if path.exists():
            parts.append(path.read_text(encoding="utf-8"))
            parts.append("\n\n---\n\n")

    # Append list of solution files written today.
    dsa_dir = day_dir / "dsa"
    if dsa_dir.exists():
        java_files = sorted(p.name for p in dsa_dir.glob("*.java"))
        if java_files:
            parts.append("## 💻 Solution files written today\n\n")
            for f in java_files:
                parts.append(f"- `dsa/{f}`\n")

    if not parts:
        sys.exit(f"❌ No content found in {day_dir}. Run: python scripts/new_day.py {day_num}")
    return "".join(parts)


def to_html(md_text: str, day_num: int) -> str:
    try:
        import markdown  # type: ignore
        body = markdown.markdown(
            md_text, extensions=["tables", "fenced_code", "sane_lists", "nl2br"]
        )
    except ImportError:
        # Minimal fallback: wrap raw text in <pre> so it's at least readable.
        import html
        body = "<pre>" + html.escape(md_text) + "</pre>"
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>{CSS}</style></head>
<body>
{body}
<div class="footer">Day {day_num} · DSA + System Design 90-Day Prep · auto-generated</div>
</body></html>"""


def main() -> None:
    ap = argparse.ArgumentParser(description="Generate a PDF for a given day.")
    ap.add_argument("day", type=int, help="Day number (1-90)")
    args = ap.parse_args()

    day_dir = ROOT / "days" / f"day{args.day:02d}"
    if not day_dir.exists():
        sys.exit(f"❌ {day_dir.relative_to(ROOT)} does not exist. "
                 f"Run: python scripts/new_day.py {args.day}")

    out_dir = ROOT / "pdfs"
    out_dir.mkdir(exist_ok=True)
    pdf_path = out_dir / f"Day{args.day:02d}_Summary.pdf"
    html_path = out_dir / f"Day{args.day:02d}_Summary.html"

    html = to_html(collect_markdown(day_dir, args.day), args.day)

    # Try the pure-Python PDF path (xhtml2pdf / pisa — no external binary needed).
    try:
        from xhtml2pdf import pisa  # type: ignore
    except ImportError:
        html_path.write_text(html, encoding="utf-8")
        print("⚠️  PDF library not installed. Wrote HTML instead:")
        print(f"    {html_path}")
        print("    Install PDF support:  python -m pip install -r scripts/requirements.txt")
        print("    Or just open the HTML and press Ctrl+P → Save as PDF.")
        return

    with open(pdf_path, "wb") as fh:
        result = pisa.CreatePDF(html, dest=fh, encoding="utf-8")

    if result.err:
        html_path.write_text(html, encoding="utf-8")
        print("⚠️  PDF generation hit an error; wrote HTML fallback instead:")
        print(f"    {html_path}  (open it and Ctrl+P → Save as PDF)")
    else:
        print(f"✅ PDF created: {pdf_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
