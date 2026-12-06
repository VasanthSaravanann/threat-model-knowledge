# Submission audit against `Guidelines.md`

Checked 2026-12-06 against the sprint brief. Every row is a requirement from
`docs/Guidelines.md`; the evidence column is what you run to check it yourself.

| # | Requirement (quoted or paraphrased) | Status | Evidence |
|---|---|---|---|
| 1 | "Research report (PDF) using the official template" | **met** | `PAPER.docx` is built from `template/submission_template.docx` (styles, cover block, section order preserved); `PAPER.pdf` is that docx converted by LibreOffice, so the PDF and the docx are the same document. `paper/build_docx.py`, `paper/build_pdf.py` |
| 2 | "Maximum 8 pages, not counting references and appendices" | **met, 8** | `paper/build_pdf.py` prints `PAPER.pdf: 11 pages, body ends on page 8 (cap 8 …)` and exits non-zero if the body exceeds 8 |
| 3 | "Project title and abstract, 150 to 250 words" | **met, 193** | `paper/build_docx.py --check` prints `abstract: 193 words` and fails outside the range |
| 4 | "Author names and affiliations" | **met** | Cover: Vasanth Saravanan — Independent Researcher, Melbourne, Australia; also `CITATION.cff`, `PAPER.docx` core properties |
| 5 | "'Limitations and Dual-Use / Ethical Considerations' appendix (required)" | **met** | Appendix A, p10: what the results do and do not establish, the three assumptions whose failure would change the reading, and a dual-use judgement with its reasoning |
| 6 | Abstract must state problem, finding, why it matters | **met** | Abstract opens on the unmeasured comparison, states the dose-response with six numbers, closes on the falsified metric |
| 7 | "Theory of change … a short paragraph at the start" | **met** | Bold-labelled paragraph immediately after the abstract, p1 |
| 8 | Required structure: Intro, Related Work, Methodology, Results, Discussion, Limitations, References | **met** | Sections 1–6 follow the template's headings in its order; 5.1/5.2 keep the template's Limitations and Future Work subheads |
| 9 | "Quantitative where possible; report variance and baselines" | **met** | Every contrast carries a 95% CI and an exact p; baselines are the A arm in each corpus; tables 1–8 |
| 10 | "Distinguish between observations and interpretations" | **met** | §4.1 reports the reversal as a fact about the data; §5 opens the interpretation; the retracted BI claim is labelled retracted in both places |
| 11 | "Enough data? Statistically significant? Robust?" | **met and answered honestly** | Unit-level cluster bootstrap + sign-flip permutation, Holm over declared primaries; the declared primary failed and says so; threshold sweep 0.55–0.70 reported |
| 12 | At least one figure, numbered, captioned, legible | **met, 3** | Figures 1–3 in one unsplittable block each with the caption, 9.6 cm wide |
| 13 | "Code and Data" links | **met** | Repo URL, `delta_test/results/`, and the one-command reproduction |
| 14 | "LLM Usage Statement" | **met** | Last section: models as object of study, models as writing tool, and what was verified |
| 15 | Author contributions | **met (merged)** | One sentence at the end of Code and Data; a separate optional heading was removed to stay inside the page cap |
| 16 | Ground rules: public data only, defence not offence, only publicly attributed adversaries | **met** | No third-party or live system is attacked; the instrument scores synthetic defensive contracts; no adversary is studied at all |
| 17 | Rubric dimension 1 (impact/novelty) — is this actually new? | argued in §1 and §2 | Contributions list states the five things that did not exist: outcome from downstream effect, register-held-content-fixed arm, length-matched independent control, declared-primary two-corpus design, boundary corpus |
| 18 | Rubric dimension 2 (execution) — validation | argued in §3.2, §3.5 | Instrument self-test 96/96, 38/38 unit validity, κ 0.85–1.00, deviations listed in Appendix B |
| 19 | Rubric dimension 3 (presentation) — problem, method, findings, limitations recoverable | met | Problem ¶1, method §3, findings §4 with 8 tables and 3 figures, limitations §5.1 + Appendix A |

## Failures in the previous draft, fixed here

| Was | Now |
|---|---|
| Not in the template; a pdfTeX document with its own layout | Rebuilt from `template/submission_template.docx`; the PDF is that docx |
| `author: "[Author names and affiliations — to be completed]"` | Author and affiliation on the cover |
| No LLM Usage Statement | Present, and specific about what was verified |
| No Code and Data section | Present with the one-command check |
| No contributions list | Four numbered contributions |
| 9 pages of body | 8 pages of body, enforced by `build_pdf.py` |
| "pre-registered" used throughout, though no plan predates its data | "pre-specified" throughout; Appendix B and `delta_test/PROVENANCE.md` say why |

## What this audit cannot establish

That the reviewers will score it well. The rubric rows above show the *form* is
satisfied; the strength of the finding is a different question, argued in §4 and
bounded in §5.1, and the honest summary is that the pre-specified primary failed
and the surviving claim is a dose-response measured on ten units per level.
