"""Tsimane cognitive data analysis: Dehaene neuronal recycling hypothesis
Chassis layer (evolved ANS) vs Colonization layer (educated exact arithmetic)
N=21 Tsimane, O'Shaughnessy et al. 2023 PNAS
"""
import os
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import statsmodels.api as sm
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

D = Path("D:/研究数据/Tsimane_cognition")
FIG = D / "figures"; FIG.mkdir(exist_ok=True)

LOG = []
def log(s=""):
    print(s); LOG.append(str(s))

# ============================================================
# STEP 1: Load + describe
# ============================================================
log("="*70); log("STEP 1: DATA EXPLORATION"); log("="*70)
df = pd.read_csv(D/"data_practical-math_2019.csv")
log(f"\nshape: {df.shape}")
log(f"  21 subjects x 87 columns")
log(f"\ncovariates: education (0-{df['education'].max()} years), "
    f"age ({df['age'].min()}-{df['age'].max()}), "
    f"sex ({df['sex'].value_counts().to_dict()}), "
    f"sells ({df['sells'].value_counts().to_dict()})")
log(f"\nsum_give max=8 distribution:")
log(df['sum_give'].value_counts().sort_index().to_string())

# ============================================================
# STEP 2: Compute correctness flags (response == expected)
# ============================================================
log(""); log("="*70); log("STEP 2: CORRECTNESS FLAGS + GROUP ASSIGNMENT"); log("="*70)

# expected values
def expected(name):
    n = name.lower()
    # give-N
    if n.startswith('give') and n[4:].isdigit():
        return int(n[4:])
    # math/prac multiplication: math_AxB → A*B
    if (n.startswith('math_') or n.startswith('prac_')) and 'x' in n[5:]:
        rest = n[5:]
        if rest[0].isdigit():
            parts = rest.split('x')
            if len(parts) == 2 and all(p.isdigit() for p in parts):
                return int(parts[0]) * int(parts[1])
    # math/prac addition: math_AaddB → A+B
    if (n.startswith('math_') or n.startswith('prac_')) and 'add' in n[5:]:
        rest = n[5:]
        parts = rest.split('add')
        if len(parts) == 2 and all(p.isdigit() for p in parts):
            return int(parts[0]) + int(parts[1])
    # successor c.NaddM → N+M
    if n.startswith('c') and 'add' in n:
        rest = n[1:]
        parts = rest.split('add')
        if len(parts) == 2 and all(p.isdigit() for p in parts):
            return int(parts[0]) + int(parts[1])
    return None

# Identify task columns + compute correctness
TASK_COLS = []
for c in df.columns:
    e = expected(c)
    if e is not None:
        flag = f"{c}_correct"
        df[flag] = (df[c] == e).astype('Int64')  # nullable int
        # set NaN where original is NaN
        df.loc[df[c].isna(), flag] = pd.NA
        TASK_COLS.append((c, flag, e))
log(f"\nIdentified {len(TASK_COLS)} task columns with computable expected values")

# Group classification per Dehaene framework + 老戴 spec
def classify(name):
    n = name.lower()
    if n in ['give1','give2','give3','give4']: return 'A_chassis'
    if n in ['give5','give6','give7','give8']: return 'B_colonization'
    if n.startswith('math_'): return 'B_colonization'
    if n.startswith('c') and 'add' in n:
        rest = n[1:].split('add')[0]
        if rest.isdigit() and int(rest) >= 10:
            return 'B_colonization'
        return 'B_small_successor'  # c1-c9 add* — borderline
    if n.startswith('prac_'):
        # economic 'C' if base-5 in name (5/10/15/20/25 patterns or ends with 5/10)
        if 'x5' in n or 'x10' in n or 'add5' in n:
            return 'C_economic_base5'
        return 'C_economic_other'
    return 'unclassified'

# count30 special: continuous outcome (max count reached); high count = colonization
# (reaching 30 requires exact verbal counting, a colonization-layer skill)

# Also include count30 as a B-group continuous outcome
TASK_COLS.append(('count30', 'count30', None))  # already continuous integer 5-30

# tabulate
group_assign = {}
for orig, flag, _ in TASK_COLS:
    grp = classify(orig)
    group_assign.setdefault(grp, []).append((orig, flag))

for grp, items in group_assign.items():
    log(f"\n  {grp} (n_tasks={len(items)}): {[x[0] for x in items]}")

# ============================================================
# STEP 3: Per-task regression — task_correct ~ education + age + sex
# ============================================================
log(""); log("="*70); log("STEP 3: PER-TASK REGRESSION (β_education, control age + sex)"); log("="*70)

EDU = 'education'; AGE = 'age'; SEX = 'sex'; SELLS = 'sells'

# Encode sex M=0, F=1; sells yes=1 no=0
df['_sex_enc'] = (df[SEX] == 'f').astype(float)
df['_sells_enc'] = (df[SELLS] == 'yes').astype(float)
# Standardize covariates
for c in [EDU, AGE]:
    df[f'_{c}_z'] = (df[c] - df[c].mean()) / df[c].std()

def run_reg(outcome_col, predictor='_education_z', covariates=('_age_z','_sex_enc')):
    """Linear probability model (OLS on binary or continuous). Returns dict or None."""
    cols = [outcome_col, predictor] + list(covariates)
    sub = df[cols].dropna()
    if len(sub) < 8: return None
    y = sub[outcome_col].astype(float)
    if y.nunique() < 2: return None  # no variance
    X = sub[[predictor] + list(covariates)].astype(float)
    X = sm.add_constant(X, has_constant='add')
    try:
        m = sm.OLS(y, X).fit()
        # Standardize β: β_std = β_unstd * (sd_predictor / sd_outcome)
        # Since predictor is already z-scored (sd=1), and y may not be:
        sd_y = y.std() if y.std() > 0 else 1.0
        beta_std = float(m.params[predictor]) / sd_y
        return {
            'n': len(sub),
            'beta_std': beta_std,
            'beta_raw': float(m.params[predictor]),
            'se': float(m.bse[predictor]),
            'p': float(m.pvalues[predictor]),
            'r2': float(m.rsquared),
            'mean_y': float(y.mean()),
            'sd_y': float(sd_y),
        }
    except Exception:
        return None

results = []
for grp, items in group_assign.items():
    for orig, flag in items:
        r = run_reg(flag)
        if r:
            results.append({'group': grp, 'task': orig, 'outcome_col': flag, **r})

res_df = pd.DataFrame(results)
res_df.to_csv(D/"regression_results.csv", index=False)
log(f"\n{len(res_df)} tasks with valid regression. Group counts:")
log(res_df['group'].value_counts().to_string())

log(f"\nFull table (sorted by group):")
log(res_df.sort_values(['group','task'])[
    ['group','task','n','mean_y','beta_std','se','p','r2']
].to_string(index=False, float_format=lambda x: f"{x:.3f}"))

# ============================================================
# STEP 4: Group-level β comparison
# ============================================================
log(""); log("="*70); log("STEP 4: GROUP-LEVEL β COMPARISON"); log("="*70)

for grp in res_df['group'].unique():
    s = res_df[res_df['group']==grp]['beta_std'].abs()
    log(f"\n  {grp}: n_tasks={len(s)}, |β_std| median={s.median():.3f}, mean={s.mean():.3f}, max={s.max():.3f}")

# Wilcoxon: |β_A| < |β_B| (one-tailed)
def mw_test(g1, g2, label):
    a = res_df[res_df['group']==g1]['beta_std'].abs().values
    b = res_df[res_df['group']==g2]['beta_std'].abs().values
    if len(a) >= 3 and len(b) >= 3:
        u, p = stats.mannwhitneyu(a, b, alternative='less')
        log(f"\nMann-Whitney  |β|_{g1} < |β|_{g2}: U={u:.1f}, p={p:.4f}  (one-tailed)")
        log(f"  median |β|_{g1}={np.median(a):.3f}, median |β|_{g2}={np.median(b):.3f}")
        log(f"  N_{g1}={len(a)}, N_{g2}={len(b)}")
        return u, p
    log(f"\nMW test {label}: skip (insufficient n)")
    return None, None

mw_test('A_chassis', 'B_colonization', 'A vs B')
mw_test('A_chassis', 'C_economic_base5', 'A vs C')
mw_test('A_chassis', 'C_economic_other', 'A vs C-other')

# Boxplot
fig, ax = plt.subplots(figsize=(9, 5.5))
order = ['A_chassis','B_small_successor','B_colonization',
         'C_economic_base5','C_economic_other']
data_box = []; labels = []
for grp in order:
    s = res_df[res_df['group']==grp]['beta_std'].abs().tolist()
    if s:
        data_box.append(s)
        nl = "\n"
        labels.append(grp.replace('_', nl) + nl + f"(n={len(s)})")
bp = ax.boxplot(data_box, labels=labels, patch_artist=True)
colors = ['#2E86AB','#A8DADC','#E63946','#F4A261','#999999'][:len(data_box)]
for patch, c in zip(bp['boxes'], colors):
    patch.set_facecolor(c); patch.set_alpha(0.6)
# overlay individual points
for i, dat in enumerate(data_box, 1):
    x = np.random.normal(i, 0.04, len(dat))
    ax.scatter(x, dat, color='black', s=12, alpha=0.5, zorder=3)
ax.set_ylabel("|β_education| (standardized)")
ax.set_title(f"Education effect by task group (Tsimane N=21)\nDehaene chassis vs colonization layer")
ax.grid(alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig(FIG/"fig1_group_beta_boxplot.png", dpi=300, bbox_inches='tight')
plt.close()
log(f"\nsaved: figures/fig1_group_beta_boxplot.png")

# ============================================================
# STEP 5: Recruitment boundary plot (β vs cognitive complexity rank)
# ============================================================
log(""); log("="*70); log("STEP 5: RECRUITMENT BOUNDARY PLOT"); log("="*70)

def complexity_rank(name):
    n = name.lower()
    if n in ['give1','give2','give3','give4']: return (1, 'subitize')
    if n in ['give5','give6']: return (2, 'small Give-N')
    if n in ['give7','give8']: return (3, 'large Give-N')
    if n == 'count30': return (4, 'rote count')
    if n.startswith('c') and 'add1' in n:
        v = int(n[1:].split('add')[0])
        if v <= 5: return (5, 'small +1 successor')
        if v <= 10: return (6, 'mid +1 successor')
        return (7, 'large +1 successor')
    if n.startswith('c') and 'add5' in n:
        v = int(n[1:].split('add')[0])
        if v <= 5: return (5.5, 'small +5 successor')
        if v <= 10: return (6.5, 'mid +5 successor')
        return (7.5, 'large +5 successor')
    if n.startswith('math_') and 'add' in n:
        # small addition: result < 20; large: >= 20
        e = expected(name) or 0
        if e < 20: return (8, 'small math add')
        return (9, 'large math add')
    if n.startswith('math_') and 'x' in n[5:]:
        e = expected(name) or 0
        if e < 20: return (10, 'small math mult')
        return (11, 'large math mult')
    if n.startswith('prac_') and 'add' in n:
        e = expected(name) or 0
        if e < 20: return (8, 'small prac add')
        return (9, 'large prac add')
    if n.startswith('prac_') and 'x' in n[5:]:
        e = expected(name) or 0
        if e < 20: return (10, 'small prac mult')
        return (11, 'large prac mult')
    return (12, 'other')

res_df['rank'], res_df['rank_label'] = zip(*res_df['task'].apply(complexity_rank))
res_sorted = res_df.sort_values(['rank','task']).reset_index(drop=True)

fig, ax = plt.subplots(figsize=(15, 6.5))
color_map = {'A_chassis':'#2E86AB','B_small_successor':'#A8DADC',
             'B_colonization':'#E63946',
             'C_economic_base5':'#F4A261','C_economic_other':'#999999'}
for i, r in res_sorted.iterrows():
    c = color_map.get(r['group'], '#666')
    ax.errorbar(i, r['beta_std'], yerr=1.96*r['se']/(r['sd_y']),
                fmt='o', color=c, markersize=7, ecolor=c, capsize=2, alpha=0.8)
ax.axhline(0, color='k', lw=0.5, ls='-')
ax.axhline(0.5, color='grey', lw=0.4, ls=':', alpha=0.5)
ax.set_xticks(range(len(res_sorted)))
ax.set_xticklabels(res_sorted['task'], rotation=80, fontsize=7)
ax.set_ylabel("β_education standardized (±95% CI)")
ax.set_title(f"Recruitment boundary: education effect on cognitive tasks (Tsimane N=21)\n"
             f"Tasks ordered by a priori cognitive complexity (subitize → arithmetic)")
legend_elements = [Patch(facecolor=v, label=k) for k,v in color_map.items()
                   if k in res_sorted['group'].values]
ax.legend(handles=legend_elements, loc='upper left', fontsize=8)
ax.grid(alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig(FIG/"fig2_recruitment_boundary.png", dpi=300, bbox_inches='tight')
plt.close()
log(f"saved: figures/fig2_recruitment_boundary.png")

# Group-mean β by complexity rank
log(f"\nGroup-mean |β_std| by complexity rank (cumulative across tasks within rank):")
for rank in sorted(res_df['rank'].unique()):
    sub = res_df[res_df['rank']==rank]
    log(f"  rank {rank} ({sub['rank_label'].iloc[0]}): n={len(sub)}, "
        f"mean |β|={sub['beta_std'].abs().mean():.3f}")

# ============================================================
# STEP 6: Age effect (controlling education + sex)
# ============================================================
log(""); log("="*70); log("STEP 6: AGE EFFECT (control education + sex)"); log("="*70)

age_results = []
for r in results:
    a = run_reg(r['outcome_col'], predictor='_age_z',
                covariates=('_education_z','_sex_enc'))
    if a:
        age_results.append({'group': r['group'], 'task': r['task'],
                            'beta_age_std': a['beta_std'],
                            'p_age': a['p'], 'n': a['n']})
age_df = pd.DataFrame(age_results)
age_df.to_csv(D/"age_effect_results.csv", index=False)
log(f"\nβ_age (controlling for education + sex) by group:")
for grp in age_df['group'].unique():
    s = age_df[age_df['group']==grp]['beta_age_std']
    log(f"  {grp}: n={len(s)}, median β_age={s.median():.3f}, mean={s.mean():.3f}")

# ============================================================
# STEP 7: Sells × education interaction (B and C tasks)
# ============================================================
log(""); log("="*70); log("STEP 7: SELLS × EDUCATION INTERACTION (B/C tasks)"); log("="*70)

df['_edu_x_sells'] = df['_education_z'] * df['_sells_enc']
sells_results = []
for r in results:
    if not r['group'].startswith(('B_','C_')):
        continue
    cols = [r['outcome_col'], '_education_z', '_sells_enc',
            '_edu_x_sells', '_age_z', '_sex_enc']
    sub = df[cols].dropna()
    if len(sub) < 12 or sub[r['outcome_col']].nunique() < 2:
        continue
    y = sub[r['outcome_col']].astype(float)
    X = sm.add_constant(sub[cols[1:]].astype(float))
    try:
        m = sm.OLS(y, X).fit()
        sells_results.append({
            'group': r['group'], 'task': r['task'], 'n': len(sub),
            'beta_edu': float(m.params['_education_z']),
            'p_edu': float(m.pvalues['_education_z']),
            'beta_sells': float(m.params['_sells_enc']),
            'p_sells': float(m.pvalues['_sells_enc']),
            'beta_int': float(m.params['_edu_x_sells']),
            'p_int': float(m.pvalues['_edu_x_sells']),
        })
    except Exception:
        continue
si_df = pd.DataFrame(sells_results)
si_df.to_csv(D/"sells_interaction_results.csv", index=False)
log(f"\nSells × education interaction (n={len(si_df)} tasks):")
log(si_df.to_string(index=False, float_format=lambda x: f"{x:.3f}"))

# Aggregate: group-mean p_int < 0.05 fraction
log(f"\nFraction of B/C tasks with significant interaction (p_int<0.05):")
for grp in si_df['group'].unique():
    sub = si_df[si_df['group']==grp]
    log(f"  {grp}: {(sub['p_int']<0.05).sum()}/{len(sub)}")

# ============================================================
# STEP 8: results_summary.md
# ============================================================
log(""); log("="*70); log("STEP 8: WRITE results_summary.md"); log("="*70)

# Headline numbers
abs_betas = res_df.groupby('group')['beta_std'].apply(lambda s: s.abs())
summary_md = f"""# Tsimané Cognitive Data Analysis — Chassis vs Colonization Layer

**Data**: O'Shaughnessy et al. 2023 PNAS, N=21 Tsimané subjects, 2019 practical-math battery
**Hypothesis** (Dehaene & Cohen 2007 *Neuron*): Cognitive abilities split into a chassis layer (evolved approximate number system, IPS-based, education-invariant) and a colonization layer (educated exact arithmetic, IPS→PFC recycled, education-driven).
**Analysis date**: 2026-05-10

## Headline result

Per-task linear-probability-model regression of correctness ~ education + age + sex:

| Group | n_tasks | median \\|β_education\\| | mean \\|β_education\\| |
|---|---|---|---|"""
for grp in ['A_chassis','B_small_successor','B_colonization',
            'C_economic_base5','C_economic_other']:
    sub = res_df[res_df['group']==grp]
    if len(sub) > 0:
        summary_md += f"\n| {grp} | {len(sub)} | {sub['beta_std'].abs().median():.3f} | {sub['beta_std'].abs().mean():.3f} |"

summary_md += f"""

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
"""
for line in LOG:
    summary_md += line + "\n"
summary_md += "```\n"

(D/"results_summary.md").write_text(summary_md, encoding='utf-8')
log(f"\nsaved: results_summary.md")

log(""); log("="*70); log("DONE."); log("="*70)
