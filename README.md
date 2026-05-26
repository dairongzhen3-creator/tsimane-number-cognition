# tsimane-number-cognition

Replication archive for:

**Education-selective dissociations in Tsimané number cognition: Subset-knower invariance and cardinal-principle sensitivity across two samples**

Rongzhen Dai (Independent Researcher, Yangzhou, China)
Email: dairongzhen3@gmail.com · ORCID: [0009-0005-7165-0080](https://orcid.org/0009-0005-7165-0080)

Submitted to *Cognitive Science* (Wiley), 2026-05-18. Preprint included in `paper/manuscript.pdf`.

---

## Abstract (excerpted)

The neuronal recycling hypothesis (Dehaene & Cohen, 2007) and core knowledge framework (Spelke & Kinzler, 2007) jointly predict a selective dependency: within a single population, some behavioral indices of number cognition should be insensitive to formal education, while others — those plausibly relying on culturally recruited extensions of evolved capacities — should track education closely. We test this prediction in two samples of Tsimané participants from the Bolivian Amazon: an in-depth pilot battery (Study 1, N = 21 adults) and a meta-analytic dataset pooling six published Tsimané number studies (Study 2, N = 1,163). Small-set Give-N tasks are at ceiling regardless of education in both samples (Study 1: 83/84 trials correct; Study 2: 96% reach 4-knower stage). The cardinal-principle transition and exact arithmetic track education sharply (OR per SD education = 5.20 for CP-knower, 5.20 for symbolic addition vs 2.67 for practical addition vs 1.72 for multiplication — an internal gradient that aligns with the gradient of cultural-practice exposure). 65% of low-education adults (≤ 1 year of schooling, n = 145) nonetheless attain CP-knower status, ruling out formal schooling as the only cultural pathway.

---

## Repository layout

```
.
├── paper/                  Manuscript + cover letter + title page (md + docx + pdf)
├── data/                   CC-BY 4.0 public data (Study 1 + Study 2 + R-format versions)
├── scripts/                Python analysis scripts (reproduces all paper numbers)
├── results/                Derived CSV / regression outputs / analysis logs
├── figures/                Paper figures (PNG, 300 dpi)
├── README.md               This file
├── LICENSE                 MIT for code; CC-BY 4.0 attribution for data (see below)
└── CITATION.cff            Machine-readable citation metadata (for Zenodo / GitHub)
```

---

## Data attribution

All data in `data/` are public secondary data; original collection by other research teams, archived CC-BY 4.0.

| File | Original source | Reference |
|---|---|---|
| `data_practical-math_2019.csv` (Study 1, N=21) | OSF release accompanying O'Shaughnessy et al. (2023) | O'Shaughnessy, D., Cristiano, V., Bisson, M.-J., Decker, S., Schwartz, A., Gibson, E., & Piantadosi, S. T. (2023). Diverse mathematical knowledge among indigenous Amazonians. *Proceedings of the National Academy of Sciences*, 120(35), e2215999120. https://doi.org/10.1073/pnas.2215999120 |
| `meta-analysis-data_wide.csv` (Study 2, N=1,163) | Pooled meta-analytic release accompanying O'Shaughnessy et al. (2023), aggregating six prior Tsimané number studies | O'Shaughnessy et al. (2023), see above; constituent studies cited in the manuscript |
| `giveN.rda`, `knowers.rda`, `lgGiveN.rda` | R-format versions of the same release, included for users who prefer R | Same OSF release |

The CSV/RDA files are bundled here verbatim (no modification) for one-step reproducibility of the manuscript. Please cite the original O'Shaughnessy et al. (2023) PNAS paper when using these data; this repo is a downstream analysis archive, not a primary data release.

---

## How to reproduce

Requirements: Python 3.11+ with `numpy`, `pandas`, `statsmodels`, `scipy`. Optionally R for `.rda` files.

```bash
# Study 1 — pilot battery composite GEE (main analysis)
python scripts/analysis_composite.py

# Study 1 — task-level LPM regressions (descriptive supplement)
python scripts/analysis.py

# Study 2 — meta-analytic knower-level logistic regression
python scripts/analysis_meta.py

# Sensitivity analyses (round 3 + round 4 review responses)
python scripts/analysis_v3_sensitivity.py
python scripts/analysis_v4_sensitivity.py
```

Output CSVs are written into the working directory and match the files already in `results/`. Numerical agreement between a fresh run and the bundled `results/` is the reproducibility test.

---

## What is *not* in this archive

The following are intentionally excluded:

- **Reference PDFs** (Dehaene & Cohen 2007, Spelke & Kinzler 2007, O'Shaughnessy 2023, etc.): third-party copyright; please access via the cited DOIs.
- **Upstream OSF/ICPSR archives** (`osfstorage-archive.zip`, `knower-level-code.zip`, `R.zip`, `vignettes.zip`): obtain directly from OSF / ICPSR per the O'Shaughnessy et al. (2023) data availability statement.
- **TAPS exploration materials**: explored in early drafts as a possible Discussion-section supporting analysis but removed before submission (different cognitive instrument; not a valid replication of Give-N / knower-level).
- **Internal drafts** (`paper_draft_v1.md` ~ `v5.md`), audit logs, changelogs, claims-verification metadata: superseded by `paper/manuscript.md` (= v6 submission-ready).
- **Chinese plain-language companion** (`paper_中文大白话版.md`): internal reviewer document, not for publication.

---

## License

- **Code** (`scripts/`): MIT License (see `LICENSE`).
- **Data** (`data/`): re-distributed under CC-BY 4.0 from the original O'Shaughnessy et al. (2023) release. Attribution required to the original authors and their PNAS paper.
- **Manuscript** (`paper/`): author retains copyright; final published version (if accepted) will be governed by *Cognitive Science* (Wiley) standard terms.

---

## How to cite

If you use this repository, please cite both:

1. The paper (preprint / published version when available):
   > Dai, R. (2026). Education-selective dissociations in Tsimané number cognition: Subset-knower invariance and cardinal-principle sensitivity across two samples. *Manuscript submitted to Cognitive Science.*

2. This repository archive (Zenodo DOI will appear here after first release):
   > Dai, R. (2026). tsimane-number-cognition (Version 1.0) [Computer software]. Zenodo. https://doi.org/[pending]

3. The original data:
   > O'Shaughnessy, D., Cristiano, V., Bisson, M.-J., Decker, S., Schwartz, A., Gibson, E., & Piantadosi, S. T. (2023). Diverse mathematical knowledge among indigenous Amazonians. *PNAS*, 120(35), e2215999120.

---

## AI assistance disclosure

Analyses, drafting, and statistical robustness checks were performed using Anthropic Claude Code as a coding and writing assistant. All scientific decisions, statistical interpretations, and final claims are the corresponding author's responsibility; every cited reference was verified against canonical sources by direct WebSearch, and every numerical claim was cross-checked against source script outputs.
