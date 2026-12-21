"""Regenerate Multimedia Appendix 1 ("The collected clinical data") of Li et al. 2026,
JMIR Medical Informatics 14:e79985, with NumPy's legacy generator seeded with 42, and compare
every cell with the published table (appendix1_clinical_data.csv).

Writes compare.csv (Patient_ID, then published / generated / diff for each column) and exits
non-zero unless every one of the 1,400 generated cells equals the published cell.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 100

# --- the generating program: one seed, the columns drawn left to right -----------------------
np.random.seed(42)
GEN = {}
GEN['Age'] = np.random.randint(18, 85, N)                     # any upper bound 83-88 gives the same values
GEN['Sex'] = np.random.choice(['Male', 'Female'], N)
GEN['Admission_Type'] = np.random.choice(['Emergency', 'Elective', 'Urgent'], N)
GEN['Fistula_Diagnosis'] = np.random.choice(['Confirmed', 'Suspected', 'Absent'], N, p=[0.6, 0.3, 0.1])
GEN['CIAI_Presence'] = np.random.choice(['Yes', 'No'], N, p=[0.7, 0.3])
GEN['Sepsis_Status'] = np.random.choice(['Yes', 'No'], N, p=[0.5, 0.5])
GEN['SOFA_Score'] = np.random.normal(6, 3, N)
GEN['APACHE_II'] = np.random.normal(16, 5, N)
GEN['ICU_Stay_Days'] = np.random.randint(1, 30, N)
GEN['28d_Mortality'] = np.random.choice(['Alive', 'Deceased'], N, p=[0.75, 0.25])
GEN['CRP_Level'] = np.random.uniform(5, 200, N)
GEN['WBC_Count'] = np.random.uniform(3, 20, N)
GEN['Lactate_Level'] = np.random.uniform(0.5, 8, N)
GEN['Immuno_Phenotype'] = np.random.choice(['Immune activation', 'Immune imbalance', 'Immunosuppression'], N)

# decimals printed in the appendix for each numeric column (None = text column)
DECIMALS = {'Age': 0, 'Sex': None, 'Admission_Type': None, 'Fistula_Diagnosis': None,
            'CIAI_Presence': None, 'Sepsis_Status': None, 'SOFA_Score': 1, 'APACHE_II': 1,
            'ICU_Stay_Days': 0, '28d_Mortality': None, 'CRP_Level': 1, 'WBC_Count': 1,
            'Lactate_Level': 2, 'Immuno_Phenotype': None}

# --- compare with the published appendix -------------------------------------------------------
rows = list(csv.DictReader(open(HERE / 'appendix1_clinical_data.csv', encoding='utf-8')))
assert len(rows) == N
out = []
ok = {c: 0 for c in GEN}
for i, r in enumerate(rows):
    rec = {'Patient_ID': r['Patient_ID']}
    for c, nd in DECIMALS.items():
        pub, g = r[c], GEN[c][i]
        if nd is None:                                       # categorical: compare as text
            gen_txt, diff, same = str(g), '', str(g) == pub
        else:
            g = int(g) if nd == 0 and np.issubdtype(type(g), np.integer) else float(g)
            gen_txt = repr(g)
            d = float(pub) - g
            diff = '0' if d == 0 else f'{d:.2e}'
            same = round(g, nd) == float(pub)                # the generated value rounded as printed
        ok[c] += same
        rec[f'{c}_published'], rec[f'{c}_generated'], rec[f'{c}_diff'] = pub, gen_txt, diff
    out.append(rec)

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for c in GEN:
    print(f'{c:18s} {ok[c]:3d} of {N} cells reproduced')
total = sum(ok.values())
print(f'\n{total} of {N * len(GEN)} cells reproduced (Patient_ID P0001-P0100 is a row counter, not drawn).')
sys.exit(0 if total == N * len(GEN) else 1)
