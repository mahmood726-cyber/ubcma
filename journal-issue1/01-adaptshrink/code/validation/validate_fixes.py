"""Check corrected estimators against R (metafor, stats::lm). Run from code/."""
import os, subprocess, sys, tempfile
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from ubcma.comparators import trim_and_fill, pet_peese
from ubcma.robust_methods import henmi_copas
from ubcma.modern_comparators import vevea_hedges_step, p_uniform_star

RSCRIPT = os.environ.get("RSCRIPT", "Rscript")
rng = np.random.default_rng(20261208)
rows, py = [], []
for d in range(300):
    k = int(rng.integers(6, 41)); se = rng.uniform(0.05, 0.3, k); tau = rng.uniform(0, 0.3)
    y = rng.normal(0.2 + rng.normal(0, tau, k), se)
    if d % 2:  # half the sets with step selection
        keep = (y / se > 1.96) | (rng.uniform(size=k) < 0.3)
        if keep.sum() >= 6:
            y, se = y[keep], se[keep]
    rows += [(d, a, b) for a, b in zip(y, se)]
    t = trim_and_fill(y, se); p = pet_peese(y, se); h = henmi_copas(y, se)
    v = vevea_hedges_step(y, se); u = p_uniform_star(y, se)
    py.append(dict(d=d, tf_k0=t["k_imputed"], tf_mu=t["mu"], pp_mu=p["mu"], pp_se=p["se"],
                   hc_mu=h["mu"], hc_lo=h["ci_low"], hc_hi=h["ci_high"],
                   vh_mu=v["mu"], pu_mu=u["mu"]))
R = r'''
suppressMessages(library(metafor)); a <- commandArgs(TRUE); d <- read.csv(a[1])
out <- lapply(split(d, d$d), function(x) {
  fe <- rma(yi=y, sei=se, data=x, method="FE"); tf <- trimfill(fe, side="left", estimator="L0")
  w <- 1/x$se^2; pet <- summary(lm(y ~ se, data=x, weights=w))$coef
  b <- pet[1,]; if (b[4] <= 0.05) b <- summary(lm(y ~ I(se^2), data=x, weights=w))$coef[1,]
  h <- hc(rma(yi=y, sei=se, data=x, method="DL"))
  sm <- tryCatch({ m <- rma(yi=y, sei=se, data=x, method="ML")
    as.numeric(selmodel(m, type="stepfun", steps=c(0.025,1), alternative="greater")$beta) }, error=function(e) NA)
  data.frame(d=x$d[1], tf_k0=tf$k0, tf_mu=as.numeric(tf$beta), pp_mu=b[1], pp_se=b[2],
             hc_mu=as.numeric(h$beta), hc_lo=h$ci.lb, hc_hi=h$ci.ub, vh_mu=sm, pu_mu=sm) })
write.csv(do.call(rbind, out), a[2], row.names=FALSE)
cat("metafor", as.character(packageVersion("metafor")), "\n")
'''
with tempfile.TemporaryDirectory() as td:
    td = Path(td)
    pd.DataFrame(rows, columns=["d", "y", "se"]).to_csv(td / "in.csv", index=False)
    (td / "v.R").write_text(R)
    subprocess.run([RSCRIPT, str(td / "v.R"), str(td / "in.csv"), str(td / "out.csv")], check=True)
    r = pd.read_csv(td / "out.csv").sort_values("d")
p = pd.DataFrame(py).sort_values("d")
res = []
for c in p.columns[1:]:
    diff = np.abs(p[c].to_numpy() - r[c].to_numpy()); diff = diff[np.isfinite(diff)]
    res.append(dict(quantity=c, n=len(diff), median_abs_diff=np.median(diff),
                    q95=np.quantile(diff, .95), max_abs_diff=diff.max(),
                    share_within_0_01=float(np.mean(diff < 0.01))))
res = pd.DataFrame(res); res.to_csv(ROOT / "validation" / "validation_vs_R.csv", index=False)
print(res.to_string(index=False))
