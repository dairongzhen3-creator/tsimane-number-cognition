"""Composite-level analysis: GEE binomial logistic for 4 task composites.

Addresses researcher-degrees-of-freedom critique by aggregating Study 1 tasks
into a priori composites and fitting one regression per composite, replacing
the 30+ task-by-task LPMs as the main analysis.

Composites (a priori, by task structure):
  A_chassis:             give1, give2, give3, give4 (4 tasks)
  B_symbolic_addition:   math_*add* (8 tasks)
  C_practical_addition:  prac_*add* (7 tasks)
  D_multiplication:      math_*x* + prac_*x* pooled (16 tasks)

Model:
  correct_ij ~ education_z_i + age_z_i + sex_i, GEE binomial logistic,
  exchangeable working correlation, cluster-robust (sandwich) SE by subject.

Why GEE not mixed-effects logistic:
  N=21 with random subject intercept is at the edge of mixed logistic
  convergence; statsmodels has only Bayesian implementation. GEE with
  cluster-robust SE is the standard cog-sci alternative for small-N
  multi-task data, yielding population-averaged β with conservative SE.

Chassis composite is at ceiling; report descriptive proportion + Wilson 95% CI
rather than regression (no within-subject variance to fit).
"""
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.genmod.generalized_estimating_equations import GEE
from statsmodels.genmod.cov_struct import Exchangeable
from statsmodels.genmod.families import Binomial

D = Path("D:/研究数据/Tsimane_cognition")
LOG = []
def log(s=""):
    print(s); LOG.append(str(s))

# ============================================================
# 1. Load + compute correctness flags
# ============================================================
df = pd.read_csv(D / "data_practical-math_2019.csv")
log(f"Loaded N={len(df)} subjects, {df.shape[1]} cols")

def expected(name):
    n = name.lower()
    if n.startswith('give') and n[4:].isdigit():
        return int(n[4:])
    if (n.startswith('math_') or n.startswith('prac_')) and 'x' in n[5:]:
        rest = n[5:]
        if rest[0].isdigit():
            parts = rest.split('x')
            if len(parts) == 2 and all(p.isdigit() for p in parts):
                return int(parts[0]) * int(parts[1])
    if (n.startswith('math_') or n.startswith('prac_')) and 'add' in n[5:]:
        rest = n[5:]
        parts = rest.split('add')
        if len(parts) == 2 and all(p.isdigit() for p in parts):
            return int(parts[0]) + int(parts[1])
    return None

COMPOSITES = {
    'A_chassis': ['give1','give2','give3','give4'],
    'B_symbolic_addition': ['math_1add2','math_3add4','math_7add7','math_12add9',
                            'math_9add8','math_13add5','math_21add6','math_34add9'],
    'C_practical_addition': ['prac_1add2','prac_3add4','prac_7add7','prac_12add9',
                             'prac_9add8','prac_21add6','prac_34add9'],
    'D_multiplication': ['math_2x5','math_3x5','math_4x5','math_5x5',
                         'math_2x10','math_3x10','math_4x10','math_5x10',
                         'prac_2x5','prac_3x5','prac_4x5','prac_5x5',
                         'prac_2x10','prac_3x10','prac_4x10','prac_5x10'],
}

df['_sex'] = (df['sex'] == 'f').astype(float)
df['_edu_z'] = (df['education'] - df['education'].mean()) / df['education'].std()
df['_age_z'] = (df['age'] - df['age'].mean()) / df['age'].std()

rows = []
for comp, tasks in COMPOSITES.items():
    for task in tasks:
        if task not in df.columns:
            log(f"  WARNING: task {task} not in data — skipped")
            continue
        e = expected(task)
        for i, r in df.iterrows():
            v = r[task]
            if pd.isna(v):
                continue
            correct = int(v == e)
            rows.append({
                'subject': i, 'composite': comp, 'task': task,
                'correct': correct,
                'edu_z': r['_edu_z'],
                'age_z': r['_age_z'],
                'sex': r['_sex'],
            })

long_df = pd.DataFrame(rows)
log(f"\nLong format: {len(long_df):,} (subject × task) observations")
log("\nComposite trials:")
log(long_df.groupby('composite').size().to_string())
log("\nComposite mean correctness:")
log(long_df.groupby('composite')['correct'].agg(['sum','count','mean']).to_string())

# ============================================================
# 2. Chassis composite: descriptive (Wilson 95% CI)
# ============================================================
log("\n" + "="*70); log("CHASSIS COMPOSITE — descriptive (no regression: ceiling)"); log("="*70)
ch = long_df[long_df['composite'] == 'A_chassis']
n_total = len(ch); n_correct = int(ch['correct'].sum())
p_hat = n_correct / n_total
z = 1.96
denom = 1 + z**2 / n_total
center = (p_hat + z**2/(2*n_total)) / denom
half = z * np.sqrt(p_hat*(1-p_hat)/n_total + z**2/(4*n_total**2)) / denom
ci_lo, ci_hi = (center - half) * 100, (center + half) * 100
log(f"Trials: {n_correct}/{n_total} = {p_hat*100:.1f}% correct")
log(f"Wilson 95% CI: [{ci_lo:.1f}%, {ci_hi:.1f}%]")
log("\nPer-task in chassis composite:")
log(ch.groupby('task')['correct'].agg(['sum','count','mean']).to_string())

# ============================================================
# 3. GEE for 3 non-chassis composites
# ============================================================
log("\n" + "="*70); log("GEE BINOMIAL LOGISTIC — 3 composites"); log("="*70)

results = []
for comp in ['B_symbolic_addition', 'C_practical_addition', 'D_multiplication']:
    sub = long_df[long_df['composite'] == comp].copy()
    n_trials = len(sub)
    n_subj = sub['subject'].nunique()
    p_correct = sub['correct'].mean()
    log(f"\n--- {comp} ---")
    log(f"  trials={n_trials}  subjects={n_subj}  p_correct={p_correct:.3f}")

    try:
        mdl = GEE.from_formula(
            "correct ~ edu_z + age_z + sex",
            groups="subject",
            data=sub,
            family=Binomial(),
            cov_struct=Exchangeable(),
        ).fit()
        ci = mdl.conf_int()
        tbl = pd.DataFrame({
            'coef (log-odds)': mdl.params,
            'robust_SE': mdl.bse,
            'z': mdl.tvalues,
            'p': mdl.pvalues,
            'OR': np.exp(mdl.params),
            'OR_lo95': np.exp(ci[0]),
            'OR_hi95': np.exp(ci[1]),
        })
        log("\n  GEE results:")
        log(tbl.to_string(float_format=lambda x: f"{x:.4g}"))
        results.append({
            'composite': comp,
            'n_trials': n_trials, 'n_subjects': n_subj, 'p_correct': p_correct,
            'beta_edu': float(mdl.params['edu_z']),
            'se_edu':   float(mdl.bse['edu_z']),
            'p_edu':    float(mdl.pvalues['edu_z']),
            'OR_edu':   float(np.exp(mdl.params['edu_z'])),
            'OR_edu_lo':float(np.exp(ci[0]['edu_z'])),
            'OR_edu_hi':float(np.exp(ci[1]['edu_z'])),
            'beta_age': float(mdl.params['age_z']),
            'p_age':    float(mdl.pvalues['age_z']),
            'beta_sex': float(mdl.params['sex']),
            'p_sex':    float(mdl.pvalues['sex']),
        })
    except Exception as e:
        log(f"  [GEE failed] {e}")

# ============================================================
# 4. Summary
# ============================================================
log("\n" + "="*70); log("SUMMARY"); log("="*70)
res_df = pd.DataFrame(results)
log(f"\n{res_df.to_string(index=False, float_format=lambda x: f'{x:.3f}')}")
res_df.to_csv(D / "composite_gee_results.csv", index=False)

# ============================================================
# 5. Save log
# ============================================================
with open(D / "composite_analysis_log.md", 'w', encoding='utf-8') as f:
    f.write("# Composite GEE Analysis — Log\n\n```\n")
    for line in LOG:
        f.write(line + "\n")
    f.write("```\n")
log(f"\nsaved: composite_gee_results.csv, composite_analysis_log.md")
log("\n" + "="*70 + "\nDONE.\n" + "="*70)
