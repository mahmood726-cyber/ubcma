"""Selection simulation on the dat.senn2013 geometry (ANALYSIS_ADDITIONS.md, part B).

Arm-level simulation; studies are redrawn until published, so all 26 are always present.
Writes ../../results/network/selection_sim.csv and selection_sim_paired.csv."""
import json, sys
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd

sys.dont_write_bytecode = True
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H / "original" / "nma"))
from nma_core import Comparison, fit_nma  # noqa: E402

OUT = H.parents[1] / "results" / "network"
SEED, NREP = 20261212, 2000
CLASS = {"metformin": "metformin", "sitagliptin": "DPP4", "vildagliptin": "DPP4", "sulfonylurea": "SU",
         "pioglitazone": "TZD", "rosiglitazone": "TZD", "acarbose": "AGI", "miglitol": "AGI"}
LAM = json.load(open(H / "original" / "borrowing" / "class_lambda.json"))
data = pd.read_csv(H / "data" / "dat.senn2013.csv")
STUDIES = [(s, list(zip(g.treatment, g.ni, g.mi, g.sdi))) for s, g in data.groupby("study")]


def contrasts(study, arms, means):
    return [Comparison(study, a[0], b[0], means[i] - means[j], float(np.sqrt(a[3] ** 2 / a[1] + b[3] ** 2 / b[1])))
            for (i, a), (j, b) in combinations(enumerate(arms), 2)]


observed = [c for s, arms in STUDIES for c in contrasts(s, arms, [a[2] for a in arms])]
fit0 = fit_nma(observed, reference="placebo", random=True)
P0 = fit0.treatments.index("placebo")
FITTED = {t: float(fit0.TE[i, P0]) for i, t in enumerate(fit0.treatments)}
ACTIVE = [t for t in fit0.treatments if t != "placebo"]
CLASSED = [t for t in ACTIVE if t in CLASS]
MSEV = float(np.mean([1 - LAM[CLASS[t]] for t in CLASSED]))


def published(rng, arms, means, truth, mechanism):
    """Selection on the most favourable (benefit = negative) active-placebo contrast."""
    names = [a[0] for a in arms]
    if mechanism == "none" or "placebo" not in names:
        return True
    p = names.index("placebo")
    best = max(((-(means[i] - means[p]), -(truth[a[0]]), float(np.sqrt(a[3] ** 2 / a[1] + arms[p][3] ** 2 / arms[p][1])))
                for i, a in enumerate(arms) if i != p), key=lambda v: v[0] / v[2])
    est, true, se = best
    z = est / se
    if mechanism == "step":
        pone = 0.5 * math.erfc(z / math.sqrt(2))
        w = 1.0 if pone < 0.025 else 0.35 if pone < 0.05 else 0.10
        return rng.uniform() < w
    d = 0.9 * np.tanh((est - true) / se) + np.sqrt(0.19) * rng.normal()
    return -0.2 + 0.12 / se + d > 0


def corrections():
    out = {"unadjusted": {t: 0.0 for t in ACTIVE}}
    for kappa, tag in ((0.158, "record"), (0.044, "trial")):
        out[f"registry, {tag}-level kappa"] = {t: kappa * (1 - LAM[CLASS[t]]) if t in CLASS else 0.0 for t in ACTIVE}
        out[f"equal shrinkage, {tag}-level kappa"] = {t: kappa * MSEV if t in CLASS else 0.0 for t in ACTIVE}
    return out


import math  # noqa: E402

CORR = corrections()


def main(nrep=NREP):
    rows, paired = [], []
    cell = 0
    for scale in (1.0, 0.5, 0.25):
        truth = {t: scale * v for t, v in FITTED.items()}
        for tau in (0.0, float(fit0.tau)):
            for mech in ("none", "step", "copas"):
                rng = np.random.default_rng([SEED, cell])
                cell += 1
                err = {m: np.empty((nrep, len(ACTIVE))) for m in CORR}
                drawn = 0
                for rep in range(nrep):
                    sim = []
                    for study, arms in STUDIES:
                        for _ in range(100000):
                            means = [truth[a[0]] + (rng.normal(0, tau / np.sqrt(2)) if tau > 0 else 0.0)
                                     + rng.normal(0, a[3] / np.sqrt(a[1])) for a in arms]
                            drawn += 1
                            if published(rng, arms, means, truth, mech):
                                break
                        else:
                            raise RuntimeError("selection too severe")
                        sim += contrasts(study, arms, means)
                    f = fit_nma(sim, reference="placebo", random=True)
                    r = f.treatments.index("placebo")
                    est = np.array([f.TE[f.treatments.index(t), r] for t in ACTIVE])
                    tr = np.array([truth[t] for t in ACTIVE])
                    for m, c in CORR.items():
                        err[m][rep] = est * (1 - np.array([c[t] for t in ACTIVE])) - tr
                key = dict(effect_scale=scale, tau=round(tau, 3), selection=mech)
                per = {m: (e ** 2).mean(1) for m, e in err.items()}
                for m, e in err.items():
                    rmse = float(np.sqrt(per[m].mean()))
                    bias = -e.mean(1)  # positive = benefit overstated
                    rows.append(dict(**key, method=m, rmse=rmse,
                                     rmse_mcse=float(per[m].std(ddof=1) / np.sqrt(nrep) / (2 * rmse)),
                                     bias_toward_benefit=float(bias.mean()),
                                     bias_mcse=float(bias.std(ddof=1) / np.sqrt(nrep)),
                                     candidates_per_study=drawn / (nrep * len(STUDIES))))
                for a, b in (("registry, record-level kappa", "equal shrinkage, record-level kappa"),
                             ("registry, trial-level kappa", "equal shrinkage, trial-level kappa"),
                             ("registry, record-level kappa", "unadjusted"),
                             ("registry, trial-level kappa", "unadjusted")):
                    ra, rb = np.sqrt(per[a].mean()), np.sqrt(per[b].mean())
                    # delta method for the difference of two paired RMSEs
                    infl = (per[a] - per[a].mean()) / (2 * ra) - (per[b] - per[b].mean()) / (2 * rb)
                    paired.append(dict(**key, method=a, comparator=b, rmse_diff=float(ra - rb),
                                       mcse=float(infl.std(ddof=1) / np.sqrt(nrep))))
                print(key, "done", flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(OUT / "selection_sim.csv", index=False)
    pd.DataFrame(paired).to_csv(OUT / "selection_sim_paired.csv", index=False)
    json.dump(dict(replicates=nrep, seed=SEED, tau_fitted=float(fit0.tau), truth=FITTED,
                   mean_one_minus_lambda=MSEV), open(OUT / "selection_sim_info.json", "w"), indent=1)
    d = pd.DataFrame(rows)
    print(d[d.method.isin(["unadjusted", "registry, record-level kappa", "equal shrinkage, record-level kappa"])]
          .round(3).to_string(index=False))


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else NREP)
