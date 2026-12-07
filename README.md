# Replication package: pedagogical proposal for teaching quantum computing fundamentals

Anonymized material for the double-anonymous review of the paper
"Teaching Quantum Computing Fundamentals to Information Technology Students: A Case Study".

## Contents

| File | Description |
|---|---|
| `scores.csv` | Final item-level scores, one row per analyzed response (64 pre-lecture, 43 post-lecture). |
| `rubric.md` | Scoring rubric and scoring procedure. |
| `analysis.py` | Reproduces the statistics reported in the paper from `scores.csv`. |
| `lecture_slides_pt.pdf` | Slides used in the lecture, in Portuguese (links to the data-collection forms were removed for anonymity). |
| `lecture_outline_en.md` | English summary of the slides. |
| `pre_lecture_form_pt.pdf` | Pre-lecture form, in Portuguese: consent, demographics, and eight open questions on the concepts. |
| `post_lecture_form_pt.pdf` | Post-lecture form, in Portuguese: consent, open questions on the concepts, and a lesson evaluation. |
| `forms_en.md` | English translation of both forms. |

## scores.csv columns

- `response_id`: anonymous identifier (`R1`-`R64` pre-lecture, `S1`-`S44` post-lecture; `S18` was excluded before analysis). Pre and post responses are independent groups and cannot be linked.
- `phase`: `pre` or `post`.
- `class`: `A` or `B` (the two classes of the case study).
- `qubit`, `superposition`, `entanglement`, `gates`, `circuits`: score 0, 1 or 2 per concept.
- `total`: sum of the five concept scores (0 to 10).
- `blind_sample_consensus`: 1 if the response belongs to the 25-student blind sample whose scores were agreed between the two human raters.
- `ai_flagged_sensitivity`: 1 for the five responses excluded in the sensitivity analysis (evident generative-AI use).

The lecture and the forms were delivered in Portuguese, so the original files are kept in Portuguese with English companions. Free-text answers are not included to avoid any risk of identifying participants. The Portuguese rulebook of the board game will be released after the review process.

## Reproducing the results

    pip install numpy pandas scipy
    python3 analysis.py

The script prints the pre/post means, standard deviations, Mann-Whitney U tests, bootstrap confidence intervals (seed 20261202, 10000 resamples), Cohen's d and rank-biserial correlation for each class and for all responses, the sensitivity analysis, and the per-concept results with Holm correction.
