![Ecliptix Book Two Cover](Gemini_Generated_Image_jf24hijf24hijf24.jpeg)

# Ecliptix Book Two

The second volume in the Ecliptix series.

## About

This repository contains the manuscript and supporting materials for **Ecliptix Book Two**.

## Read the book

- [`Ecliptix_Book_Two.pdf`](./Ecliptix_Book_Two.pdf): formatted for print and reading, A4
- [`Ecliptix_Book_Two.epub`](./Ecliptix_Book_Two.epub): for e-readers
- [`FULL_MANUSCRIPT.md`](./FULL_MANUSCRIPT.md): the full text in one file
- Chapter by chapter:
  1. [The Archive](./chapter_01.md)
  2. [Red World](./chapter_02.md)
  3. [What the Rock Remembers](./chapter_03.md)
  4. [The Long View](./chapter_04.md)
  5. [The Geography of Cost](./chapter_05.md)
  6. [Self-Replicating](./chapter_06.md)
  7. [The New Map](./chapter_07.md)
  8. [The Shape of Now](./chapter_08.md)

## Build the PDF and EPUB

Both are generated from the chapter files, so all formats stay in sync. You need Python 3 and Chromium, plus qpdf for the PDF's metadata and pdftotext (poppler-utils) for the check.

```sh
python3 -m venv .venv
.venv/bin/pip install -r tools/requirements.txt
.venv/bin/python tools/build_book.py
.venv/bin/python tools/check_book.py
```

The check compares both files, and `FULL_MANUSCRIPT.md`, with the chapters word for word.

## Series

- **Book One** — [Ecliptix](https://github.com/TimelessP/ecliptix-book-one)
- **Book Two** — [Ecliptix - The Shape of Now](https://github.com/TimelessP/ecliptix-book-two)
- **Book Three** — [Ecliptix - Same Number Twice](https://github.com/TimelessP/ecliptix-book-three)

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

Copyright (c) 2026 Timeless Prototype
