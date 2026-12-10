"""Shared pieces for the revision runs. Corrected estimators come from ../src."""
import sys, importlib.util
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "truth-recovery")]
import field_bakeoff as FB          # noqa: E402
import field_bakeoff2 as FB2        # noqa: E402
import misspec_harness as H         # noqa: E402
from ubcma.data import MetaAnalysisDataset      # noqa: E402
from ubcma.simulation_study import _run_method  # noqa: E402
from ubcma.robust_methods import pet_fit        # noqa: E402
from ubcma.model import dersimonian_laird       # noqa: E402

_s = importlib.util.spec_from_file_location("orig", ROOT / "run" / "comparators_as_submitted.py")
ORIG = importlib.util.module_from_spec(_s); _s.loader.exec_module(ORIG)

from ubcma import comparators as COR  # noqa: E402  (corrected)

# "copas" is removed from the corrected panel: its likelihood is not the Copas-Shi likelihood.
PANEL = ["dl_hksj", "reml_hksj", "trim_and_fill", "pet_peese", "henmi_copas",
         "vevea_hedges", "p_curve", "p_uniform_star", "ubcma", "adaptshrink_solo"]
DERIVED = ["adaptshrink_ens", "adaptshrink_fast", "adaptshrink_ens_calib",
           "adaptshrink_petgate", "adaptshrink_auto"]

def dataset(df):
    return MetaAnalysisDataset.from_dataframe(
        df, effect_col="yi", se_col="sei", study_id_col="study_id",
        quality_cols=["rob_selection", "rob_measurement", "rob_reporting"])

def derive(res, y, se):
    """Ensembles, gate and selector, identical in definition to field_bakeoff2.run_cell."""
    for tag, members in (("adaptshrink_ens", FB.ENS_MEMBERS), ("adaptshrink_fast", FB.FAST_MEMBERS)):
        pre = {}
        for n in members:
            r = res.get(n)
            if r and r["converged"] and np.isfinite(r["mu_hat"]):
                s = FB._eff_se(r["ci_low"], r["ci_high"])
                if np.isfinite(s) and s > 0:
                    pre[n] = (r["mu_hat"], s)
        mu, half, D, ok = FB2._robust_avg_D(pre)
        res[tag] = dict(mu_hat=mu, ci_low=mu - half, ci_high=mu + half, converged=ok)
        if tag == "adaptshrink_ens":
            em, eh, eD, eok = mu, half, D, ok
            h2 = half + FB2.CALIB_A * D if ok else np.nan
            res["adaptshrink_ens_calib"] = dict(mu_hat=mu, ci_low=mu - h2, ci_high=mu + h2, converged=ok)
    t1 = float(pet_fit(y, se)["t1"])
    re = res["reml_hksj"]; hw = (re["ci_high"] - re["ci_low"]) / 2
    if eok and np.isfinite(t1) and np.isfinite(re["mu_hat"]):
        g = t1 * t1 / (t1 * t1 + FB2.CGATE)
        mu = (1 - g) * re["mu_hat"] + g * em
        h = (1 - g) * hw + g * (eh + FB2.CALIB_A * eD)
        res["adaptshrink_petgate"] = dict(mu_hat=mu, ci_low=mu - h, ci_high=mu + h, converged=True)
    else:
        res["adaptshrink_petgate"] = dict(re)
    tau_hat = float(dersimonian_laird(y, se)["tau"])
    pick = "adaptshrink_ens_calib" if tau_hat < FB2.TAU0 else "adaptshrink_petgate"
    res["adaptshrink_auto"] = dict(res[pick])
    return t1, tau_hat
