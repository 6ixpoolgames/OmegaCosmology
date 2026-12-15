# The Value of What Follows

Omega Cosmology · Book I · S. Poole · Third draft 5.2 · 15 December 2026

[Typeset PDF](output/pdf/The_Value_of_What_Follows.pdf) · [Offline reader](Read.html) · [Outline](Outline.md) · [Editable chapters](chapters/)

The [Overview](chapters/00_Overview.md) gives the claim and the argument in miniature. Select **TL;DRs only** in the offline reader to read the thirteen opening summaries together. Select **Full book** to restore the text. The PDF has linked contents and bookmarks. Select a running head to return to the contents.

## What changed since 5.1

The book now opens with the claim that ethics has an objective structure and that we can measure it. Twelve chapters develop the case. The opening summaries follow Revision 5 of the outline. [Chapter 1](chapters/01_Where_value_lies.md) retains the writing sample in full.

| Pages | What to review |
|---|---|
| 3–20 | Can a reader get from the existence of valuers to the [whole field](chapters/03_The_whole_field.md) without assuming that everyone values the same things? |
| 21–35 | Which physical differences survive in a record? Which [observer premise](chapters/14_Counting.md) gives the weighting in the measure of lushness? |
| 36–45 | When can one supply replace another by each deadline? [Chapter 8](chapters/08_Preparation.md) charges for preparation and asks how much time remains to recover its cost. |
| 46–50 | [Generative generativity](chapters/09_Generative_generativity.md) separates the gain per round, recovery of the initial cost and the advantage over every plan within a limit on generations. [Appendix D](chapters/16_Production.md) gives the calculations for the source and the receiver. |
| 51–60 | [Section 10.5](chapters/10_The_ethical_step.md) states the ethical generalisation. [Chapter 11](chapters/11_Reversal.md) tests it against the loss of the last surviving line. |
| 61–65 | [Chapter 12](chapters/12_The_last_word.md) asks when a decision can be justified from inside the field and who retains the means to correct it. |

Six appendices give the assumptions, proofs and calculations. The [glossary](chapters/19_Glossary.md) and [references and research notes](chapters/20_References.md) close the edition. The full treatment of requests conditioned on earlier replies remains in research note 53.

## Scope

For any proposed limit on generations, a finite system can be constructed where a deeper plan wins. The system can grow with the proposed limit. Sustained superiority over thermal dispersal in our universe remains open. The case for using greater whole-field lushness as the ethical criterion is a philosophical argument. The mathematical results establish particular comparisons under specified conditions.

## Rebuilding the edition

Edit the individual Markdown files in `chapters/` and keep their opening summaries in sync with `Outline.md`. The build generates the two SVG figures, the offline reader and the PDF. Run these commands from this directory with Python, ReportLab and pypdf installed.

```
python -I -B -X utf8 compile_book.py
python -I -B -X utf8 check_book.py --render
```

The build uses Constantia and Calibri. Set `OMEGA_FONTS` to their directory if they are outside the Windows font directory. The optional `--render` check uses Pillow and Poppler's `pdftoppm`. Set `PDFTOPPM` to the executable if it is outside the search path. Preview files go to `tmp/pdfs` by default.

The checks compare normalised source text with the HTML and extracted PDF text, check summaries and links, and recompute selected numerical examples. These include all 65,536 command sequences at the moving boundary in the sixteen-round comparison. The render check tests page margins and produces a contact sheet for visual review.
