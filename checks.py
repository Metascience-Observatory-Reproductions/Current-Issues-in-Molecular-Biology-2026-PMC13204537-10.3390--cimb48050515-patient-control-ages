"""Consistency checks on the Age and Sex columns that need no random-number generator,
plus two checks of the replay's constants. Reads ages_sex.csv (transcribed from
MGM_CIMB_Supplementary_Data_Final.xlsx); needs numpy and scipy."""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / 'ages_sex.csv', encoding='utf-8')))
pat = [r for r in rows if r['Cohort'] == 'Chronobiology']
ctl = [r for r in rows if r['Cohort'] == 'Healthy_Control']
age_p = np.array([float(r['Plasma_Biomarkers_Age']) for r in pat])
age_c = np.array([float(r['Plasma_Biomarkers_Age']) for r in ctl])
sex_p = np.array([r['Plasma_Biomarkers_Sex'] for r in pat])
sex_c = np.array([r['Plasma_Biomarkers_Sex'] for r in ctl])

print('1. The three sheets give each StudyID the same Age and Sex')
for s in ['Urine_aMT6s_Cortisol', 'MRI_Glymphatic']:
    sub = [r for r in rows if r[f'{s}_row']]
    same = sum(r[f'{s}_Age'] == r['Plasma_Biomarkers_Age'] and r[f'{s}_Sex'] == r['Plasma_Biomarkers_Sex'] for r in sub)
    n_p = sum(r['Cohort'] == 'Chronobiology' for r in sub)
    print(f'   {s}: {same} of {len(sub)} rows equal Plasma_Biomarkers ({n_p} patients, {len(sub) - n_p} controls)')


def summ(v):
    q1, med, q3 = np.percentile(v, [25, 50, 75])
    return f'{med:g} ({q1:g}-{q3:g}; {v.min():g}-{v.max():g}), mean {v.mean():.2f} +/- SD {v.std(ddof=1):.2f}'


print('\n2. Table 1 age row, recomputed from the workbook ages')
print('   paper, Table 1: patients 52 (40-61; 20-89), controls 51 (39-61; 22-81), Mann-Whitney p = 0.711')
print(f'   workbook: patients {summ(age_p)}')
print(f'             controls {summ(age_c)}')
mw = stats.mannwhitneyu(age_p, age_c, alternative='two-sided')
print(f'   Mann-Whitney U = {mw.statistic:.0f}, two-sided p = {mw.pvalue:.3f}')

print('\n3. Sheet Baseline_Demographics, age row')
print('   printed: patients 52.3 +/- 17.8 (20-89), controls 49.8 +/- 16.2 (22-81), p = 0.34')
print(f'   workbook ages: patients {age_p.mean():.1f} +/- {age_p.std(ddof=1):.1f}, '
      f'controls {age_c.mean():.1f} +/- {age_c.std(ddof=1):.1f}')
t = stats.ttest_ind(age_p, age_c)
tw = stats.ttest_ind(age_p, age_c, equal_var=False)
print(f'   t-test p = {t.pvalue:.3f} (Student), {tw.pvalue:.3f} (Welch)')
print('   the generator scales used by replay.py: patients 17.8, controls 16.2')

print('\n4. Female counts')
print('   paper, Table 1 (and sheet Baseline_Demographics): patients 98 (54.7%), controls 59 (55.1%)')
print(f'   workbook Sex column: patients {np.sum(sex_p == "F")} ({100 * np.mean(sex_p == "F"):.1f}%), '
      f'controls {np.sum(sex_c == "F")} ({100 * np.mean(sex_c == "F"):.1f}%)')
tab = [[np.sum(sex_p == 'F'), np.sum(sex_p == 'M')], [np.sum(sex_c == 'F'), np.sum(sex_c == 'M')]]
p_tab = stats.chi2_contingency([[98, 81], [59, 48]], correction=False)[1]
p_wb = stats.chi2_contingency(tab, correction=False)[1]
print(f'   chi-square without continuity correction: Table 1 counts p = {p_tab:.3f}, '
      f'workbook counts p = {p_wb:.3f} (Table 1 prints 0.949)')

print('\n5. Ages at the ends of the printed ranges')
for name, v, lo, hi in (('patients', age_p, 20, 89), ('controls', age_c, 22, 81)):
    vals, cnt = np.unique(v, return_counts=True)
    top = sorted(zip(cnt, vals), reverse=True)[:3]
    print(f'   {name}: {np.sum(v == lo)} at {lo}, {np.sum(v == hi)} at {hi}; '
          f'most frequent ages: ' + ', '.join(f'{a:g} ({c})' for c, a in top))

print('\n6. Sex thresholds allowed by the data (Sex = M where the uniform draw is below p)')
rs = np.random.RandomState(42)
rs.normal(size=179)
u_p = rs.random_sample(179)
rs.standard_normal(1)
rs.random_sample(10573 - 413)
rs.normal(size=107)
u_c = rs.random_sample(107)
for name, u, s in (('patients', u_p, sex_p), ('controls', u_c, sex_c)):
    print(f'   {name}: largest u for M = {u[s == "M"].max():.4f}, smallest u for F = {u[s == "F"].min():.4f}')

print('\n7. Normal parameters (on a 0.1 grid) that reproduce every age')
z_p = np.random.RandomState(42).standard_normal(179)
rs = np.random.RandomState(42)
rs.standard_normal(179)
rs.random_sample(179)
rs.standard_normal(1)
rs.random_sample(10573 - 413)
z_c = rs.standard_normal(107)
for name, z, v, lo, hi in (('patients', z_p, age_p, 20, 89), ('controls', z_c, age_c, 22, 81)):
    ok = [(a / 10, b / 10) for a in range(300, 700) for b in range(50, 300)
          if np.array_equal(np.clip(np.round(a / 10 + b / 10 * z), lo, hi), v)]
    print(f'   {name}: mean, sd = {ok}')

print('\n8. Enrolment years in the patient StudyIDs (IPM-<year>-<number>)')
years = sorted({int(r['StudyID'].split('-')[1]) for r in pat})
before = sum(int(r['StudyID'].split('-')[1]) < 2019 for r in pat)
print(f'   years {years[0]}-{years[-1]}; {before} of {len(pat)} patient IDs carry a year before 2019')
print('   Methods 2.1: study conducted "between January 2019 and December 2023"')
