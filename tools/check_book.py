#!/usr/bin/env python3
"""Check that the EPUB, the PDF and FULL_MANUSCRIPT.md hold every word of chapter_01..08.md.

Run after tools/build_book.py. Needs pdftotext (poppler-utils) for the PDF.
"""
import html
import pathlib
import re
import shutil
import subprocess
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
problems = []


def words(text):
    return re.findall(r"[^\W_]+(?:['’][^\W_]+)*", text)


def letters(text):
    return re.sub(r"\W", "", text).lower()


chapters = [(ROOT / f"chapter_{i:02d}.md").read_text(encoding="utf-8") for i in range(1, 9)]
full = " ".join((ROOT / "FULL_MANUSCRIPT.md").read_text(encoding="utf-8").split())
pdf = None
if shutil.which("pdftotext"):
    pdf = subprocess.run(["pdftotext", "-layout", str(ROOT / "Ecliptix_Book_Two.pdf"), "-"],
                         capture_output=True, text=True, check=True).stdout
    pdf = letters(re.sub(r"^\s*\d+\s*$", "", pdf, flags=re.M))  # without the page numbers
else:
    problems.append("pdftotext not found; the PDF was not checked")

with zipfile.ZipFile(ROOT / "Ecliptix_Book_Two.epub") as epub:
    for n, text in enumerate(chapters, 1):
        if " ".join(text.split()) not in full:
            problems.append(f"chapter {n}: differs from FULL_MANUSCRIPT.md")
        for line_no, line in enumerate(text.splitlines(), 1):
            if line.count('"') % 2:
                problems.append(f"chapter {n}, line {line_no}: a quotation mark without its partner")
        page = epub.read(f"EPUB/chapter_{n}.xhtml").decode("utf-8")
        page = re.sub(r"</?(em|strong)>", "", page[page.index("<body>"):])
        page = html.unescape(re.sub(r"<[^>]+>", " ", page))
        heading = re.search(r"^## (.+)$", text, flags=re.M)
        body = text[heading.end():]
        if words(page) != words(heading.group(1) + " " + body.replace("*", "")):
            problems.append(f"chapter {n}: the EPUB has other words")
        if "*" in page:
            problems.append(f"chapter {n}: a stray asterisk in the EPUB")
        for sentence in re.split(r"(?<=[.?!])\s|\n+", body):
            if pdf is not None and letters(sentence) not in pdf:
                problems.append(f"chapter {n}: not in the PDF: {sentence[:80]}")

print("\n".join(problems) or f"All {len(chapters)} chapters are complete in the EPUB, the PDF and the full manuscript.")
raise SystemExit(bool(problems))
