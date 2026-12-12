"""Scrambled-lambda control repeated with permutation restricted to the eight treatments that
have a registry class (the submitted version also moved benfluorex's placeholder lambda = 1)."""
import json, sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent
sys.modules.setdefault("pytest", sys)
sys.path.insert(0, str(H.parent / "original" / "transport_nma"))
import aact_kappa_scramble as S
from h2h_bench import senn_contrasts, lam, fit_nma, Comparison

def run(comps, B, n_perm=40, reps=300, seed=1):
    fit0 = fit_nma(comps, reference="placebo", random=True)
    p = fit0.treatments.index("placebo")
    truth = {t: fit0.TE[i, p] for i, t in enumerate(fit0.treatments)}
    active = [t for t in sorted(truth) if t != "placebo"]
    classed = [t for t in active if lam(t) < 1]
    rng = np.random.default_rng(seed)
    perms = [dict(zip(classed, rng.permutation([lam(t) for t in classed]))) for _ in range(n_perm)]
    eu, er, es = [], [], [[] for _ in range(n_perm)]
    for _ in range(reps):
        sim = []
        for c in comps:
            obs = lambda t: 0.0 if t == "placebo" else truth[t] * (1 + B * (1 - lam(t)))
            sim.append(Comparison(c.studlab, c.t1, c.t2, obs(c.t1) - obs(c.t2) + rng.normal(0, c.se), c.se))
        f = fit_nma(sim, reference="placebo", random=True); r = f.treatments.index("placebo")
        for t in active:
            md = f.TE[f.treatments.index(t), r]
            eu.append(abs(md - truth[t])); er.append(abs(md * (1 - S.K_POOL * (1 - lam(t))) - truth[t]))
            for j, pm in enumerate(perms):
                es[j].append(abs(md * (1 - S.K_POOL * (1 - pm.get(t, lam(t)))) - truth[t]))
    mc = lambda e: 2 * np.quantile(e, 0.95)
    d_real = mc(er) - mc(eu); d_scr = np.array([mc(e) - mc(eu) for e in es])
    return dict(B=B, d_real=float(d_real), scr_mean=float(d_scr.mean()), scr_lo=float(np.quantile(d_scr, .025)),
                scr_hi=float(np.quantile(d_scr, .975)), share_at_least_as_good=float(np.mean(d_scr <= d_real)), n_perm=n_perm)

comps = senn_contrasts()
res = [run(comps, B) for B in (0.15, 0.30)]
json.dump(res, open(H / "scramble_classed_only.json", "w"), indent=1)
print(json.dumps(res, indent=1))
