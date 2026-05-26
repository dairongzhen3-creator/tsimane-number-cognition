# Composite GEE Analysis — Log

```
Loaded N=21 subjects, 87 cols

Long format: 735 (subject × task) observations

Composite trials:
composite
A_chassis                84
B_symbolic_addition     168
C_practical_addition    147
D_multiplication        336

Composite mean correctness:
                      sum  count      mean
composite                                 
A_chassis              83     84  0.988095
B_symbolic_addition    35    168  0.208333
C_practical_addition   40    147  0.272109
D_multiplication      132    336  0.392857

======================================================================
CHASSIS COMPOSITE — descriptive (no regression: ceiling)
======================================================================
Trials: 83/84 = 98.8% correct
Wilson 95% CI: [93.6%, 99.8%]

Per-task in chassis composite:
       sum  count      mean
task                       
give1   21     21  1.000000
give2   21     21  1.000000
give3   21     21  1.000000
give4   20     21  0.952381

======================================================================
GEE BINOMIAL LOGISTIC — 3 composites
======================================================================

--- B_symbolic_addition ---
  trials=168  subjects=21  p_correct=0.208

  GEE results:
           coef (log-odds)  robust_SE       z         p     OR  OR_lo95  OR_hi95
Intercept            -1.04      0.362  -2.872  0.004078 0.3536   0.1739   0.7188
edu_z                1.649     0.2906   5.675 1.383e-08  5.204    2.944    9.198
age_z             -0.08931     0.3525 -0.2533       0.8 0.9146   0.4583    1.825
sex                 -1.855      1.145  -1.621    0.1051 0.1564   0.0166    1.474

--- C_practical_addition ---
  trials=147  subjects=21  p_correct=0.272

  GEE results:
           coef (log-odds)  robust_SE       z         p     OR  OR_lo95  OR_hi95
Intercept          -0.5083     0.3905  -1.302    0.1931 0.6015   0.2798    1.293
edu_z               0.9826     0.2908   3.379 0.0007262  2.671    1.511    4.723
age_z             -0.07344     0.3286 -0.2235    0.8231 0.9292    0.488    1.769
sex                 -1.652      0.676  -2.444   0.01452 0.1916  0.05093   0.7209

--- D_multiplication ---
  trials=336  subjects=21  p_correct=0.393

  GEE results:
           coef (log-odds)  robust_SE      z         p     OR  OR_lo95  OR_hi95
Intercept           0.1546     0.2387 0.6477    0.5172  1.167    0.731    1.864
edu_z               0.5435     0.1223  4.446 8.766e-06  1.722    1.355    2.188
age_z              -0.2614     0.1879 -1.391    0.1641   0.77   0.5328    1.113
sex                 -1.581     0.3362 -4.702 2.576e-06 0.2058   0.1065   0.3978

======================================================================
SUMMARY
======================================================================

           composite  n_trials  n_subjects  p_correct  beta_edu  se_edu  p_edu  OR_edu  OR_edu_lo  OR_edu_hi  beta_age  p_age  beta_sex  p_sex
 B_symbolic_addition       168          21      0.208     1.649   0.291  0.000   5.204      2.944      9.198    -0.089  0.800    -1.855  0.105
C_practical_addition       147          21      0.272     0.983   0.291  0.001   2.671      1.511      4.723    -0.073  0.823    -1.652  0.015
    D_multiplication       336          21      0.393     0.543   0.122  0.000   1.722      1.355      2.188    -0.261  0.164    -1.581  0.000
```
