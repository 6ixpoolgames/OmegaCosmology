# The Value of What Follows

Omega Cosmology, Book I · S. Poole · v5.0, first draft · 13 December 2026

[Read offline](Read.html) · [Open the typeset PDF](output/pdf/The_Value_of_What_Follows.pdf) · [Editable chapters](chapters/)

Read.html includes a TL;DRs-only view. The PDF has linked contents and bookmarks. The running head returns to the contents.

The numbered Markdown files in chapters are the working text. Edit these before recompiling. The PDF, the reading copy and the workshop figure are generated. The edition is a separate draft. It leaves the older chapters, archive, wiki navigation and published edition intact.

## Rebuilding the edition

Use Python 3.12 on Windows with the Constantia and Calibri font families and the ReportLab and pypdf packages. For checks, include Pillow and put Poppler's pdftoppm on the path.

```
python -I -X utf8 compile_book.py
python -I -X utf8 check_book.py --render
```

## Editorial review

The opening uses the accepted seed example and puts the falsification criterion in Chapter 12. The coverage of harm, control and experience is limited to tests of the central thesis. The afterword follows the proposed series order and introduces wanting.

The limit convention in §6.5, the gate in §§7.3–7.4 and §12.1, and the generative singleton in §12.5 deserve particular review. The gate is an original worked example for this draft. It gives a failure incentive for the specified model. It does not establish a universal moral counterexample.

Appendices A and B are written for this edition. The book's arithmetic examples were checked directly. The historical experimental figures were transcribed from the 29 November 2026 record, without rerunning the simulation programme. References [11] and [12] refer to research records. The corresponding paths relative to the private Nexus are listed below.

- `repos/omega/docs/papers/drafts/proto_teleology_without_purpose/proto_teleology_without_purpose_cited_draft.md`
- `repos/omega/docs/BASELINE_WITNESS_SUITE_V0.md`
- `mirror/bench/v43-bench/v43-activity-and-compression/RESULTS.md`

This is an editorial first draft. A publication review of the mathematical claims, attributions and physical interpretation remains outstanding.
