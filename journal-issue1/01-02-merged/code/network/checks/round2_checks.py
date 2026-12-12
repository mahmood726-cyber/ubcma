"""Round 2 (2026-12-10), post hoc. Two additions, both from saved files only.

(a) Trial-cluster bootstrap interval for the one-value-per-trial gap (the paper had none).
(b) Estimated-magnitude simulation: the correction size is NOT the true bias B but a kappa drawn
    from the trial bootstrap distribution of the registry estimate (record level or trial level),
    so the simulation shows what happens when the size has to be estimated with the uncertainty
    the registry data actually carry. Bias pattern: proportional to 1 - lambda (the assumed model).
Seeds: 20261210 (bootstrap), 20261211 (simulation). Output: round2_checks.json / .csv
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent
O = H.parent / "original"
sys.path.insert(0, str(O / "transport_nma"))
from h2h_bench import senn_contrasts, lam, fit_nma, Comparison  # noqa: E402

LAM = json.load(open(O / "borrowing" / "class_lambda.json"))
r = pd.read_csv(O / "transport_nma" / "aact_hba1c_records.csv")
SEVEN = ["metformin", "SGLT2", "DPP4", "GLP1", "TZD", "insulin", "AGI"]
NBOOT = 2000


def pooled(d):
    """Weighted (smaller group size) mean gap over the seven classes; returns (clamped, signed) or None."""
    g = d.groupby(["drug_class", "published"]).abs_md_pct.agg(["mean", "size"])
    y, w = [], []
    for c in SEVEN:
        if (c, 1) not in g.index or (c, 0) not in g.index:
            continue  # class omitted from this resample (a cell is empty)
        mp, n1 = g.loc[(c, 1)]; mr, n0 = g.loc[(c, 0)]
        y.append(mp / mr - 1); w.append(min(n1, n0))
    if not y:
        return None
    y = np.array(y); w = np.array(w, float)
    return float((w * np.maximum(0, y)).sum() / w.sum()), float((w * y).sum() / w.sum())


trial = r.groupby(["nct_id", "drug_class", "published"], as_index=False).abs_md_pct.mean()
rng = np.random.default_rng(20261210)
ids = r.nct_id.unique()
rec_groups = {k: g for k, g in r.groupby("nct_id")}
tri_groups = {k: g for k, g in trial.groupby("nct_id")}
draw_rec, draw_tri, skipped = [], [], 0
for b in range(NBOOT):
    pick = rng.choice(ids, len(ids))
    a = pooled(pd.concat([rec_groups[i] for i in pick], ignore_index=True))
    t = pooled(pd.concat([tri_groups[i] for i in pick], ignore_index=True))
    if a is None or t is None:
        skipped += 1; continue
    draw_rec.append(a); draw_tri.append(t)
draw_rec = np.array(draw_rec); draw_tri = np.array(draw_tri)
q = lambda x: [float(v) for v in np.quantile(x, [0.025, 0.975])]
out = {"bootstrap": {"B": NBOOT, "seed": 20261210, "skipped_no_cell": skipped,
                     "record_clamped_point": pooled(r)[0], "record_clamped_ci": q(draw_rec[:, 0]),
                     "record_signed_point": pooled(r)[1], "record_signed_ci": q(draw_rec[:, 1]),
                     "trial_clamped_point": pooled(trial)[0], "trial_clamped_ci": q(draw_tri[:, 0]),
                     "trial_signed_point": pooled(trial)[1], "trial_signed_ci": q(draw_tri[:, 1]),
                     "trial_clamped_mean_of_draws": float(draw_tri[:, 0].mean()),
                     "record_clamped_mean_of_draws": float(draw_rec[:, 0].mean())}}
print(json.dumps(out["bootstrap"], indent=1), flush=True)

# ---- (b) estimated-magnitude simulation ----
comps = senn_contrasts()
fit0 = fit_nma(comps, reference="placebo", random=True)
p = fit0.treatments.index("placebo")
truth = {t: float(fit0.TE[i, p]) for i, t in enumerate(fit0.treatments)}
active = [t for t in fit0.treatments if t != "placebo"]
classed = [t for t in active if lam(t) < 1]
msev = float(np.mean([1 - lam(t) for t in classed]))
NREP = 1000
sgn = np.sign([truth[t] for t in active])
rows = []
srng = np.random.default_rng(20261211)
for tau in (0.0, float(fit0.tau)):
    for B in (0.0, 0.15, 0.30):
        rng2 = np.random.default_rng(20261211 + int(B * 100) + (7 if tau > 0 else 0))
        # per-replicate kappa_hat drawn (with replacement) from each bootstrap distribution
        kd = {"registry, record-level kappa_hat": draw_rec[:, 0], "registry, trial-level kappa_hat": draw_tri[:, 0]}
        errs = {"unadjusted": [], "oracle (kappa x msev = B x msev)": []}
        for k in kd:
            errs[k] = []
            errs["equal shrinkage, " + k.split(", ")[1]] = []
        dev_rng = rng2
        for rep in range(NREP):
            dev = {}
            sim = []
            for c in comps:
                def obs(t):
                    if (c.studlab, t) not in dev:
                        dev[(c.studlab, t)] = dev_rng.normal(0, tau / np.sqrt(2)) if tau > 0 else 0.0
                    infl = B * (1 - lam(t)) if t in classed else 0.0
                    return (0.0 if t == "placebo" else truth[t] * (1 + infl)) + dev[(c.studlab, t)]
                sim.append(Comparison(c.studlab, c.t1, c.t2, obs(c.t1) - obs(c.t2) + dev_rng.normal(0, c.se), c.se))
            f = fit_nma(sim, reference="placebo", random=True)
            rr = f.treatments.index("placebo")
            est = {t: f.TE[f.treatments.index(t), rr] for t in active}
            errs["unadjusted"].append([est[t] - truth[t] for t in active])
            errs["oracle (kappa x msev = B x msev)"].append(
                [est[t] * (1 - (B * (1 - lam(t)) if t in classed else 0.0)) - truth[t] for t in active])
            for k, dist in kd.items():
                kap = float(dist[rng2.integers(0, len(dist))])
                errs[k].append([est[t] * (1 - (kap * (1 - lam(t)) if t in classed else 0.0)) - truth[t] for t in active])
                errs["equal shrinkage, " + k.split(", ")[1]].append(
                    [est[t] * (1 - (kap * msev if t in classed else 0.0)) - truth[t] for t in active])
        for name, e in errs.items():
            e = np.array(e)
            per = (e ** 2).mean(1)
            rm = float(np.sqrt(per.mean()))
            rows.append(dict(tau=round(tau, 3), B=B, method=name, rmse=rm,
                             rmse_mcse=float(per.std(ddof=1) / np.sqrt(len(per)) / (2 * rm)),
                             mean_error_toward_benefit=float((e * sgn).mean())))
        print("done tau", tau, "B", B, flush=True)
df = pd.DataFrame(rows)
out["simulation"] = {"replicates": NREP, "seed": 20261211, "rows": rows}
json.dump(out, open(H / "round2_checks.json", "w"), indent=1)
df.to_csv(H / "round2_checks.csv", index=False)
print(df.round(3).to_string(index=False))
