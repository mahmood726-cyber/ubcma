"""Re-analysis of the saved per-analysis HbA1c records (the AACT snapshot is not available)."""
import json
from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent
O = H.parent / "original"
LAM = json.load(open(O / "borrowing" / "class_lambda.json"))
r = pd.read_csv(O / "transport_nma" / "aact_hba1c_records.csv")
ORDER = ["metformin", "SGLT2", "DPP4", "GLP1", "TZD", "insulin", "AGI", "SU"]
out = {"records": int(len(r)), "unique_trials": int(r.nct_id.nunique()),
       "trials_in_2plus_classes": int((r.groupby("nct_id").drug_class.nunique() > 1).sum()),
       "max_records_one_trial_class": int(r.groupby(["nct_id", "drug_class"]).size().max())}

def summarise(d, boot_idx=None):
    g = d.groupby(["drug_class", "published"]).abs_md_pct.agg(["mean", "size"])
    k, x, w = {}, [], []
    for c in ORDER:
        try:
            mp, np_ = g.loc[(c, 1)]; mr, nr = g.loc[(c, 0)]
        except KeyError:
            continue
        k[c] = dict(n_pub=int(np_), n_reg=int(nr), mean_pub=mp, mean_reg=mr, kappa=mp / mr - 1)
        if min(np_, nr) >= 8:
            x.append(1 - LAM[c]); w.append(min(np_, nr))
    used = [c for c in k if min(k[c]["n_pub"], k[c]["n_reg"]) >= 8]
    y = np.array([k[c]["kappa"] for c in used]); x = np.array(x); w = np.array(w, float)
    return k, dict(classes=used, pooled_clamped=float(np.sum(w * np.maximum(0, y)) / w.sum()),
                   pooled_signed=float(np.sum(w * y) / w.sum()),
                   slope=float(np.sum(w * x * y) / np.sum(w * x * x)),
                   corr=float(np.corrcoef(x, y)[0, 1]) if len(x) > 2 else None)

k, s = summarise(r)
out["per_analysis"] = dict(classes=k, summary=s)
t = r.groupby(["nct_id", "drug_class", "published"], as_index=False).abs_md_pct.mean()
k2, s2 = summarise(t)
out["per_trial"] = dict(classes=k2, summary=s2)
# per-trial means, same seven classes as the submitted analysis (no minimum-count rule)
seven = ["metformin", "SGLT2", "DPP4", "GLP1", "TZD", "insulin", "AGI"]
w = np.array([min(k2[c]["n_pub"], k2[c]["n_reg"]) for c in seven], float)
y = np.array([k2[c]["kappa"] for c in seven]); x = np.array([1 - LAM[c] for c in seven])
out["per_trial_same_seven"] = dict(pooled_clamped=float(np.sum(w * np.maximum(0, y)) / w.sum()), pooled_signed=float(np.sum(w * y) / w.sum()),
                                   slope=float(np.sum(w * x * y) / np.sum(w * x * x)), corr=float(np.corrcoef(x, y)[0, 1]))
out["unique_trials_by_published"] = {int(a): int(b) for a, b in r.groupby("published").nct_id.nunique().items()}
# trial-cluster bootstrap (trials resampled with all their records)
rng = np.random.default_rng(20261208)
groups = [g for _, g in r.groupby("nct_id")]
draws = []
for b in range(2000):
    d = pd.concat([groups[i] for i in rng.integers(0, len(groups), len(groups))], ignore_index=True)
    _, sb = summarise(d)
    draws.append((sb["pooled_clamped"], sb["pooled_signed"], sb["slope"]))
q = np.quantile(np.array(draws), [0.025, 0.975], axis=0)
out["trial_bootstrap_95"] = dict(pooled_clamped=q[:, 0].tolist(), pooled_signed=q[:, 1].tolist(), slope=q[:, 2].tolist(), B=2000, seed=20261208)
json.dump(out, open(H / "records_checks.json", "w"), indent=1)
print(json.dumps(out, indent=1))
