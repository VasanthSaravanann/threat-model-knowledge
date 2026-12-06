# Repo mechanics

Not history — that lives in `SKILL.md`. This file is only how to build and check things.

## Build the submission

```bash
python3 -m venv /tmp/docxenv && /tmp/docxenv/bin/pip install python-docx pypdf pillow pymupdf
/tmp/docxenv/bin/python paper/build_docx.py --check   # PAPER.md -> PAPER.docx (fails if abstract outside 150-250 words)
/tmp/docxenv/bin/python paper/build_pdf.py            # PAPER.md -> PAPER.html -> PAPER.pdf (headless Chrome)
```

`PAPER.md` is the single source. The docx carries the official Apart Research template;
the PDF is converted from that docx, so the two cannot drift.

Two build artefacts are not byte-stable and do not need to be: `PAPER.docx` embeds a
document timestamp (a rebuild changes one byte), and `PAPER.pdf` embeds a `/CreationDate`.
The PDF's *text* is identical across rebuilds — compare `pymupdf` text extraction, not md5.

## Check the study

```bash
python3 delta_test/harness/verify.py       # 96 instrument checks, must print 0 failures
python3 delta_test/harness/consolidate.py  # rebuilds delta_test/results/FINAL.md
python3 delta_test/harness/leakage.py      # rebuilds results/LEAKAGE.md (arm text vs the judge)
python3 delta_test/figures/make_figures.py # regenerates Figures 1-3 from FINAL.md
```

## Check the playbook's own numbers (outside this repo)

The playbook's corpus and measurement pipeline live in `~/Desktop/prior-winners/`, not here:

```bash
cd ~/Desktop/prior-winners
python3 sprint-kit/_measure/extract.py   # the 13 PDFs sit beside it
python3 sprint-kit/_measure/measure.py
python3 sprint-kit/_measure/score.py
python3 sprint-kit/_measure/detect.py
```

## Conventions

- `_corpus/` is gitignored input (this study's literature). Nothing load-bearing may live only there.
- Everything needed to rebuild the submission is in the repo; the sprint kit is deliberately outside it.
- Never write a claim into `PAPER.md`, `README.md` or `SKILL.md` that `verify.py`,
  `consolidate.py` or `_measure/*.json` cannot reproduce.
- Figures are generated into `delta_test/figures/`; `paper/figures.py` crops copies into
  `paper/_figs/` (gitignored) purely for page budget. The originals are the evidence.
