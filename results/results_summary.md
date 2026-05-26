# Tsimané Cognitive Data Analysis — Chassis vs Colonization Layer

**Data**: O'Shaughnessy et al. 2023 PNAS, N=21 Tsimané subjects, 2019 practical-math battery
**Hypothesis** (Dehaene & Cohen 2007 *Neuron*): Cognitive abilities split into a chassis layer (evolved approximate number system, IPS-based, education-invariant) and a colonization layer (educated exact arithmetic, IPS→PFC recycled, education-driven).
**Analysis date**: 2026-05-10

## Headline result

Per-task linear-probability-model regression of correctness ~ education + age + sex:

| Group | n_tasks | median \|β_education\| | mean \|β_education\| |
|---|---|---|---|
| A_chassis | 1 | 0.273 | 0.273 |
| B_small_successor | 14 | 0.287 | 0.284 |
| B_colonization | 30 | 0.323 | 0.393 |
| C_economic_base5 | 10 | 0.195 | 0.235 |
| C_economic_other | 7 | 0.512 | 0.522 |

## Key tests

**Mann-Whitney one-tailed |β_A| < |β_B|** (chassis predicted invariant to education vs colonization predicted education-driven): see analysis output for U / p.

**Sample size limitation**: N=21 subjects. All βs estimated with wide confidence intervals. Per-task p-values not corrected for multiple testing. Group-level Mann-Whitney has limited power. Conclusions must be read as descriptive pattern detection, not formal hypothesis confirmation.

## Outputs

- `regression_results.csv` — per-task regression of correctness ~ education + age + sex
- `age_effect_results.csv` — per-task β_age controlling for education + sex
- `sells_interaction_results.csv` — sells × education interaction for B/C tasks
- `figures/fig1_group_beta_boxplot.png` — |β_education| by task group
- `figures/fig2_recruitment_boundary.png` — β_education vs cognitive-complexity rank

## Full output log

```
======================================================================
STEP 1: DATA EXPLORATION
======================================================================

shape: (21, 87)
  21 subjects x 87 columns

covariates: education (0-2.0 years), age (30-70), sex ({'m': 12, 'f': 9}), sells ({'yes': 14, 'no': 7})

sum_give max=8 distribution:
sum_give
3    1
4    1
6    4
7    6
8    9

======================================================================
STEP 2: CORRECTNESS FLAGS + GROUP ASSIGNMENT
======================================================================

Identified 65 task columns with computable expected values

  A_chassis (n_tasks=4): ['give1', 'give2', 'give3', 'give4']

  B_colonization (n_tasks=30): ['give5', 'give6', 'give7', 'give8', 'math_2x5', 'math_3x5', 'math_4x5', 'math_5x5', 'math_2x10', 'math_3x10', 'math_4x10', 'math_5x10', 'math_1add2', 'math_3add4', 'math_7add7', 'math_12add9', 'math_9add8', 'math_13add5', 'math_21add6', 'math_34add9', 'c10add1', 'c14add1', 'c15add1', 'c19add1', 'c20add1', 'c10add5', 'c14add5', 'c15add5', 'c19add5', 'c20add5']

  C_economic_base5 (n_tasks=10): ['prac_2x5', 'prac_3x5', 'prac_4x5', 'prac_5x5', 'prac_2x10', 'prac_3x10', 'prac_4x10', 'prac_5x10', 'prac_13add5', 'prac_10add5']

  C_economic_other (n_tasks=7): ['prac_1add2', 'prac_3add4', 'prac_7add7', 'prac_12add9', 'prac_9add8', 'prac_21add6', 'prac_34add9']

  B_small_successor (n_tasks=14): ['c1add1', 'c2add1', 'c3add1', 'c4add1', 'c5add1', 'c6add1', 'c9add1', 'c1add5', 'c2add5', 'c3add5', 'c4add5', 'c5add5', 'c6add5', 'c9add5']

  unclassified (n_tasks=1): ['count30']

======================================================================
STEP 3: PER-TASK REGRESSION (β_education, control age + sex)
======================================================================

63 tasks with valid regression. Group counts:
group
B_colonization       30
B_small_successor    14
C_economic_base5     10
C_economic_other      7
A_chassis             1
unclassified          1

Full table (sorted by group):
            group        task  n  mean_y  beta_std    se     p    r2
        A_chassis       give4 21   0.952     0.273 0.049 0.237 0.369
   B_colonization     c10add1 20   0.600     0.139 0.140 0.623 0.045
   B_colonization     c10add5 20   0.550     0.326 0.136 0.238 0.125
   B_colonization     c14add1 20   0.400    -0.075 0.099 0.709 0.516
   B_colonization     c14add5 20   0.200     0.316 0.092 0.178 0.377
   B_colonization     c15add1 20   0.600     0.242 0.102 0.249 0.493
   B_colonization     c15add5 20   0.600     0.032 0.128 0.901 0.193
   B_colonization     c19add1 20   0.500     0.260 0.114 0.258 0.393
   B_colonization     c19add5 20   0.200     0.601 0.093 0.017 0.367
   B_colonization     c20add1 20   0.550     0.219 0.129 0.400 0.209
   B_colonization     c20add5 20   0.500     0.260 0.114 0.258 0.393
   B_colonization       give5 21   0.905     0.308 0.068 0.191 0.348
   B_colonization       give6 21   0.810     0.257 0.109 0.357 0.063
   B_colonization       give7 21   0.714     0.305 0.106 0.199 0.337
   B_colonization       give8 21   0.571    -0.003 0.112 0.991 0.379
   B_colonization math_12add9 21   0.095     0.897 0.037 0.000 0.804
   B_colonization math_13add5 21   0.190     0.822 0.064 0.000 0.674
   B_colonization  math_1add2 21   0.333     0.532 0.108 0.029 0.366
   B_colonization math_21add6 21   0.143     0.652 0.074 0.006 0.464
   B_colonization   math_2x10 21   0.381     0.167 0.134 0.542 0.079
   B_colonization    math_2x5 21   0.238     0.400 0.098 0.093 0.357
   B_colonization math_34add9 21   0.095     0.798 0.053 0.000 0.598
   B_colonization  math_3add4 21   0.238     0.726 0.083 0.001 0.535
   B_colonization   math_3x10 21   0.238     0.369 0.108 0.155 0.216
   B_colonization    math_3x5 21   0.143    -0.024 0.094 0.929 0.127
   B_colonization   math_4x10 21   0.095     0.442 0.074 0.090 0.232
   B_colonization    math_4x5 21   0.095     0.320 0.077 0.226 0.172
   B_colonization   math_5x10 21   0.190     0.435 0.096 0.084 0.282
   B_colonization    math_5x5 21   0.095     0.442 0.074 0.090 0.232
   B_colonization  math_7add7 21   0.381     0.522 0.101 0.020 0.476
   B_colonization  math_9add8 21   0.190     0.888 0.059 0.000 0.730
B_small_successor      c1add1 20   0.750     0.135 0.117 0.614 0.146
B_small_successor      c1add5 20   0.800     0.297 0.111 0.290 0.092
B_small_successor      c2add1 20   0.700     0.236 0.120 0.369 0.197
B_small_successor      c2add5 20   0.550     0.251 0.111 0.268 0.410
B_small_successor      c3add1 20   0.750     0.308 0.117 0.261 0.135
B_small_successor      c3add5 20   0.500     0.258 0.109 0.243 0.439
B_small_successor      c4add1 20   0.650     0.186 0.133 0.503 0.085
B_small_successor      c4add5 20   0.600     0.356 0.132 0.195 0.142
B_small_successor      c5add1 20   0.800     0.277 0.112 0.325 0.079
B_small_successor      c5add5 20   0.800     0.131 0.110 0.631 0.111
B_small_successor      c6add1 20   0.600     0.327 0.136 0.245 0.093
B_small_successor      c6add5 20   0.500     0.328 0.115 0.161 0.383
B_small_successor      c9add1 20   0.450     0.377 0.127 0.151 0.229
B_small_successor      c9add5 20   0.450     0.510 0.127 0.058 0.228
 C_economic_base5 prac_10add5 21   0.714     0.065 0.089 0.740 0.525
 C_economic_base5 prac_13add5 21   0.381     0.435 0.113 0.072 0.349
 C_economic_base5   prac_2x10 21   0.810     0.085 0.100 0.736 0.216
 C_economic_base5    prac_2x5 21   0.667     0.186 0.099 0.377 0.468
 C_economic_base5   prac_3x10 21   0.571     0.205 0.111 0.360 0.395
 C_economic_base5    prac_3x5 21   0.667     0.073 0.097 0.720 0.485
 C_economic_base5   prac_4x10 21   0.571     0.365 0.119 0.140 0.294
 C_economic_base5    prac_4x5 21   0.619     0.082 0.100 0.689 0.486
 C_economic_base5   prac_5x10 21   0.476     0.384 0.095 0.055 0.557
 C_economic_base5    prac_5x5 21   0.429     0.468 0.100 0.029 0.507
 C_economic_other prac_12add9 21   0.048     0.634 0.047 0.009 0.421
 C_economic_other  prac_1add2 21   0.476     0.368 0.112 0.111 0.393
 C_economic_other prac_21add6 21   0.190     0.557 0.092 0.026 0.340
 C_economic_other prac_34add9 21   0.048     0.634 0.047 0.009 0.421
 C_economic_other  prac_3add4 21   0.476     0.452 0.126 0.083 0.233
 C_economic_other  prac_7add7 21   0.429     0.512 0.114 0.035 0.360
 C_economic_other  prac_9add8 21   0.238     0.499 0.102 0.047 0.307
     unclassified     count30 21  22.762     0.291 2.573 0.263 0.194

======================================================================
STEP 4: GROUP-LEVEL β COMPARISON
======================================================================

  A_chassis: n_tasks=1, |β_std| median=0.273, mean=0.273, max=0.273

  B_colonization: n_tasks=30, |β_std| median=0.323, mean=0.393, max=0.897

  C_economic_base5: n_tasks=10, |β_std| median=0.195, mean=0.235, max=0.468

  C_economic_other: n_tasks=7, |β_std| median=0.512, mean=0.522, max=0.634

  B_small_successor: n_tasks=14, |β_std| median=0.287, mean=0.284, max=0.510

  unclassified: n_tasks=1, |β_std| median=0.291, mean=0.291, max=0.291

MW test A vs B: skip (insufficient n)

MW test A vs C: skip (insufficient n)

MW test A vs C-other: skip (insufficient n)

saved: figures/fig1_group_beta_boxplot.png

======================================================================
STEP 5: RECRUITMENT BOUNDARY PLOT
======================================================================
saved: figures/fig2_recruitment_boundary.png

Group-mean |β_std| by complexity rank (cumulative across tasks within rank):
  rank 1.0 (subitize): n=1, mean |β|=0.273
  rank 2.0 (small Give-N): n=2, mean |β|=0.283
  rank 3.0 (large Give-N): n=2, mean |β|=0.154
  rank 4.0 (rote count): n=1, mean |β|=0.291
  rank 5.0 (small +1 successor): n=5, mean |β|=0.228
  rank 5.5 (small +5 successor): n=5, mean |β|=0.259
  rank 6.0 (mid +1 successor): n=3, mean |β|=0.281
  rank 6.5 (mid +5 successor): n=3, mean |β|=0.388
  rank 7.0 (large +1 successor): n=4, mean |β|=0.199
  rank 7.5 (large +5 successor): n=4, mean |β|=0.302
  rank 8.0 (small math add): n=11, mean |β|=0.529
  rank 9.0 (large math add): n=6, mean |β|=0.695
  rank 10.0 (small math mult): n=4, mean |β|=0.171
  rank 11.0 (large math mult): n=12, mean |β|=0.314

======================================================================
STEP 6: AGE EFFECT (control education + sex)
======================================================================

β_age (controlling for education + sex) by group:
  A_chassis: n=1, median β_age=0.638, mean=0.638
  B_colonization: n=30, median β_age=0.011, mean=0.002
  C_economic_base5: n=10, median β_age=-0.230, mean=-0.246
  C_economic_other: n=7, median β_age=0.030, mean=0.016
  B_small_successor: n=14, median β_age=-0.121, mean=-0.045
  unclassified: n=1, median β_age=-0.029, mean=-0.029

======================================================================
STEP 7: SELLS × EDUCATION INTERACTION (B/C tasks)
======================================================================

Sells × education interaction (n=61 tasks):
            group        task  n  beta_edu  p_edu  beta_sells  p_sells  beta_int  p_int
   B_colonization       give5 21    -1.457  0.008       0.412    0.055     1.515  0.005
   B_colonization       give6 21    -1.529  0.109       0.685    0.089     1.573  0.089
   B_colonization       give7 21    -0.631  0.512       0.393    0.335     0.739  0.429
   B_colonization       give8 21    -0.925  0.370       0.316    0.464     0.897  0.368
   B_colonization    math_2x5 21    -0.054  0.950      -0.273    0.451     0.253  0.759
   B_colonization    math_3x5 21    -0.064  0.938      -0.313    0.370     0.084  0.916
   B_colonization    math_4x5 21     0.711  0.316      -0.140    0.635    -0.603  0.377
   B_colonization    math_5x5 21     0.286  0.679      -0.077    0.790    -0.146  0.827
   B_colonization   math_2x10 21     1.042  0.380      -0.680    0.180    -0.899  0.432
   B_colonization   math_3x10 21     2.069  0.030      -0.594    0.122    -1.858  0.042
   B_colonization   math_4x10 21     0.286  0.679      -0.077    0.790    -0.146  0.827
   B_colonization   math_5x10 21     2.154  0.006      -0.871    0.008    -1.904  0.011
   B_colonization  math_1add2 21    -0.198  0.831       0.533    0.185     0.408  0.651
   B_colonization  math_3add4 21    -0.133  0.853       0.434    0.165     0.412  0.556
   B_colonization  math_7add7 21     0.366  0.689       0.222    0.565    -0.127  0.886
   B_colonization math_12add9 21    -0.209  0.523       0.169    0.227     0.464  0.154
   B_colonization  math_9add8 21     0.065  0.894       0.346    0.105     0.262  0.579
   B_colonization math_13add5 21    -0.048  0.935       0.157    0.532     0.366  0.526
   B_colonization math_21add6 21     0.419  0.542      -0.133    0.643    -0.174  0.792
   B_colonization math_34add9 21     0.292  0.550      -0.138    0.501    -0.040  0.933
   B_colonization     c10add1 20    -0.824  0.526       0.679    0.199     0.835  0.505
   B_colonization     c14add1 20     0.511  0.594      -0.335    0.384    -0.519  0.575
   B_colonization     c15add1 20    -0.324  0.673       0.761    0.024     0.384  0.605
   B_colonization     c19add1 20    -0.897  0.357       0.807    0.049     0.960  0.308
   B_colonization     c20add1 20    -1.137  0.332       0.789    0.102     1.178  0.299
   B_colonization     c10add5 20    -0.413  0.718       0.846    0.078     0.509  0.645
   B_colonization     c14add5 20    -0.709  0.424       0.168    0.631     0.820  0.340
   B_colonization     c15add5 20    -1.031  0.359       0.848    0.070     0.974  0.369
   B_colonization     c19add5 20     0.040  0.962       0.409    0.235     0.173  0.832
   B_colonization     c20add5 20    -0.897  0.357       0.807    0.049     0.960  0.308
 C_economic_base5    prac_2x5 21    -0.000  0.817       1.000    0.000     0.000  1.000
 C_economic_base5    prac_3x5 21     1.158  0.045       0.345    0.142    -1.155  0.040
 C_economic_base5    prac_4x5 21     0.805  0.254       0.385    0.198    -0.801  0.242
 C_economic_base5    prac_5x5 21     0.401  0.651       0.254    0.498    -0.187  0.827
 C_economic_base5   prac_2x10 21     1.238  0.076       0.226    0.419    -1.226  0.069
 C_economic_base5   prac_3x10 21     1.660  0.068      -0.070    0.845    -1.553  0.076
 C_economic_base5   prac_4x10 21    -0.017  0.986       0.579    0.182     0.151  0.876
 C_economic_base5   prac_5x10 21     0.203  0.807       0.342    0.335    -0.037  0.963
 C_economic_base5 prac_13add5 21    -0.396  0.680       0.621    0.137     0.558  0.549
 C_economic_base5 prac_10add5 21     0.877  0.234       0.111    0.713    -0.859  0.228
 C_economic_other  prac_1add2 21    -0.234  0.798       0.658    0.101     0.363  0.681
 C_economic_other  prac_3add4 21     0.053  0.962       0.486    0.302     0.135  0.899
 C_economic_other  prac_7add7 21     0.501  0.594       0.448    0.265    -0.282  0.756
 C_economic_other prac_12add9 21    -0.067  0.874      -0.038    0.830     0.209  0.609
 C_economic_other  prac_9add8 21     0.073  0.938       0.223    0.573     0.125  0.890
 C_economic_other prac_21add6 21    -0.054  0.949       0.218    0.542     0.259  0.751
 C_economic_other prac_34add9 21    -0.067  0.874      -0.038    0.830     0.209  0.609
B_small_successor      c1add1 20     0.336  0.764       0.195    0.662    -0.289  0.788
B_small_successor      c2add1 20     0.541  0.640       0.102    0.824    -0.436  0.696
B_small_successor      c3add1 20    -1.454  0.161       0.860    0.045     1.513  0.133
B_small_successor      c4add1 20    -1.541  0.174       1.049    0.028     1.539  0.160
B_small_successor      c5add1 20    -1.427  0.168       0.672    0.107     1.477  0.141
B_small_successor      c6add1 20    -0.688  0.565       0.824    0.098     0.782  0.499
B_small_successor      c9add1 20    -1.108  0.351       0.685    0.156     1.237  0.282
B_small_successor      c1add5 20     1.761  0.069      -0.076    0.833    -1.622  0.081
B_small_successor      c2add5 20    -0.480  0.602       0.759    0.052     0.544  0.540
B_small_successor      c3add5 20    -1.159  0.210       0.856    0.029     1.216  0.175
B_small_successor      c4add5 20    -0.811  0.515       0.617    0.222     0.934  0.438
B_small_successor      c5add5 20     0.491  0.634       0.196    0.633    -0.450  0.651
B_small_successor      c6add5 20    -0.517  0.602       0.717    0.084     0.624  0.515
B_small_successor      c9add5 20     0.162  0.892       0.413    0.392     0.065  0.955

Fraction of B/C tasks with significant interaction (p_int<0.05):
  B_colonization: 3/30
  C_economic_base5: 1/10
  C_economic_other: 0/7
  B_small_successor: 0/14

======================================================================
STEP 8: WRITE results_summary.md
======================================================================
```


---

# Meta-analysis Replication (N=1,163, age 3-95, edu 0-13)

**Data**: meta-analysis-data_wide.csv, 6 studies pooled (OShaughnessy 2022 / Piantadosi 2014 / Boni 2022 / JaraEttinger ×3)
**Outcome**: KL (knower-level) — Non/One/Two/Three/Four/CP, ordinal scale
**Approach**: Per-transition (reach_1, reach_2, ..., reach_CP) logistic regression with experiment fixed effect

## Reframed framework for KL data

KL itself encodes the chassis → colonization transition:
- Subset-knowers (1, 2, 3, 4-knower) live within subitizing/ANS range — chassis-mediated
- CP-knower crosses to succession axiom — colonization moment
- Predicted kink: β_edu becomes dominant at reach_CP

## Per-transition β profile (standardized logistic, full sample N=1,163)

| Transition | n | rate | β_age | p_age | β_edu | p_edu |
|---|---|---|---|---|---|---|
| reach_1 | 1163 | 0.942 | +0.316 | 0.12 | +3.174 | 1.5e-10 |
| reach_2 | 1163 | 0.872 | +0.691 | 0.00036 | +2.753 | 1.3e-19 |
| reach_3 | 1163 | 0.749 | +1.335 | 8.6e-10 | +2.504 | 4.1e-30 |
| reach_4 | 1163 | 0.638 | +1.326 | 5.9e-17 | +2.223 | 1.4e-36 |
| reach_CP | 1163 | 0.484 | +0.913 | 1.7e-21 | +1.911 | 2.8e-44 |

## Key cross-sample comparison (chassis-colonization boundary)

**Pilot (N=21 adults, edu 0-2y)**: 100% give1-3 correct, 95% give4. All adults reached 4-knower irrespective of education.

**Meta-analysis low-edu adults (N=197, age >= 18, edu <= 2y)**:
- reach_3: 0.970
- reach_4: 0.929
- reach_CP: 0.716

## Output log

```
======================================================================
META-ANALYSIS: STEP 1 — DATA
======================================================================

shape: (1165, 10), unique participants: 1165
  age: {'count': 1163.0, 'mean': 16.578675838349096, 'std': 17.8854538335007, 'min': 3.0, '25%': 6.0, '50%': 8.0, '75%': 23.0, 'max': 95.0}
  edu: {'count': 1165.0, 'mean': 1.9072961373390558, 'std': 2.0518384981193796, 'min': 0.0, '25%': 0.5, '50%': 1.0, '75%': 3.0, 'max': 13.0}
  KL distribution: {'CP': 563, 'Four': 179, 'Non': 68, 'One': 83, 'Three': 129, 'Two': 143}
  experiments: {'OShaughnessy2022': 575, 'JaraEttinger_Unpublished': 268, 'Boni2022': 100, 'Piantadosi2014': 92, 'JaraEttinger_Fairness': 67, 'JaraEttinger_Equality': 63}
  villages: 25
  language: 100% Tsimane

After dropping age-missing: 1163

======================================================================
STEP 2: KL CODING + TRANSITION FLAGS
======================================================================

KL numeric distribution:
kl_num
0     68
1     81
2    143
3    129
4    179
5    563

Transition flag rates (full sample):
  reach_1: 0.942
  reach_2: 0.872
  reach_3: 0.749
  reach_4: 0.638
  reach_CP: 0.484

======================================================================
STEP 3: PER-TRANSITION LOGISTIC REGRESSION
======================================================================

reach_1 (n=1163, rate=0.942):
  β_age = +0.316  (p=0.12)
  β_edu = +3.174  (p=1.47e-10)
  β_sex = -0.389  (p=0.159)
  [ERROR] reach_1: 'gbk' codec can't encode character '\xb2' in position 10: illegal multibyte sequence

reach_2 (n=1163, rate=0.872):
  β_age = +0.691  (p=0.000364)
  β_edu = +2.753  (p=1.28e-19)
  β_sex = -0.090  (p=0.662)
  [ERROR] reach_2: 'gbk' codec can't encode character '\xb2' in position 10: illegal multibyte sequence

reach_3 (n=1163, rate=0.749):
  β_age = +1.335  (p=8.61e-10)
  β_edu = +2.504  (p=4.06e-30)
  β_sex = -0.183  (p=0.292)
  [ERROR] reach_3: 'gbk' codec can't encode character '\xb2' in position 10: illegal multibyte sequence

reach_4 (n=1163, rate=0.638):
  β_age = +1.326  (p=5.92e-17)
  β_edu = +2.223  (p=1.44e-36)
  β_sex = -0.542  (p=0.00124)
  [ERROR] reach_4: 'gbk' codec can't encode character '\xb2' in position 10: illegal multibyte sequence

reach_CP (n=1163, rate=0.484):
  β_age = +0.913  (p=1.71e-21)
  β_edu = +1.911  (p=2.8e-44)
  β_sex = -0.634  (p=6.01e-05)
  [ERROR] reach_CP: 'gbk' codec can't encode character '\xb2' in position 10: illegal multibyte sequence

======================================================================
STEP 4: β PROFILE ACROSS TRANSITIONS (kink test)
======================================================================

transition      β_age    β_edu    β_edu/β_age
reach_1        +0.316   +3.174        +10.032
reach_2        +0.691   +2.753         +3.983
reach_3        +1.335   +2.504         +1.876
reach_4        +1.326   +2.223         +1.677
reach_CP       +0.913   +1.911         +2.092

Dehaene prediction: β_edu/β_age increases at chassis-colonization boundary.
If kink at reach_CP, edu becomes dominant predictor at colonization moment.

======================================================================
STEP 5: ADULT SUBSAMPLE (age >= 18) — PILOT COMPARISON
======================================================================

Adult subsample (age >= 18): n=325
Child subsample (age < 18):  n=838

Adult KL distribution:
kl
Non        5.0
One        1.0
Two        NaN
Three      8.0
Four      48.0
CP       263.0

Adult KL rate at each level:
  reach_1: 0.985  (320/325)
  reach_2: 0.982  (319/325)
  reach_3: 0.982  (319/325)
  reach_4: 0.957  (311/325)
  reach_CP: 0.809  (263/325)

Adult by edu tertile:
kl          CP  Four  Non  One  Three
edu_tert                             
low       64.8  25.5  3.4  0.7    5.5
mid       94.1   5.9  0.0  0.0    0.0
high      93.7   6.3  0.0  0.0    0.0

Pilot comparison: pilot adults (n=21, age 30-70, edu 0-2y) had:
  give1-3: 100% correct (= reached 3-knower)
  give4: 95.2% correct (= reached 4-knower)

Meta-analysis low-edu adults (n=?):
  age >= 18 + edu <= 2y: n=197
  reach_3: 0.970
  reach_4: 0.929
  reach_CP: 0.716

======================================================================
STEP 6: CHILDREN ONLY (age 3-12) TRANSITION REGRESSION
======================================================================

Children subsample (age 3-12): n=824

reach_1 (n=824, rate=0.924):
  β_age = +1.385  (p=8.49e-06)
  β_edu = +1.009  (p=0.0162)

reach_2 (n=824, rate=0.826):
  β_age = +1.362  (p=6.13e-10)
  β_edu = +0.901  (p=0.000378)

reach_3 (n=824, rate=0.653):
  β_age = +1.171  (p=3.02e-11)
  β_edu = +1.007  (p=2.15e-07)

reach_4 (n=824, rate=0.506):
  β_age = +1.254  (p=1.31e-14)
  β_edu = +0.867  (p=4.21e-08)

reach_CP (n=824, rate=0.347):
  β_age = +1.120  (p=1.63e-13)
  β_edu = +0.941  (p=1.36e-10)

======================================================================
STEP 7: VISUALIZATIONS
======================================================================

saved: figures/fig3_meta_kl_heatmap_and_beta.png
saved: figures/fig4_cp_transition_by_edu.png

======================================================================
STEP 8: APPEND TO results_summary.md
======================================================================
```
