"""v3 sensitivity analyses for paper revision.

Outputs (printed to stdout + written to analysis_v3_log.md):

CHANGE 4 (LOSO + experiment FE range):
  - Drop one study at a time, refit reach_CP logistic, report beta_edu range
  - Drop O'Shaughnessy 2023 (n=575) specifically, point estimate + 95% CI
  - Report range (absolute value max - min) of the 6 experiment fixed-effect
    coefficients in the full-sample model

CHANGE 5 (Study 2 robustness for 65% low-edu CP rate):
  - Bootstrap 95% CI for CP-knower rate in low-education adults
    (age >= 18, edu <= 0.5 yr; B=2000 participant-level)
  - Restricted to ages 18-59 (excludes possible cohort effect)
  - Market-exposure stratification: variable not present in meta dataset
    (columns: village, experiment, test.date, distance, age, sex, edu,
     language, participant, kl). Report 'no proxy available' explicitly.
"""
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
import warnings
warnings.filterwarnings('ignore')

D = Path("D:/研究数据/Tsimane_cognition")
LOG = []
def log(s=""):
    print(s); LOG.append(str(s))

SEED = 42
rng = np.random.default_rng(SEED)

# Load and prep (mirrors analysis_meta.py)
m = pd.read_csv(D / "meta-analysis-data_wide.csv")
m['age'] = pd.to_numeric(m['age'], errors='coerce')
m['edu'] = pd.to_numeric(m['edu'], errors='coerce')
m = m.dropna(subset=['age']).copy()

KL_NUM = {'Non': 0, 'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'CP': 5}
m['kl_num'] = m['kl'].map(KL_NUM)
m['reach_CP'] = (m['kl_num'] >= 5).astype(int)
m['_sex'] = (m['sex'] == 'f').astype(float)
m['_age_z'] = (m['age'] - m['age'].mean()) / m['age'].std()
m['_edu_z'] = (m['edu'] - m['edu'].mean()) / m['edu'].std()

log("="*72)
log("CHANGE 4: LOSO sensitivity for reach_CP, full-sample logistic")
log("="*72)
log(f"\nN={len(m)} participants, 6 studies:")
for exp, n in m['experiment'].value_counts().items():
    log(f"  {exp}: n={n}")

# Full-sample fit (baseline; mirrors paper Table 2 reach_CP row)
log("\n--- FULL-SAMPLE BASELINE (reach_CP) ---")
mdl_full = smf.logit(
    "reach_CP ~ _age_z + _edu_z + _sex + C(experiment)",
    data=m
).fit(disp=False, maxiter=200)
b_full = float(mdl_full.params['_edu_z'])
ci_full = mdl_full.conf_int().loc['_edu_z']
log(f"beta_edu = {b_full:+.3f} (95% CI [{ci_full[0]:+.3f}, {ci_full[1]:+.3f}])")

# Experiment FE coefficient range
fe_params = {k: float(v) for k, v in mdl_full.params.items() if k.startswith('C(experiment)')}
log(f"\nExperiment fixed effects (logit scale, reference category dropped):")
fe_abs = []
for k, v in fe_params.items():
    log(f"  {k}: {v:+.3f}")
    fe_abs.append(abs(v))
fe_min, fe_max = min(fe_abs), max(fe_abs)
fe_span_signed_low = min(fe_params.values())
fe_span_signed_high = max(fe_params.values())
log(f"\nFE absolute values range: {fe_min:.3f} to {fe_max:.3f}")
log(f"FE signed range: {fe_span_signed_low:+.3f} to {fe_span_signed_high:+.3f}")

# LOSO loop
log("\n--- LOSO (drop one experiment at a time) ---")
studies = list(m['experiment'].unique())
loso = []
for drop in studies:
    sub = m[m['experiment'] != drop].copy()
    sub['_age_z'] = (sub['age'] - sub['age'].mean()) / sub['age'].std()
    sub['_edu_z'] = (sub['edu'] - sub['edu'].mean()) / sub['edu'].std()
    try:
        mdl = smf.logit(
            "reach_CP ~ _age_z + _edu_z + _sex + C(experiment)",
            data=sub
        ).fit(disp=False, maxiter=200)
    except Exception:
        # If singular (only 1 experiment left etc.), refit without FE
        mdl = smf.logit("reach_CP ~ _age_z + _edu_z + _sex", data=sub).fit(disp=False, maxiter=200)
    b = float(mdl.params['_edu_z'])
    ci = mdl.conf_int().loc['_edu_z']
    pct = (b - b_full) / b_full * 100
    loso.append({'dropped': drop, 'n_kept': len(sub),
                 'beta_edu': b, 'ci_low': float(ci[0]), 'ci_high': float(ci[1]),
                 'pct_from_full': pct})
    log(f"drop {drop:<28} (n_kept={len(sub):4}) beta_edu={b:+.3f} "
        f"[{ci[0]:+.3f}, {ci[1]:+.3f}]  ({pct:+.1f}% from full)")

beta_low = min(r['beta_edu'] for r in loso)
beta_high = max(r['beta_edu'] for r in loso)
log(f"\nLOSO beta_edu range: {beta_low:+.3f} to {beta_high:+.3f}")

osh = next(r for r in loso if r['dropped'] == 'OShaughnessy2022')
osh_pct = abs(osh['pct_from_full'])
log(f"\nDrop OShaughnessy2022 (largest, n=575):")
log(f"  beta_edu = {osh['beta_edu']:+.3f} (95% CI [{osh['ci_low']:+.3f}, {osh['ci_high']:+.3f}])")
log(f"  within {osh_pct:.1f}% of full-sample estimate ({b_full:+.3f})")

# CHANGE 5
log("\n" + "="*72)
log("CHANGE 5: bootstrap CI + age 18-59 subset for low-edu adult CP rate")
log("="*72)

# Low-education adults: lowest tertile in the adult subsample.
# In analysis_meta.py STEP 5, tertile cutoffs gave 'low' = edu 0 - 0.5y;
# CP rate 64.8% in that bin. Reproduce.
adult = m[m['age'] >= 18].copy()
adult['edu_tert'] = pd.qcut(adult['edu'], 3, labels=['low','mid','high'], duplicates='drop')
low_edu = adult[adult['edu_tert'] == 'low'].copy()
log(f"\nLow-edu tertile cutoff (adult, age>=18): edu range = {low_edu['edu'].min()} to {low_edu['edu'].max()} yr")
log(f"Low-edu adults: n={len(low_edu)}, CP rate = {low_edu['reach_CP'].mean():.4f} "
    f"({low_edu['reach_CP'].sum()}/{len(low_edu)})")

# Bootstrap CI: participant-level resample
B = 2000
cp_boot = []
for _ in range(B):
    idx = rng.integers(0, len(low_edu), size=len(low_edu))
    cp_boot.append(low_edu['reach_CP'].iloc[idx].mean())
cp_boot = np.array(cp_boot)
ci_lo, ci_hi = np.percentile(cp_boot, [2.5, 97.5])
log(f"\nBootstrap 95% CI (B={B}, participant-level): [{ci_lo:.3f}, {ci_hi:.3f}]")
log(f"  i.e., {ci_lo*100:.1f}% to {ci_hi*100:.1f}%")

# Age 18-59 subset
adult_18_59 = m[(m['age'] >= 18) & (m['age'] <= 59)].copy()
adult_18_59['edu_tert'] = pd.qcut(adult_18_59['edu'], 3, labels=['low','mid','high'], duplicates='drop')
low_edu_18_59 = adult_18_59[adult_18_59['edu_tert'] == 'low'].copy()
log(f"\nAge 18-59 low-edu adults (edu range {low_edu_18_59['edu'].min()} to {low_edu_18_59['edu'].max()}y):")
log(f"  n = {len(low_edu_18_59)}, CP rate = {low_edu_18_59['reach_CP'].mean():.4f} "
    f"({low_edu_18_59['reach_CP'].sum()}/{len(low_edu_18_59)})")

# Bootstrap age 18-59 too
cp_boot_18_59 = []
for _ in range(B):
    idx = rng.integers(0, len(low_edu_18_59), size=len(low_edu_18_59))
    cp_boot_18_59.append(low_edu_18_59['reach_CP'].iloc[idx].mean())
cp_boot_18_59 = np.array(cp_boot_18_59)
ci_lo2, ci_hi2 = np.percentile(cp_boot_18_59, [2.5, 97.5])
log(f"  Bootstrap 95% CI: [{ci_lo2:.3f}, {ci_hi2:.3f}]")

# Market exposure variable check
log(f"\nMarket-exposure variable check:")
log(f"  Meta dataset columns: {list(m.columns)}")
log(f"  No sales/market/commerce variable present in Study 2.")
log(f"  -> Use fallback wording: hypothesis for future panel studies.")

log("\n" + "="*72)
log("PAPER FILL VALUES (for paper_draft_v3.md)")
log("="*72)
log(f"\nCHANGE 4 paragraph fills:")
log(f"  beta_edu LOSO range: {beta_low:+.3f} to {beta_high:+.3f}")
log(f"  Drop OShaughnessy 2023: beta_edu = {osh['beta_edu']:+.3f} (95% CI [{osh['ci_low']:+.3f}, {osh['ci_high']:+.3f}])")
log(f"  ... within {osh_pct:.1f}% of full-sample beta_edu = {b_full:+.3f}")
log(f"  Six experiment FE coefficients spanned (signed): {fe_span_signed_low:+.3f} to {fe_span_signed_high:+.3f}")
log(f"  Largest absolute FE: {fe_max:.3f}")

log(f"\nCHANGE 5 paragraph fills:")
log(f"  Low-edu adult CP rate: {low_edu['reach_CP'].mean()*100:.1f}% (n={len(low_edu)})")
log(f"  Bootstrap 95% CI: [{ci_lo*100:.1f}%, {ci_hi*100:.1f}%]")
log(f"  Age 18-59 low-edu n = {len(low_edu_18_59)}, CP rate = {low_edu_18_59['reach_CP'].mean()*100:.1f}%")
log(f"  Age 18-59 95% CI: [{ci_lo2*100:.1f}%, {ci_hi2*100:.1f}%]")
log(f"  Market-exposure: no proxy in Study 2 -> fallback wording")

# Write log file
with open(D / "analysis_v3_log.md", "w", encoding="utf-8") as f:
    f.write("# analysis_v3_sensitivity.py log\n\n```\n")
    for line in LOG:
        f.write(line + "\n")
    f.write("```\n")
log(f"\nWrote {D / 'analysis_v3_log.md'}")
