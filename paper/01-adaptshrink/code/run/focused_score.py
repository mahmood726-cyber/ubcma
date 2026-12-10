"""Focused grids: as submitted (saved) and corrected (AdaptShrink rebuilt from corrected members).
Non-converged replicates are excluded, as in the original scorer."""
from common import *
from score import mc_table, SAVED, RES, TAB
from ubcma.adaptshrink import adaptshrink_estimator
import matched_coverage_bakeoff as MC

def clean(d):
    return d[d.converged & np.isfinite(d.mu_hat) & np.isfinite(d.ci_low) & np.isfinite(d.ci_high)]

a = pd.concat([pd.read_csv(SAVED / f"mc_{s}_perrep.csv") for s in ("strong", "moderate")])
mc_table(clean(a)).to_csv(TAB / "focused_as_submitted.csv", index=False)
c = pd.concat([pd.read_csv(RES / "orig_grids_corrected" / f"mc_{s}.csv") for s in ("strong", "moderate")])
c = c[c.method != "adaptshrink"]
rows = []
for (s, m, r), g in c.groupby(["strength", "mechanism", "rep"]):
    pre = {}
    for x in g.itertuples():
        if x.method in MC.AS_MEMBERS and x.converged and np.isfinite(x.mu_hat):
            sem = MC._eff_se(x.ci_low, x.ci_high)
            if np.isfinite(sem) and sem > 0:
                pre[x.method] = (x.mu_hat, sem)
    z = adaptshrink_estimator(None, None, None, members=MC.AS_MEMBERS, precomputed=pre, kappa=1.0)
    rows.append(dict(strength=s, mechanism=m, rep=r, method="adaptshrink", true_mu=0.2, mu_hat=z["mu"],
                     ci_low=z["ci_low"], ci_high=z["ci_high"], converged=z["converged"]))
hc = pd.read_csv(RES / "orig_grids_corrected" / "focused_hc.csv")
hc = hc.assign(strength=hc.tag.str.replace("mc_", ""), method="henmi_copas", true_mu=0.2, converged=True)
t = mc_table(clean(pd.concat([c, pd.DataFrame(rows), hc])))
t.to_csv(TAB / "focused_corrected.csv", index=False)
print(t.round(4).to_string(index=False))
# check the rebuild reproduces the saved AdaptShrink when fed the as-submitted members
chk = []
for (s, m, r), g in a.groupby(["strength", "mechanism", "rep"]):
    pre = {x.method: (x.mu_hat, MC._eff_se(x.ci_low, x.ci_high)) for x in g.itertuples()
           if x.method in MC.AS_MEMBERS and x.converged and np.isfinite(x.mu_hat) and MC._eff_se(x.ci_low, x.ci_high) > 0}
    z = adaptshrink_estimator(None, None, None, members=MC.AS_MEMBERS, precomputed=pre, kappa=1.0)
    chk.append(abs(z["mu"] - g[g.method == "adaptshrink"].mu_hat.iloc[0]))
print("max |rebuild - saved|", max(chk))
