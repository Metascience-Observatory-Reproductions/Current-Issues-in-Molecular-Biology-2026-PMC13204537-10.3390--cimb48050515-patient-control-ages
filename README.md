# Reproducing data in "Nocturnal Melatonin Amplitude Collapse Is Associated with Age-Independent Convergence of Microbiome and Glymphatic Biomarkers" with a random number generator

**Summary**

- Every Age and Sex cell of the participant-level supplementary workbook, 1,402 cells (286
  participants; sheets `Plasma_Biomarkers`, `Urine_aMT6s_Cortisol` and `MRI_Glymphatic`), equals
  the output of NumPy's legacy generator seeded with 42.
- Recipe: patient ages are `normal(51.8, 17.8)` rounded to whole years and held to 20–89, patient
  sex is `choice(['M', 'F'], p=[0.45, 0.55])` drawn right after; control ages are
  `normal(49.3, 16.2)` held to 22–81, followed by control sex, later in the same stream.
- The paper presents these as the observed participants of a prospective cohort study; the
  workbook's variable dictionary calls Age the "Age at enrollment". No mention of simulated or
  generated values was found.
- Table 1's age row (medians, IQRs, ranges and Mann–Whitney p = 0.711) is recomputed exactly from
  these generated ages. The workbook's own summary sheet prints SDs of 17.8 and 16.2, the
  generator's scale parameters.

**Paper.** Tavartkiladze A., Tavartkiladze L., Reiter R. J., Burnier M., Kasradze D.,
Okrostsvaridze N., Revazishvili P., Turmanidze R. "Nocturnal Melatonin Amplitude Collapse Is
Associated with Age-Independent Convergence of Microbiome and Glymphatic Biomarkers." *Current
Issues in Molecular Biology* 2026; 48(5): 515.
[doi:10.3390/cimb48050515](https://doi.org/10.3390/cimb48050515) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13204537).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Download the supplementary file
   `MGM_CIMB_Supplementary_Data_Final.xlsx` from the article's supplementary materials,
   <https://www.mdpi.com/article/10.3390/cimb48050515/s1> (also in the Europe PMC record,
   PMC13204537). Open:
   - sheet `Plasma_Biomarkers`, columns `Age` and `Sex`, cells B2:C287 (179 patients
     `IPM-2005-001` to `IPM-2022-179` in rows 2–180, then 107 controls `CTRL-001` to `CTRL-107` in rows 181–287);
   - sheet `Urine_aMT6s_Cortisol`, columns `Age` and `Sex`, cells B2:C180 (the 179 patients);
   - sheet `MRI_Glymphatic`, columns `Age` and `Sex`, cells B2:C237 (156 patients and 80
     controls).

   `ages_sex.csv` in this repository is a transcription of those cells, one row per StudyID with
   the sheet row of each, so you can check it against the workbook.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Current-Issues-in-Molecular-Biology-2026-PMC13204537-10.3390--cimb48050515-patient-control-ages.git
   cd Current-Issues-in-Molecular-Biology-2026-PMC13204537-10.3390--cimb48050515-patient-control-ages
   ```
3. **Install.** Python 3, then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState`, whose stream has not changed between NumPy
   versions. SciPy is needed only for `checks.py`.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Plasma_Biomarkers: Age 286 of 286, Sex 286 of 286 cells reproduced
   Urine_aMT6s_Cortisol: Age 179 of 179, Sex 179 of 179 cells reproduced
   MRI_Glymphatic: Age 236 of 236, Sex 236 of 236 cells reproduced
   (16 participants' ages are draws outside the range, printed at its bound)
   1402 of 1402 Age and Sex cells reproduced.
   ```
   Success is the last line `1402 of 1402 Age and Sex cells reproduced.` and exit status 0. It writes `compare.csv` with the
   published value, the generator's exact output and the difference for every cell.
5. **Check it by hand, without this repository's code.** Paste into a Python session with NumPy:
   ```python
   import numpy as np
   rs = np.random.RandomState(42)
   age = np.clip(np.round(rs.normal(51.8, 17.8, 179)), 20, 89)
   sex = rs.choice(['M', 'F'], 179, p=[0.45, 0.55])
   for i in range(5):
       print(f'IPM-2005-{i + 1:03d}', int(age[i]), sex[i])
   ```
   It prints `61 M`, `49 F`, `63 M`, `79 M`, `48 F` for IPM-2005-001 to IPM-2005-005. These
   equal sheet `Plasma_Biomarkers` cells B2:C6 (IPM-2005-001: 61, M; IPM-2005-002: 49, F;
   IPM-2005-003: 63, M; IPM-2005-004: 79, M; IPM-2005-005: 48, F), and the same rows of the other
   two sheets.

## Dataset

The workbook is the article's supplementary file. Its `Plasma_Biomarkers` sheet lists 286
participants (179 "Chronobiology" patients, 107 "Healthy_Control"); `Urine_aMT6s_Cortisol` lists
the 179 patients and `MRI_Glymphatic` 236 of the 286. The sheet `Variable_Dictionary` describes
Age as "Age at enrollment" (years, integer) and Sex as "Biological sex" ("Self-report").

What the paper says:
- Methods 2.1: "This was a prospective, single-centre, observational cohort study conducted at the
  Institute for Personalized Medicine, Tbilisi, Georgia, between January 2019 and December 2023."
- Results 3.1: "After harmonization with the individual-level Supplementary Dataset , patient and
  control age distributions were broadly overlapping (median 52 [IQR 40–61; range 20–89] vs. 51
  [IQR 39–61; range 22–81] years; Mann–Whitney U p = 0.711)."
- Table 1 footnote: "Age values were harmonized with the individual-level Supplementary Data and
  include observed ranges."
- Section 3.5 uses the patients' "chronological age" for Spearman correlations with six biomarkers.
- Data Availability Statement: "The data that support the findings of this study are available on
  reasonable request from the corresponding author (a.tavartkiladze@tsmu.edu). Data are not
  publicly available due to participant privacy protection and IRB restrictions."

The article contains no sentence about simulated, synthetic or generated values (searched for
`simulat`, `random`, `synthetic`, `seed`, `hypothetical`, `illustrat`, `example`); the only hit for
"random" is "non-randomized".

## Finding

```python
import numpy as np

rs = np.random.RandomState(42)                          # one seed for the whole stream

# Patients (Chronobiology cohort, n = 179): IPM-2005-001 to IPM-2022-179, sheet rows 2-180
age_patients = np.clip(np.round(rs.normal(51.8, 17.8, 179)), 20, 89).astype(int)
sex_patients = rs.choice(['M', 'F'], 179, p=[0.45, 0.55])

# Part of the stream whose use is not identified (other columns, presumably)
rs.standard_normal(1)
rs.random_sample(10160)

# Healthy controls (n = 107): CTRL-001 to CTRL-107, Plasma_Biomarkers rows 181-287
age_controls = np.clip(np.round(rs.normal(49.3, 16.2, 107)), 22, 81).astype(int)
sex_controls = rs.choice(['M', 'F'], 107, p=[0.45, 0.55])

print('patients Age', age_patients.tolist())
print('patients Sex', sex_patients.tolist())
print('controls Age', age_controls.tolist())
print('controls Sex', sex_controls.tolist())
```

- **Age, 701 of 701 cells.** Patients: normal with mean 51.8 and SD 17.8, rounded to whole years;
  the 7 draws below 20 or above 89 are printed as 20 or 89. Controls: normal with mean 49.3 and SD
  16.2; the 9 draws below 22 or above 81 are printed as 22 or 81. The bounds equal the ranges
  printed in Table 1 (20–89 and 22–81). On a 0.1 grid, (51.8, 17.8) and (49.3, 16.2) are the only
  mean/SD pairs that reproduce every age (`checks.py`, item 7).
- **Sex, 701 of 701 cells.** `choice` with p = 0.45 for M. The data allow any cut-point between
  0.4390 and 0.4511 (`checks.py`, item 6); 0.45 is the round value inside it.
- **Order.** Patient ages take the first 179 normals of the stream; patient sex follows
  immediately; control ages and sex come later in the same stream, in the same order. Each
  participant has the same Age and Sex in all three sheets, so `Urine_aMT6s_Cortisol` and
  `MRI_Glymphatic` repeat the `Plasma_Biomarkers` values for their rows.
- **Derived column.** `MRI_Glymphatic` column N, `Brain_Age_Gap_yrs`, is a formula
  `=M−B` (predicted brain age minus Age), so it inherits the generated ages.
- The paper does not say the ages or sexes were simulated.

See "How to reproduce" for running and checking it.

## Published vs generated values

Sheet `Plasma_Biomarkers`, first and last rows of each cohort and two rows where the draw lies
outside the range (all 701 rows of the three sheets are in `compare.csv`):

| StudyID | cell | Age published | Age generated | unrounded draw | Sex published | Sex generated |
|---|---|---|---|---|---|---|
| IPM-2005-001 | B2 | 61 | 61 | 60.64 | M | M |
| IPM-2005-002 | B3 | 49 | 49 | 49.34 | F | F |
| IPM-2005-003 | B4 | 63 | 63 | 63.33 | M | M |
| IPM-2006-014 | B15 | 20 | 20 | 17.74 | F | F |
| IPM-2016-114 | B115 | 89 | 89 | 95.65 | M | M |
| IPM-2022-178 | B179 | 78 | 78 | 77.67 | F | F |
| IPM-2022-179 | B180 | 47 | 47 | 47.09 | F | F |
| CTRL-001 | B181 | 61 | 61 | 61.02 | F | F |
| CTRL-002 | B182 | 45 | 45 | 45.09 | F | F |
| CTRL-003 | B183 | 44 | 44 | 43.82 | M | M |
| CTRL-071 | B251 | 22 | 22 | 11.95 | F | F |
| CTRL-106 | B286 | 33 | 33 | 33.13 | M | M |
| CTRL-107 | B287 | 54 | 54 | 53.67 | M | M |

## Supporting observations (`python checks.py`)

1. **The three sheets agree.** All 179 `Urine_aMT6s_Cortisol` rows and all 236 `MRI_Glymphatic`
   rows have the same Age and Sex as `Plasma_Biomarkers` for the same StudyID.
2. **Table 1's age row is computed from these ages.** The workbook ages give patients 52 (40–61;
   20–89) and controls 51 (39–61; 22–81), and a two-sided Mann–Whitney U = 9828, p = 0.711: every
   number of the row in Table 1 and in Results 3.1.
3. **The workbook's summary sheet prints the generator's SDs.** Sheet `Baseline_Demographics`
   gives age "52.3 ± 17.8" for patients and "49.8 ± 16.2" for controls, p = 0.34. The workbook's
   ages have 51.2 ± 16.1 and 50.3 ± 16.2 (t-test p = 0.653). The printed SDs 17.8 and 16.2 equal
   the generator's scale parameters; the patient SD of the actual ages is 16.1.
4. **Female counts differ from Table 1.** Table 1 (and `Baseline_Demographics`) reports 98 female
   patients (54.7%) and 59 female controls (55.1%), chi-square p = 0.949, which its own counts
   give. The workbook's Sex column has 102 (57.0%) and 57 (53.3%), p = 0.541.
5. **Pile-up at the range ends.** 6 patients are aged exactly 20 and 2 exactly 89; 4 controls are
   aged 22 and 5 are 81, making 81 the most frequent control age. These are the draws outside the
   range, held at its bounds.
6. **Enrolment years.** The patient StudyIDs carry years 2005–2022 (`IPM-2005-001` to
   `IPM-2022-179`), and 140 of 179 are before 2019, while Methods 2.1 dates the study "between
   January 2019 and December 2023". The `Cohort_Flow` sheet says "Patients evaluated 2005–2025".

## Not explained

- **Stream positions between patient sex and control ages.** The control ages start 10,160
  doubles after the end of patient sex (stream doubles 413–10,572). Their use is not identified.
  Other columns of the workbook (biomarkers, microbiome, MRI, medications, diagnosis category)
  are the obvious candidates. The screen tested 1,078 column sequences of this workbook against
  its index, which includes seed 42 of this generator, and reported matches only in the three Age
  columns. Columns drawn row by row, transformed (for example log-normal) or clipped would not
  necessarily be found that way.
- **Which participants enter `MRI_Glymphatic`.** The 236 rows (156 patients, 80 controls) are a
  subset of the 286; how they were chosen is not reproduced.
- **Female counts in Table 1** (98 and 59) do not match the workbook's 102 and 57; the source of
  Table 1's counts is not known.

## Open checks

- Screen the other workbook columns (including `Diagnosis_Category` and the Yes/No medication columns) with `rngdetect screen` against further generators and
  distributions (for example lognormal draws, or values clipped to physiological ranges).
- Check whether Figure 3E (WMH volume against age) and Figure 4 (Spearman correlations with age)
  are plotted from these ages.
- Look for an earlier version of this work (preprint, thesis or conference abstract) by the same
  authors; none was searched for here.

## Status

- Found with `rngdetect` version 0.3.0 (PMC Open Access supplementary-spreadsheet screen, 2026-12-12).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## Technical notes

- NumPy's legacy `normal` uses the polar method: each pair of normals consumes at least two
  uniform doubles, and an odd number of normals leaves one cached for the next normal call. After
  179 patient ages, one normal is cached and the stream has used 234 doubles, so patient sex uses
  doubles 234–412.
- The `rs.standard_normal(1)` line in the program uses up that cached normal; any later normal
  call in the original program would have done so. The control ages then start at double 10,573
  and use doubles 10,573–10,712 (one normal left cached); control sex uses doubles 10,713–10,819.
- The screen described the control block as `numpy_legacy:normal:odd` (one uniform first),
  normal positions 8,318–8,424 of that stream. This is the same block: in the odd-aligned stream
  normal 8,318 starts at double 10,573.
- The kit's blocks below (Generator details) cover the 464 Age values inside the screen's fit:
  F2B1 and F3B1 are the patient ages of `Plasma_Biomarkers` and `Urine_aMT6s_Cortisol`, and
  F1B1–F1B5 are pieces of `MRI_Glymphatic`, whose rows are a subset of the participants, so its
  stream positions skip. The kit fits each piece separately (hence 51.7/17.7 or 49.2/16.3 in some
  blocks) and leaves out the 16 ages held at the range bounds; `replay.py` here covers every cell
  with one pair of constants per cohort.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | MRI_Glymphatic Age B166:B205 | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(49.3, 16.2, 8366)` | — | 8326–8365 | 40 of 40 |
| F1B2 | MRI_Glymphatic Age B44:B68 | `np.random.seed(42)`, then `np.random.normal(51.8, 17.8, 73)` | — | 48–72 | 25 of 25 |
| F1B3 | MRI_Glymphatic Age B2:B23 | `np.random.seed(42)`, then `np.random.normal(51.8, 17.7, 22)` | — | 0–21 | 21 of 21 |
| F1B4 | MRI_Glymphatic Age B129:B145 | `np.random.seed(42)`, then `np.random.normal(51.7, 17.7, 164)` | — | 147–163 | 17 of 17 |
| F1B5 | MRI_Glymphatic Age B207:B223 | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(49.2, 16.3, 8384)` | — | 8367–8383 | 17 of 17 |
| F2B1 | Plasma_Biomarkers Age B2:B180 | `np.random.seed(42)`, then `np.random.normal(51.8, 17.8, 179)` | — | 0–178 | 172 of 172 |
| F3B1 | Urine_aMT6s_Cortisol Age B2:B180 | `np.random.seed(42)`, then `np.random.normal(51.8, 17.8, 179)` | — | 0–178 | 172 of 172 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this description |
| `ages_sex.csv` | Age and Sex of all 286 participants in the three sheets, with sheet rows, transcribed from the workbook |
| `replay.py` | regenerates every Age and Sex cell with NumPy, writes `compare.csv`, exits non-zero on any mismatch |
| `compare.csv` | published, generated and difference for every Age and Sex cell (701 sheet rows) |
| `checks.py` | summaries recomputed from the workbook values, compared with Table 1 and the workbook's summary sheet |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "This research was supported by the Institute for Personalized Medicine, Tbilisi, Georgia (internal institutional support; no grant number). No external funding was received for this study."
