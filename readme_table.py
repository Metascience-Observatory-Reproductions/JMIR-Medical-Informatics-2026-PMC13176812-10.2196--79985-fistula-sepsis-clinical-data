"""Print the README's published-vs-generated table (first and last three patients) from compare.csv."""

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / 'compare.csv', encoding='utf-8')))
COLS = [('Age', 0), ('SOFA_Score', 1), ('APACHE_II', 1), ('ICU_Stay_Days', 0), ('CRP_Level', 1),
        ('WBC_Count', 1), ('Lactate_Level', 2), ('Sepsis_Status', None), ('28d_Mortality', None)]
print('<table>')
print('<tr><th rowspan="2">Patient_ID</th>' + ''.join(f'<th colspan="2">{c}</th>' for c, _ in COLS) + '</tr>')
print('<tr>' + '<th>pub.</th><th>gen.</th>' * len(COLS) + '</tr>')
for r in rows[:3] + rows[-3:]:
    cells = []
    for c, nd in COLS:
        g = r[f'{c}_generated']
        g = g if nd is None else f'{float(g):.{nd}f}'
        cells.append(f'<td>{r[c + "_published"]}</td><td>{g}</td>')
    print(f'<tr><td>{r["Patient_ID"]}</td>' + ''.join(cells) + '</tr>')
print('</table>')
