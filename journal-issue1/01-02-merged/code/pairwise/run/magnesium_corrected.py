"""Magnesium after myocardial infarction (metadat::dat.li2007). The 20 smaller trials, outcome
signed so that benefit is positive (the direction the one-sided methods assume); results are
reported back as log odds ratios (negative = fewer deaths with magnesium). Corrected estimators."""
import json
from common import *
from common import _run_method

d = pd.read_csv(__import__("os").environ.get("LI2007_CSV", ROOT / "examples" / "li2007_magnesium.csv"))  # study-level file not shipped: export metadat::dat.li2007
a, b = d.ai + 0.5, d.n1i - d.ai + 0.5
c, e = d.ci + 0.5, d.n2i - d.ci + 0.5
d["logor"] = np.log((a / b) / (c / e)); d["sei"] = np.sqrt(1 / a + 1 / b + 1 / c + 1 / e)
mega = d[d.study.isin(["ISIS-4", "MAGIC"])]
small = d[~d.study.isin(["ISIS-4", "MAGIC"])].copy()
w = 1 / mega.sei ** 2
truth = float((w * mega.logor).sum() / w.sum()); truth_se = float(np.sqrt(1 / w.sum()))
small["yi"] = -small.logor
small["study_id"] = small.study.astype(str) + " " + small.year.astype(str)
for col in ("rob_selection", "rob_measurement", "rob_reporting"):
    small[col] = 0.0      # no risk-of-bias ratings in this data set
y, se = small.yi.to_numpy(), small.sei.to_numpy()
res = {n: _run_method(n, y, se, np.zeros(len(y)), dataset(small)) for n in PANEL}
t1, tau = derive(res, y, se)
out = {n: dict(logor=-r["mu_hat"], lo=-r["ci_high"], hi=-r["ci_low"], converged=bool(r["converged"])) for n, r in res.items()}
meta = dict(k_small=len(small), n_small=int((small.n1i + small.n2i).sum()), mega_logor=truth, mega_se=truth_se, tau_dl=tau, pet_t1=t1,
            auto_branch="calibrated ensemble" if tau < FB2.TAU0 else "PET-gated")
json.dump(dict(meta=meta, estimates=out), open(ROOT / "results" / "magnesium_corrected.json", "w"), indent=1)
print(meta)
for n, r in out.items():
    print(f"{n:24}{r['logor']:+.3f} [{r['lo']:+.3f}, {r['hi']:+.3f}] OR {np.exp(r['logor']):.2f} {r['converged']}")
