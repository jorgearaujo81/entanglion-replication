"""Reproduces the descriptive and inferential results from scores.csv.
Usage: python3 analysis.py   (needs numpy, pandas, scipy)
Bootstrap: seed 20261202, 10000 resamples, groups resampled independently.
"""
import numpy as np, pandas as pd
from scipy.stats import mannwhitneyu

df = pd.read_csv('scores.csv')
rng = np.random.default_rng(20261202)
CONCEPTS = ['qubit', 'superposition', 'entanglement', 'gates', 'circuits']

def cohen_d(a, b):
    sp = np.sqrt(((len(a)-1)*a.var(ddof=1) + (len(b)-1)*b.var(ddof=1)) / (len(a)+len(b)-2))
    return (b.mean() - a.mean()) / sp

def rank_biserial(a, b):
    u, _ = mannwhitneyu(b, a, alternative='two-sided')
    return 2*u/(len(a)*len(b)) - 1

def bootstrap(a, b, reps=10000):
    diffs, ds = [], []
    for _ in range(reps):
        x = rng.choice(a, len(a)); y = rng.choice(b, len(b))
        diffs.append(y.mean() - x.mean())
        s = np.sqrt(((len(x)-1)*x.var(ddof=1) + (len(y)-1)*y.var(ddof=1)) / (len(x)+len(y)-2))
        ds.append((y.mean()-x.mean())/s if s > 0 else np.nan)
    f = lambda v: np.nanpercentile(v, [2.5, 97.5]).round(2).tolist()
    return f(diffs), f(ds)

def analyse(d, label):
    print(f'\n== {label} ==')
    for g in ['A', 'B', 'All']:
        s = d if g == 'All' else d[d['class'] == g]
        a = s[s.phase == 'pre'].total.to_numpy(float); b = s[s.phase == 'post'].total.to_numpy(float)
        _, p = mannwhitneyu(b, a, alternative='two-sided')
        ci_d, ci_cd = bootstrap(a, b)
        print(f'{g:>3} n={len(a)}/{len(b)} pre {a.mean():.2f} ({a.std(ddof=1):.2f}) post {b.mean():.2f} ({b.std(ddof=1):.2f}) '
              f'delta {b.mean()-a.mean():.2f} CI {ci_d} d {cohen_d(a,b):.2f} CI {ci_cd} p {p:.2g} r_rb {rank_biserial(a,b):.2f}')

analyse(df, 'Main analysis')
analyse(df[df.ai_flagged_sensitivity == 0], 'Sensitivity (AI-flagged responses excluded)')

print('\n== Per concept (all responses), Holm-adjusted ==')
pre, post = df[df.phase == 'pre'], df[df.phase == 'post']
ps = []
for c in CONCEPTS:
    a, b = pre[c].to_numpy(float), post[c].to_numpy(float)
    ps.append(mannwhitneyu(b, a, alternative='two-sided')[1])
order = np.argsort(ps); adj = [0]*5; run = 0
for r, i in enumerate(order):
    run = max(run, min(1, (5-r)*ps[i])); adj[i] = run
for c, p_adj in zip(CONCEPTS, adj):
    a, b = pre[c].to_numpy(float), post[c].to_numpy(float)
    print(f'{c:<14} >=1: {100*np.mean(a>=1):.0f}% -> {100*np.mean(b>=1):.0f}%  =2: {100*np.mean(a==2):.0f}% -> {100*np.mean(b==2):.0f}%  '
          f'Holm p {p_adj:.3g}  r_rb {rank_biserial(a,b):.2f}')
