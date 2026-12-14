# The Value of What Follows

Omega Cosmology · Book I · S. Poole · Second draft 5.1 · 14 December 2026

[Typeset PDF](output/pdf/The_Value_of_What_Follows.pdf) · [Offline reader](Read.html) · [Outline](Outline.md) · [Editable chapters](chapters/)

The [Overview](chapters/00b_Overview.md) gives the argument in miniature. The reader's **TL;DRs only** button shows the Overview summary and the summaries of all fourteen chapters in order. To use the offline edition, download this directory and open `Read.html` in a browser. The PDF has linked contents and bookmarks. Select a running head to return to the contents.

## What changed since 5.0

| In this draft | What to review |
|---|---|
| [Chapters 1–4](chapters/01_Value_requires_valuers.md) | The two foundations, the substrate argument and the scope of a whole-field comparison. |
| [Chapters 5–6](chapters/05_Geometry_of_access.md) | Access and robust recovery precede the count. The two depots return in Chapter 8. |
| [Chapters 7–8](chapters/07_Counting.md) | The observer premise, the competing collision measure and the derivation of grouping. |
| [Chapters 9–12](chapters/09_Every_horizon.md) | The volume convention, abrupt loss of access, reversible preparation, the returning pulse and the test of compounding. |
| [Chapters 13–14](chapters/13_Thesis.md) | The pressure argument and the cases that could defeat ethical sufficiency. |
| [Afterword](chapters/15_The_things_that_want.md) | The actual seed withdrawal and the question of wanting in Book II. |

[Appendix A](chapters/16_Formal_core.md) gives the finite proofs. [Appendix B](chapters/17_Comparisons.md) sets out the calculations and reports selected figures from the November experiments. [Appendix C](chapters/18_Quantum_records.md) distinguishes the discrete pulse from the result for an autonomous clock. The [glossary](chapters/19_Glossary.md) and [references](chapters/20_References.md) close the edition.

## Status

This is a working manuscript. The ethical ordering is a thesis. The finite observer proof depends on the interpretation of an increment in record breadth. The physical comparisons specify their competitors and the records they count. The historical simulation totals were carried forward from the 29 November record. The arithmetic checks below cover the worked examples. They do not rerun those experiments or validate the proposed ethical ordering.

## Rebuilding

Edit the individual chapter files. Keep their summary blocks in sync with the outline. The chapter files govern the generated reader, figure and PDF. Intermediate render checks go under `tmp/pdfs`.

The checked build used Python 3.12 on Windows, the Constantia and Calibri font families, ReportLab 4.4.9 and pypdf 6.21.4. Pillow and Poppler's `pdftoppm` are used only for `--render`.

```
python -I -X utf8 compile_book.py
python -I -X utf8 check_book.py --render
```

The check compares each source line with the extracted PDF and HTML after normalising typography, verifies the contents destinations, summary blocks and source links, and recomputes the principal numerical examples. The render option also checks the page bounds and writes a contact sheet for visual review.
