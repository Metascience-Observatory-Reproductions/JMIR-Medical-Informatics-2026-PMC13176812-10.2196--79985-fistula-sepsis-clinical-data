# Reproducing data in "Enterocutaneous Fistula–Associated Sepsis and Mortality: Development and Validation of a Multimodal Artificial Intelligence Prediction Model" with a random number generator

**Summary**

- Every value in Multimedia Appendix 1, the paper's 100-patient table of clinical variables, is
  reproduced: **1,400 of 1,400 cells** in 14 columns (age, sex, admission type, fistula diagnosis,
  infection, sepsis, SOFA, APACHE II, ICU days, 28-day mortality, CRP, white cells, lactate,
  immune phenotype). Only the row counter `Patient_ID` (P0001–P0100) is not drawn.
- The recipe is a short NumPy program: `np.random.seed(42)`, then one `randint`, `choice`,
  `normal` or `uniform` call of 100 values per column, left to right. Examples: SOFA =
  `normal(6, 3)`, APACHE II = `normal(16, 5)`, lactate = `uniform(0.5, 8)`.
- The paper calls the appendix "The collected clinical data" and says, in Methods, "The collected
  clinical data are presented in Multimedia Appendix 1". It does not say the values were simulated.
- The appendix matches no cohort the paper describes (eICU validation cohort n = 134; test-set
  subgroups add to 600). Its SOFA column has negative and non-integer scores, and none of the
  clinical associations that Table 3 reports for sepsis appear in it.

**Paper.** Hui Li, Jing Chen, Peijun Lin, Youmei Pan, Yawen Cao, Wenfeng Xie. "Enterocutaneous
Fistula–Associated Sepsis and Mortality: Development and Validation of a Multimodal Artificial
Intelligence Prediction Model." *JMIR Medical Informatics* 2026; 14: e79985, published 30 April
2026. [doi:10.2196/79985](https://doi.org/10.2196/79985) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13176812).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article at
   [doi:10.2196/79985](https://doi.org/10.2196/79985) and download Multimedia Appendix 1,
   `medinform_v14i1e79985_app1.pdf` (also in the PMC Open Access bucket:
   <https://pmc-oa-opendata.s3.amazonaws.com/PMC13176812.1/medinform_v14i1e79985_app1.pdf>). It is
   one 100-row table split over 6 pages: pages 1–2 hold `Patient_ID` to `Fistula_Diagnosis`,
   pages 3–4 `CIAI_Presence` to `ICU_Stay_Days`, and pages 5–6 `28d_Mortality` to
   `Immuno_Phenotype`; each pair of pages holds rows P0001–P0050 and P0051–P0100.
   `appendix1_clinical_data.csv` in this repository is a transcription of all 15 columns and 100
   rows, cell text as printed, so you can check it against the PDF.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/JMIR-Medical-Informatics-2026-PMC13176812-10.2196--79985-fistula-sepsis-clinical-data.git
   cd JMIR-Medical-Informatics-2026-PMC13176812-10.2196--79985-fistula-sepsis-clinical-data
   ```
3. **Install.** Python 3, then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (`np.random.seed`), whose stream has not changed
   between NumPy versions. SciPy is only needed by `checks.py`.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Age                100 of 100 cells reproduced
   Sex                100 of 100 cells reproduced
   Admission_Type     100 of 100 cells reproduced
   Fistula_Diagnosis  100 of 100 cells reproduced
   CIAI_Presence      100 of 100 cells reproduced
   Sepsis_Status      100 of 100 cells reproduced
   SOFA_Score         100 of 100 cells reproduced
   APACHE_II          100 of 100 cells reproduced
   ICU_Stay_Days      100 of 100 cells reproduced
   28d_Mortality      100 of 100 cells reproduced
   CRP_Level          100 of 100 cells reproduced
   WBC_Count          100 of 100 cells reproduced
   Lactate_Level      100 of 100 cells reproduced
   Immuno_Phenotype   100 of 100 cells reproduced

   1400 of 1400 cells reproduced (Patient_ID P0001-P0100 is a row counter, not drawn).
   ```
   Success is the last line `1400 of 1400 cells reproduced` and exit status 0. The script writes
   `compare.csv`, with the published value, the generated value and their difference for every
   cell.
5. **Check it by hand, without this repository's code.** Paste into a plain Python session:
   ```python
   import numpy as np
   np.random.seed(42)
   age = np.random.randint(18, 85, 100)
   sex = np.random.choice(['Male', 'Female'], 100)
   adm = np.random.choice(['Emergency', 'Elective', 'Urgent'], 100)
   fis = np.random.choice(['Confirmed', 'Suspected', 'Absent'], 100, p=[0.6, 0.3, 0.1])
   ciai = np.random.choice(['Yes', 'No'], 100, p=[0.7, 0.3])
   sepsis = np.random.choice(['Yes', 'No'], 100, p=[0.5, 0.5])
   sofa = np.random.normal(6, 3, 100)
   print(age[:4], sex[:4], np.round(sofa[:4], 1))
   ```
   It prints `[69 32 78 38] ['Male' 'Female' 'Male' 'Male'] [ 5.7 10.6  4.2 10.3]`. In the
   appendix, patients P0001–P0004 have `Age` 69, 32, 78, 38 (page 1), `Sex` Male, Female, Male,
   Male (page 1) and `SOFA_Score` 5.7, 10.6, 4.2, 10.3 (page 3).

## Dataset

Multimedia Appendix 1 is a table of 100 patients (P0001–P0100) with 14 variables: demographics
(`Age`, `Sex`, `Admission_Type`), diagnoses (`Fistula_Diagnosis`, `CIAI_Presence`,
`Sepsis_Status`), severity scores (`SOFA_Score`, `APACHE_II`), outcomes (`ICU_Stay_Days`,
`28d_Mortality`), laboratory values (`CRP_Level`, `WBC_Count`, `Lactate_Level`) and
`Immuno_Phenotype`.

What the paper says about it:

- Caption of Multimedia Appendix 1: "The collected clinical data."
- Methods, Study Patients and Sample Collection: "This retrospective study utilized publicly
  available databases and did not directly involve patient recruitment or intervention. The study
  population comprised adult patients diagnosed with CIAI, sepsis, or both from the Medical
  Information Mart for Intensive Care III [MIMIC-III], electronic Intensive Care Unit (eICU), and
  Gene Expression Omnibus (GEO) databases." Then: "The collected clinical data are presented in
  Multimedia Appendix 1."
- Data Availability: "All data generated or analyzed during this study are included in this
  article or its multimedia appendices."

The only mentions of synthetic or simulated data concern augmentation of the training set
(Methods, Data Balancing and Augmentation Strategies): "phenotypic data used the synthetic
minority over-sampling technique for minority class augmentation; genomic data incorporated
Gaussian noise injection to improve model robustness; imaging data underwent standard data
augmentation (rotation/flipping) to simulate clinical complexity". The appendix is not described
as augmented, synthetic or illustrative. The paper names Python among its tools: "All statistical
analyses were performed in R (version 4.2.3), Python (version 3.10), and SPSS (version 26.0)
environments" (Statistical Analysis).

## Finding

The whole appendix is one run of NumPy's legacy generator, seeded once with 42, drawing 100
values per column from left to right:

```python
import numpy as np

N = 100                                   # patients P0001-P0100, one row each

np.random.seed(42)                        # one seed for the whole table

# pages 1-2
age = np.random.randint(18, 85, N)                                                      # Age: whole numbers 18-84
sex = np.random.choice(['Male', 'Female'], N)                                           # Sex
admission = np.random.choice(['Emergency', 'Elective', 'Urgent'], N)                    # Admission_Type
fistula = np.random.choice(['Confirmed', 'Suspected', 'Absent'], N, p=[0.6, 0.3, 0.1])  # Fistula_Diagnosis

# pages 3-4
ciai = np.random.choice(['Yes', 'No'], N, p=[0.7, 0.3])                                 # CIAI_Presence
sepsis = np.random.choice(['Yes', 'No'], N, p=[0.5, 0.5])                               # Sepsis_Status
sofa = np.round(np.random.normal(6, 3, N), 1)                                           # SOFA_Score: mean 6, SD 3
apache = np.round(np.random.normal(16, 5, N), 1)                                        # APACHE_II: mean 16, SD 5
icu_days = np.random.randint(1, 30, N)                                                  # ICU_Stay_Days: 1-29

# pages 5-6
mortality = np.random.choice(['Alive', 'Deceased'], N, p=[0.75, 0.25])                  # 28d_Mortality
crp = np.round(np.random.uniform(5, 200, N), 1)                                         # CRP_Level: 5-200
wbc = np.round(np.random.uniform(3, 20, N), 1)                                          # WBC_Count: 3-20
lactate = np.round(np.random.uniform(0.5, 8, N), 2)                                     # Lactate_Level: 0.5-8
phenotype = np.random.choice(['Immune activation', 'Immune imbalance', 'Immunosuppression'], N)  # Immuno_Phenotype

print('Patient_ID,Age,Sex,Admission_Type,Fistula_Diagnosis,CIAI_Presence,Sepsis_Status,SOFA_Score,'
      'APACHE_II,ICU_Stay_Days,28d_Mortality,CRP_Level,WBC_Count,Lactate_Level,Immuno_Phenotype')
for i in range(N):
    print(f'P{i + 1:04d},{age[i]},{sex[i]},{admission[i]},{fistula[i]},{ciai[i]},{sepsis[i]},'
          f'{sofa[i]},{apache[i]},{icu_days[i]},{mortality[i]},{crp[i]},{wbc[i]},{lactate[i]},{phenotype[i]}')
```

- **Distributions.** Two integer columns are `randint` (age 18–84, ICU stay 1–29 days); SOFA and
  APACHE II are normal draws rounded to 1 decimal; CRP, white cells and lactate are uniform draws
  rounded to 1, 1 and 2 decimals; the seven text columns are `choice`, four of them with
  probabilities (fistula 0.6 / 0.3 / 0.1, infection 0.7 / 0.3, sepsis 0.5 / 0.5, 28-day
  survival 0.75 / 0.25) and three without.
- **Stream order.** The 14 calls follow the appendix's column order exactly, with nothing drawn
  between them, so the program is a single pass from the seed.
- **How tightly the constants are pinned** (`python parameters.py`). The ICU bounds `randint(1, 30)`
  are the only ones that work; for age, any upper bound from 83 to 88 gives the same 100 values
  (85 is used). Each probability above lies inside the narrow interval the data allow (for
  example 28-day survival between 0.74996 and 0.77553, sepsis between 0.48167 and 0.51333).
  Drawing the two-level columns without `p=` reproduces only 43–58 of 100 cells. A least-squares
  fit on the replayed draws gives SOFA = 5.9973 + 2.9962 z and lactate = 0.5003 + 7.4999 u,
  next to the round constants used.
- **Printing.** The appendix drops trailing zeros (P0098 APACHE II is printed `21`, generated
  21.049; P0100 lactate `5.6`, generated 5.6037). Values are compared as numbers.
- The paper does not say that any of these values were simulated.

To run it and check it against the appendix, see "How to reproduce".

## Published vs generated values

The first and last three patients for nine of the 14 columns, generated values rounded as
printed (`python readme_table.py` builds this table from `compare.csv`; all 1,400 cells are in
`compare.csv`):

<table>
<tr><th rowspan="2">Patient_ID</th><th colspan="2">Age</th><th colspan="2">SOFA_Score</th><th colspan="2">APACHE_II</th><th colspan="2">ICU_Stay_Days</th><th colspan="2">CRP_Level</th><th colspan="2">WBC_Count</th><th colspan="2">Lactate_Level</th><th colspan="2">Sepsis_Status</th><th colspan="2">28d_Mortality</th></tr>
<tr><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th></tr>
<tr><td>P0001</td><td>69</td><td>69</td><td>5.7</td><td>5.7</td><td>12.1</td><td>12.1</td><td>4</td><td>4</td><td>153.9</td><td>153.9</td><td>18.6</td><td>18.6</td><td>2.49</td><td>2.49</td><td>No</td><td>No</td><td>Alive</td><td>Alive</td></tr>
<tr><td>P0002</td><td>32</td><td>32</td><td>10.6</td><td>10.6</td><td>18.9</td><td>18.9</td><td>22</td><td>22</td><td>32.3</td><td>32.3</td><td>3.6</td><td>3.6</td><td>1.47</td><td>1.47</td><td>No</td><td>No</td><td>Alive</td><td>Alive</td></tr>
<tr><td>P0003</td><td>78</td><td>78</td><td>4.2</td><td>4.2</td><td>21.9</td><td>21.9</td><td>2</td><td>2</td><td>174.4</td><td>174.4</td><td>14.9</td><td>14.9</td><td>7.17</td><td>7.17</td><td>Yes</td><td>Yes</td><td>Deceased</td><td>Deceased</td></tr>
<tr><td>P0098</td><td>64</td><td>64</td><td>8.7</td><td>8.7</td><td>21</td><td>21.0</td><td>15</td><td>15</td><td>185.4</td><td>185.4</td><td>12.9</td><td>12.9</td><td>2.16</td><td>2.16</td><td>No</td><td>No</td><td>Alive</td><td>Alive</td></tr>
<tr><td>P0099</td><td>20</td><td>20</td><td>3.4</td><td>3.4</td><td>13.5</td><td>13.5</td><td>21</td><td>21</td><td>40.2</td><td>40.2</td><td>4.6</td><td>4.6</td><td>1.12</td><td>1.12</td><td>Yes</td><td>Yes</td><td>Alive</td><td>Alive</td></tr>
<tr><td>P0100</td><td>18</td><td>18</td><td>5.3</td><td>5.3</td><td>17.9</td><td>17.9</td><td>15</td><td>15</td><td>115.7</td><td>115.7</td><td>17.9</td><td>17.9</td><td>5.6</td><td>5.60</td><td>Yes</td><td>Yes</td><td>Deceased</td><td>Deceased</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Cohort size.** The appendix has 100 patients. The article's external eICU cohort has
   n = 134 (Table 3), and the Table 4 test-set subgroups add to 600 (302 + 298 by age, 271 + 329
   by admission type). No cohort of 100 is described.
2. **The appendix does not match Table 3.** Appendix vs Table 3 (all patients):
   age 50.8 (SD 21.1) vs 59.2 (12.9); SOFA 6.2 (2.9) vs 7.6 (3.2); APACHE II 16.6 (5.4) vs
   17.3 (6.1); lactate 4.5 (2.2) vs 2.6 (1.3); CRP 101.6 (56.6) vs 80.2 (30.9); male 52% vs 62.7%;
   sepsis 51 of 100 vs 50 of 134 (37.3%).
3. **No association with sepsis.** Table 3 reports higher SOFA (9.2 vs 6.7, P = .001), APACHE II,
   lactate, CRP and white cells, and higher 28-day mortality (36.0% vs 10.7%, P < .001), in
   sepsis. In the appendix, SOFA is 6.1 vs 6.2 (P = 0.90), 28-day deaths are 8 of 51 with sepsis
   and 8 of 49 without (P = 1.00), and APACHE II is lower with sepsis (15.5 vs 17.7, P = 0.04).
4. **Severity scores outside their scale.** SOFA is a whole-number score from 0 to 24. The
   appendix's SOFA ranges from −1.8 to 12.1, with 3 negative values, and 93 of 100 SOFA and 89 of
   100 APACHE II values are not whole numbers.
5. **No correlation between related measures.** SOFA and APACHE II: r = 0.09 (P = 0.38); SOFA
   and lactate: r = −0.05; age and APACHE II: r = 0.05. SOFA is not higher in patients who died
   (5.33 vs 6.31, P = 0.22).
6. **Flat laboratory values.** CRP (7.1–197.6), white cells (3.3–20.0) and lactate (0.55–7.98)
   fill their ranges roughly evenly; lactate has 21, 21, 28 and 30 values in the four quarters
   of 0.5–8 mmol/L.
7. **Inclusion criterion.** Methods: "Inclusion criteria were (1) confirmed ECF diagnosis". The
   appendix's `Fistula_Diagnosis` has 66 Confirmed, 25 Suspected and 9 Absent.

## Figures and later versions

No figure in the article plots the appendix's per-patient values (the figures show model
performance, SHAP and LIME explanations, and transcriptomic analyses), so there is no figure
comparison. A correction (JMIR Medical Informatics 2026; 14: e104943,
[doi:10.2196/104943](https://doi.org/10.2196/104943)) changes only the authors' affiliation; it
does not mention the appendix. No preprint or thesis version was found in Europe PMC.

## Not explained

- **The age upper bound.** Any `randint(18, h)` with h from 83 to 88 gives the same ages; the
  data cannot tell them apart.
- **The probabilities.** The data fix each probability only to an interval (see `parameters.py`);
  the round values in the program are the simplest in those intervals.
- **Multimedia Appendix 2** (`medinform_v14i1e79985_app2.docx`) holds supplementary figures as
  images; it was not screened.

## Open checks

- Whether the clinical data in the MIMIC-III and eICU databases the paper names would give the
  cohort, summaries and model results the paper reports; this needs credentialed database access.
- Whether the model results in Tables 2, 4 and 5 were computed from the appendix's 100 rows, from
  other data, or from neither.

## Technical notes

- The rngdetect screen matched five runs inside three columns (80 values): APACHE II rows
  P0032–P0045, SOFA rows P0061–P0081 and lactate rows P0037–P0050, P0061–P0078 and P0080–P0092
  (`python parameters.py` locates them). The screen reseeds for each block and counts draws in
  its own units, so its stream positions (for example 470–490 for SOFA) are not row numbers. The
  single program above reproduces the whole table, including those blocks.
- `choice` without `p=` draws one 32-bit word per value through `randint`; `choice` with `p=`
  uses one double (two words) per value; `randint(18, 85)` rejects masked words above 66. The
  normal draws use NumPy's legacy polar method; SOFA and APACHE II take 200 values, so no cached
  value carries over to the next column.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-file screen, 2026-12-21).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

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
| F1B1 | medinform_v14i1e79985_app1.pdf [page 3],  | `np.random.seed(42)`, then `np.random.randint(0, 2**16)`, then `np.random.normal(16, 5, 555)` | — | 541–554 | 14 of 14 |
| F2B1 | medinform_v14i1e79985_app1.pdf [page 4],  | `np.random.seed(42)`, then `np.random.randint(0, 2**16)`, then `np.random.normal(6, 3, 491)` | — | 470–490 | 21 of 21 |
| F3B1 | medinform_v14i1e79985_app1.pdf [page 5],  | `np.random.seed(42)`, then `0.5 + 7.5 * np.random.random_sample(1168)` | `rng(42)`, then `0.5 + 7.5 * rand(1168, 1)` | 1154–1167 | 14 of 14 |
| F4B1 | medinform_v14i1e79985_app1.pdf [page 6],  | `np.random.seed(42)`, then `0.5 + 7.5 * np.random.random_sample(1196)` | `rng(42)`, then `0.5 + 7.5 * rand(1196, 1)` | 1178–1195 | 18 of 18 |
| F4B2 | medinform_v14i1e79985_app1.pdf [page 6],  | `np.random.seed(42)`, then `0.5 + 7.5 * np.random.random_sample(1210)` | `rng(42)`, then `0.5 + 7.5 * rand(1210, 1)` | 1197–1209 | 13 of 13 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `appendix1_clinical_data.csv` | Multimedia Appendix 1 transcribed: 100 rows, 15 columns, cell text as printed |
| `replay.py` | regenerates the appendix with NumPy (seed 42) and compares all 1,400 cells; writes `compare.csv`; exits non-zero on any mismatch |
| `compare.csv` | per patient and column: published, generated (exact generator output) and diff (published − generated) |
| `parameters.py` | which constants reproduce each column, and where the screen's matched blocks sit |
| `checks.py` | checks that need no generator: cohort size, Table 3 comparison, score ranges, associations |
| `readme_table.py` | prints the published-vs-generated table above from `compare.csv` |
| `requirements.txt` | NumPy, and SciPy for `checks.py` |
| `sources/` | the article PDF, appendices and correction notice, for local reference; not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python parameters.py
python checks.py
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated.** None in the article.
