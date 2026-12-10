"""What happens when selection is not proportional to (1 - lambda)?
senn2013 geometry; truth = fitted random-effects estimates; 2000 replicates; seed 20261208."""
import json, sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H.parent / "original" / "transport_nma"))
from h2h_bench import senn_contrasts, lam, fit_nma, Comparison  # noqa: E402

KAPPA = 0.15759
comps = senn_contrasts()
fit0 = fit_nma(comps, reference="placebo", random=True)
p = fit0.treatments.index("placebo")
truth = {t: float(fit0.TE[i, p]) for i, t in enumerate(fit0.treatments)}
active = [t for t in fit0.treatments if t != "placebo"]
classed = [t for t in active if lam(t) < 1]
msev = float(np.mean([1 - lam(t) for t in classed]))
mlam = float(np.mean([lam(t) for t in classed]))

def inflation(t, B, model):
    if t not in classed or model == "none":
        return 0.0
    if model == "proportional to 1-lambda":
        return B * (1 - lam(t))
    if model == "equal for all classes":
        return B * msev
    if model == "proportional to lambda":
        return B * msev * lam(t) / mlam

CORR = {"unadjusted": lambda t: 0.0,
        "registry": lambda t: KAPPA * (1 - lam(t)),
        "equal shrinkage": lambda t: KAPPA * msev if t in classed else 0.0}
rows = []
scen = [("none", 0.0)] + [(m, B) for m in ("proportional to 1-lambda", "equal for all classes", "proportional to lambda")
                          for B in (0.15, 0.30)]
for tau in (0.0, float(fit0.tau)):
    for model, B in scen:
        rng = np.random.default_rng(20261208)
        err = {c: [] for c in CORR}
        for rep in range(2000):
            dev = {}
            sim = []
            for c in comps:
                def obs(t):
                    if (c.studlab, t) not in dev:
                        dev[(c.studlab, t)] = rng.normal(0, tau / np.sqrt(2)) if tau > 0 else 0.0
                    return (0.0 if t == "placebo" else truth[t] * (1 + inflation(t, B, model))) + dev[(c.studlab, t)]
                sim.append(Comparison(c.studlab, c.t1, c.t2, obs(c.t1) - obs(c.t2) + rng.normal(0, c.se), c.se))
            f = fit_nma(sim, reference="placebo", random=True)
            r = f.treatments.index("placebo")
            for name, fn in CORR.items():
                err[name].append([f.TE[f.treatments.index(t), r] * (1 - fn(t)) - truth[t] for t in active])
        for name, e in err.items():
            e = np.array(e)
            sgn = np.sign([truth[t] for t in active])
            per_rep = (e ** 2).mean(1)
            rmse = float(np.sqrt(per_rep.mean()))
            rows.append(dict(tau=round(tau, 3), bias_model=model, B=B, method=name,
                             mean_bias_toward_benefit=float((e * sgn).mean()), rmse=rmse,
                             rmse_mcse=float(per_rep.std(ddof=1) / np.sqrt(len(per_rep)) / (2 * rmse)),
                             mciw0=float(2 * np.quantile(np.abs(e), 0.95))))
        print(tau, model, B, flush=True)
json.dump(rows, open(H / "misspecification.json", "w"), indent=1)
import pandas as pd
d = pd.DataFrame(rows); d.to_csv(H / "misspecification.csv", index=False)
print(d.round(3).to_string(index=False))
