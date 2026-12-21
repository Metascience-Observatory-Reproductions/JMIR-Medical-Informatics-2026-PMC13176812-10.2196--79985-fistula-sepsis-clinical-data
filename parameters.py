"""How tightly the published appendix pins down the constants in replay.py.

For each column, replays the program up to that column and asks which nearby constants also
reproduce it. Then locates the rngdetect screen's 5 matched blocks among the 100 rows.
NumPy only; no rngdetect.
"""

import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 100
pub = list(csv.DictReader(open(HERE / 'appendix1_clinical_data.csv', encoding='utf-8')))
col = {c: [r[c] for r in pub] for c in pub[0]}


def state_before(column):
    """RandomState positioned just before `column` is drawn, following replay.py."""
    rs = np.random.RandomState(42)
    steps = [
        ('Age', lambda: rs.randint(18, 85, N)),
        ('Sex', lambda: rs.choice(['Male', 'Female'], N)),
        ('Admission_Type', lambda: rs.choice(['Emergency', 'Elective', 'Urgent'], N)),
        ('Fistula_Diagnosis', lambda: rs.choice(['Confirmed', 'Suspected', 'Absent'], N, p=[0.6, 0.3, 0.1])),
        ('CIAI_Presence', lambda: rs.choice(['Yes', 'No'], N, p=[0.7, 0.3])),
        ('Sepsis_Status', lambda: rs.choice(['Yes', 'No'], N, p=[0.5, 0.5])),
        ('SOFA_Score', lambda: rs.normal(6, 3, N)),
        ('APACHE_II', lambda: rs.normal(16, 5, N)),
        ('ICU_Stay_Days', lambda: rs.randint(1, 30, N)),
        ('28d_Mortality', lambda: rs.choice(['Alive', 'Deceased'], N, p=[0.75, 0.25])),
        ('CRP_Level', lambda: rs.uniform(5, 200, N)),
        ('WBC_Count', lambda: rs.uniform(3, 20, N)),
        ('Lactate_Level', lambda: rs.uniform(0.5, 8, N)),
    ]
    for name, draw in steps:
        if name == column:
            return rs
        draw()
    return rs


print('1. Integer columns: which randint(low, high) bounds reproduce the column')
age = np.array(col['Age'], int)
icu = np.array(col['ICU_Stay_Days'], int)
for name, obs, lows, highs in [('Age', age, range(10, 26), range(age.max() + 1, 121)),
                               ('ICU_Stay_Days', icu, range(0, 3), range(icu.max() + 1, 61))]:
    good = []
    for lo in lows:
        for hi in highs:
            if (state_before(name).randint(lo, hi, N) == obs).all():
                good.append((lo, hi))
    print(f'   {name}: observed {obs.min()}-{obs.max()}; reproduced by randint{good[0]} only'
          if len(good) == 1 else f'   {name}: observed {obs.min()}-{obs.max()}; reproduced by randint(low, high) for {good}')

print('\n2. Categorical columns drawn with p=: the interval each cut point must lie in')
for name, levels, p in [('Fistula_Diagnosis', ['Confirmed', 'Suspected', 'Absent'], [0.6, 0.3, 0.1]),
                        ('CIAI_Presence', ['Yes', 'No'], [0.7, 0.3]),
                        ('Sepsis_Status', ['Yes', 'No'], [0.5, 0.5]),
                        ('28d_Mortality', ['Alive', 'Deceased'], [0.75, 0.25])]:
    u = state_before(name).random_sample(N)        # choice(p=...) takes one uniform per row
    k = np.array([levels.index(x) for x in col[name]])
    for j in range(len(levels) - 1):
        lo, hi = u[k <= j].max(), u[k > j].min()
        cut = sum(p[:j + 1])
        print(f'   {name}: cut after {levels[j]!r} must lie in ({lo:.5f}, {hi:.5f}); replay.py uses {cut:.2f}')
    if len(levels) == 2:   # the uniform form choice(levels, N) draws differently: show it fails
        alt = state_before(name).choice(levels, N)
        print(f'   {name}: choice({levels}, N) without p reproduces {(alt == np.array(col[name])).sum()} of {N}')

print('\n3. Continuous columns: least-squares fit of published = a + b * draw on the replayed draws')
for name, kind in [('SOFA_Score', 'normal'), ('APACHE_II', 'normal'), ('CRP_Level', 'uniform'),
                   ('WBC_Count', 'uniform'), ('Lactate_Level', 'uniform')]:
    rs = state_before(name)
    x = rs.standard_normal(N) if kind == 'normal' else rs.random_sample(N)
    y = np.array(col[name], float)
    b, a = np.polyfit(x, y, 1)
    print(f'   {name}: a = {a:.4f}, b = {b:.4f}  ({kind}; replay.py: '
          + {'SOFA_Score': 'normal(6, 3)', 'APACHE_II': 'normal(16, 5)', 'CRP_Level': 'uniform(5, 200) = 5 + 195 u',
             'WBC_Count': 'uniform(3, 20) = 3 + 17 u', 'Lactate_Level': 'uniform(0.5, 8) = 0.5 + 7.5 u'}[name] + ')')

print('\n4. Where the rngdetect screen\'s matched blocks sit among the 100 rows')
kit = HERE / 'rngdetect_replay_kit' / 'published_values.csv'
if not kit.exists():
    print('   rngdetect_replay_kit/published_values.csv not present')
else:
    kv = {}
    for r in csv.DictReader(open(kit, encoding='utf-8')):
        if r['claimed'] == '1':
            kv.setdefault(r['block'], []).append(r['published'])
    for block, vals in kv.items():
        hits = []
        for name in ['SOFA_Score', 'APACHE_II', 'CRP_Level', 'WBC_Count', 'Lactate_Level']:
            c = [float(v) for v in col[name]]
            v = [float(x) for x in vals]
            for s in range(N - len(v) + 1):
                if c[s:s + len(v)] == v:
                    hits.append(f'{name} rows P{s + 1:04d}-P{s + len(v):04d}')
        print(f'   {block}: {len(vals)} values = ' + '; '.join(hits))
