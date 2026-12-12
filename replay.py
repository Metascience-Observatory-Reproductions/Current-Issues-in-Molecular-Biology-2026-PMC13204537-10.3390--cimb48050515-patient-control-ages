"""Regenerate the Age and Sex columns of MGM_CIMB_Supplementary_Data_Final.xlsx with NumPy.

One RandomState(42) stream, drawn in order:
  patients (n = 179): Age = clip(round(normal(51.8, 17.8)), 20, 89), then Sex = choice(M/F, p = 0.45/0.55)
  a stretch of the stream whose use is not identified (the cached normal and 10,160 doubles)
  controls (n = 107): Age = clip(round(normal(49.3, 16.2)), 22, 81), then Sex = choice(M/F, p = 0.45/0.55)

Every Age and Sex cell of the sheets Plasma_Biomarkers, Urine_aMT6s_Cortisol and MRI_Glymphatic
(transcribed in ages_sex.csv) is compared with the participant's generated value. Writes
compare.csv and exits non-zero on any mismatch.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SHEETS = ['Plasma_Biomarkers', 'Urine_aMT6s_Cortisol', 'MRI_Glymphatic']

rs = np.random.RandomState(42)
raw_pat = rs.normal(51.8, 17.8, 179)                      # stream doubles 0-233 (179 normals; 1 left cached)
sex_pat = rs.choice(['M', 'F'], 179, p=[0.45, 0.55])      # doubles 234-412
rs.standard_normal(1)                                     # the cached normal from the age draws
rs.random_sample(10573 - 413)                             # doubles 413-10572: not identified
raw_ctl = rs.normal(49.3, 16.2, 107)                      # doubles 10573-10712
sex_ctl = rs.choice(['M', 'F'], 107, p=[0.45, 0.55])      # doubles 10713-10819

age_pat = np.clip(np.round(raw_pat), 20, 89)
age_ctl = np.clip(np.round(raw_ctl), 22, 81)

rows = list(csv.DictReader(open(HERE / 'ages_sex.csv', encoding='utf-8')))
pat = [r for r in rows if r['Cohort'] == 'Chronobiology']
ctl = [r for r in rows if r['Cohort'] == 'Healthy_Control']
assert len(pat) == 179 and len(ctl) == 107 and len(rows) == 286
GEN = {}
for i, r in enumerate(pat):
    GEN[r['StudyID']] = (raw_pat[i], age_pat[i], sex_pat[i])
for i, r in enumerate(ctl):
    GEN[r['StudyID']] = (raw_ctl[i], age_ctl[i], sex_ctl[i])

out = []
tally = {s: [0, 0, 0, 0] for s in SHEETS}   # age ok, age n, sex ok, sex n
for r in rows:
    raw, age, sex = GEN[r['StudyID']]
    for s in SHEETS:
        if not r[f'{s}_row']:
            continue
        pub_age, pub_sex = float(r[f'{s}_Age']), r[f'{s}_Sex']
        d = pub_age - float(raw)
        tally[s][0] += pub_age == age
        tally[s][1] += 1
        tally[s][2] += pub_sex == sex
        tally[s][3] += 1
        out.append({'sheet': s, 'sheet_row': r[f'{s}_row'], 'StudyID': r['StudyID'], 'Cohort': r['Cohort'],
                    'Age_published': r[f'{s}_Age'], 'Age_generated': repr(float(raw)),
                    'Age_diff': '0' if d == 0 else f'{d:.2e}',
                    'Sex_published': pub_sex, 'Sex_generated': str(sex), 'Sex_diff': ''})

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

ok = n = 0
for s, (a_ok, a_n, s_ok, s_n) in tally.items():
    print(f'{s}: Age {a_ok} of {a_n}, Sex {s_ok} of {s_n} cells reproduced')
    ok += a_ok + s_ok
    n += a_n + s_n
clipped = int(np.sum(np.round(raw_pat) != age_pat) + np.sum(np.round(raw_ctl) != age_ctl))
print(f'({clipped} participants\' ages are draws outside the range, printed at its bound)')
print(f'{ok} of {n} Age and Sex cells reproduced.')
sys.exit(0 if ok == n else 1)
