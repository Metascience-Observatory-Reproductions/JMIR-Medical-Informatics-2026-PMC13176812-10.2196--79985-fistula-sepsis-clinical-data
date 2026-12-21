"""Consistency checks on Multimedia Appendix 1 that need no random-number generator.

Compares the appendix with the cohort sizes and the Table 3 summaries printed in the article,
and lists properties of the values (score ranges, rounding, independence of the columns).
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / 'appendix1_clinical_data.csv', encoding='utf-8')))
n = len(rows)
col = {c: [r[c] for r in rows] for c in rows[0]}
num = {c: np.array(col[c], float) for c in ['Age', 'SOFA_Score', 'APACHE_II', 'ICU_Stay_Days',
                                            'CRP_Level', 'WBC_Count', 'Lactate_Level']}
sepsis = np.array(col['Sepsis_Status']) == 'Yes'

print(f'1. Size. The appendix has {n} patients ({col["Patient_ID"][0]}-{col["Patient_ID"][-1]}, '
      f'IDs in order: {col["Patient_ID"] == [f"P{i:04d}" for i in range(1, n + 1)]}).')
print('   Article: external eICU cohort n = 134 (Table 3); test-set subgroups in Table 4 add to '
      f'{302 + 298} by age (302 + 298) and {271 + 329} by admission type (271 + 329).')

print('\n2. Appendix vs Table 3 (eICU cohort, n = 134). Mean (SD) or n (%); P from the same tests '
      'the Table 3 footnote names (unpaired t test, chi-square).')
T3 = {  # Table 3 as printed: total, sepsis, nonsepsis, P
    'Age': ('59.2 (12.9)', '60.8 (12.3)', '58.3 (13.1)', '.31'),
    'APACHE_II': ('17.3 (6.1)', '20.1 (5.8)', '15.7 (5.9)', '.003'),
    'SOFA_Score': ('7.6 (3.2)', '9.2 (3.4)', '6.7 (2.9)', '.001'),
    'Lactate_Level': ('2.6 (1.3)', '3.1 (1.1)', '2.3 (1.3)', '.004'),
    'CRP_Level': ('80.2 (30.9)', '94.5 (28.4)', '71.5 (30.1)', '<.001'),
    'WBC_Count': ('12.2 (4.7)', '13.9 (4.9)', '11.2 (4.4)', '.006'),
}
print(f'   {"variable":14s} {"appendix all":>14s} {"sepsis":>13s} {"no sepsis":>13s} {"P":>6s}   '
      f'| Table 3: all, sepsis, nonsepsis, P')
for c, t3 in T3.items():
    x = num[c]
    p = stats.ttest_ind(x[sepsis], x[~sepsis]).pvalue
    f = lambda v: f'{v.mean():.1f} ({v.std(ddof=1):.1f})'
    print(f'   {c:14s} {f(x):>14s} {f(x[sepsis]):>13s} {f(x[~sepsis]):>13s} {p:6.2f}   | {", ".join(t3)}')


def count_row(label, mask, t3):
    tab = np.array([[np.sum(mask & sepsis), np.sum(~mask & sepsis)],
                    [np.sum(mask & ~sepsis), np.sum(~mask & ~sepsis)]])
    p = stats.chi2_contingency(tab)[1]
    print(f'   {label:14s} {mask.sum():>6d} ({100 * mask.mean():.1f}) {tab[0, 0]:>6d} ({100 * tab[0, 0] / sepsis.sum():.1f})'
          f' {tab[1, 0]:>6d} ({100 * tab[1, 0] / (~sepsis).sum():.1f}) {p:6.2f}   | {t3}')


count_row('Male', np.array(col['Sex']) == 'Male', '84 (62.7), 33 (66.0), 51 (60.7), .53')
count_row('28d mortality', np.array(col['28d_Mortality']) == 'Deceased', '27 (20.1), 18 (36.0), 9 (10.7), <.001')
print(f'   Sepsis: {sepsis.sum()} of {n} ({100 * sepsis.mean():.0f}%) in the appendix; Table 3 footnote: '
      '"50 (37.3%) had enterocutaneous fistula–related sepsis".')

print('\n3. Severity scores. SOFA is a sum of six 0-4 organ scores (0-24) and APACHE II a points '
      'score (0-71); both are whole numbers.')
for c in ['SOFA_Score', 'APACHE_II']:
    x = num[c]
    print(f'   {c}: range {x.min()} to {x.max()}; {np.sum(x < 0)} negative; '
          f'{np.sum(x != np.round(x))} of {n} not whole numbers.')

print('\n4. Ranges of the continuous columns (each a uniform draw in replay.py).')
for c, (lo, hi) in [('CRP_Level', (5, 200)), ('WBC_Count', (3, 20)), ('Lactate_Level', (0.5, 8))]:
    x = num[c]
    q = np.histogram(x, bins=4, range=(lo, hi))[0]
    print(f'   {c}: min {x.min()}, max {x.max()}, mean {x.mean():.2f}; counts in the 4 quarters of '
          f'[{lo}, {hi}]: {q.tolist()}')

print('\n5. Associations a clinical dataset would be expected to show, tested in the appendix.')
dead = np.array(col['28d_Mortality']) == 'Deceased'
tab = np.array([[np.sum(dead & sepsis), np.sum(~dead & sepsis)], [np.sum(dead & ~sepsis), np.sum(~dead & ~sepsis)]])
print(f'   28-day deaths: {tab[0, 0]} of {sepsis.sum()} with sepsis, {tab[1, 0]} of {(~sepsis).sum()} without '
      f'(chi-square P = {stats.chi2_contingency(tab)[1]:.2f}).')
for a, b in [('SOFA_Score', 'APACHE_II'), ('SOFA_Score', 'Lactate_Level'), ('Age', 'APACHE_II')]:
    r, p = stats.pearsonr(num[a], num[b])
    print(f'   Pearson r({a}, {b}) = {r:.2f} (P = {p:.2f})')
for c in ['SOFA_Score', 'Lactate_Level']:
    p = stats.ttest_ind(num[c][dead], num[c][~dead]).pvalue
    print(f'   {c}, died vs survived: {num[c][dead].mean():.2f} vs {num[c][~dead].mean():.2f} (t test P = {p:.2f})')

print('\n6. Category shares in the appendix.')
for c in ['Sex', 'Admission_Type', 'Fistula_Diagnosis', 'CIAI_Presence', 'Sepsis_Status',
          '28d_Mortality', 'Immuno_Phenotype']:
    v, k = np.unique(col[c], return_counts=True)
    print(f'   {c}: ' + ', '.join(f'{a} {b}' for a, b in zip(v, k)))

fd = np.array(col['Fistula_Diagnosis'])
print('\n7. Inclusion criterion. Methods: "Inclusion criteria were (1) confirmed ECF diagnosis". '
      f'Appendix Fistula_Diagnosis: {np.sum(fd == "Confirmed")} Confirmed, {np.sum(fd == "Suspected")} Suspected, '
      f'{np.sum(fd == "Absent")} Absent.')
