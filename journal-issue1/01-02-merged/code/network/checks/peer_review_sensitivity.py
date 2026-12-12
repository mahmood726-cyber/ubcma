"""Sensitivity values added at peer review (post hoc): pooled gap with sulfonylurea included,
and the 8-per-group rule applied to one-value-per-trial data. Uses only the saved records."""
import json
from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent
O = H.parent / "original"
LAM = json.load(open(O / "borrowing" / "class_lambda.json"))
r = pd.read_csv(O / "transport_nma" / "aact_hba1c_records.csv")
trial = r.groupby(["nct_id", "drug_class", "published"], as_index=False).abs_md_pct.mean()
for level, d in (("per analysis", r), ("per trial", trial)):
    t = d.groupby(["drug_class", "published"]).abs_md_pct.agg(["mean", "size"])
    k = {c: (t.loc[(c, 1), "mean"] / t.loc[(c, 0), "mean"] - 1, min(t.loc[(c, 1), "size"], t.loc[(c, 0), "size"]))
         for c in LAM if (c, 1) in t.index and (c, 0) in t.index}
    for name, use in (("rule >=8", [c for c in k if k[c][1] >= 8]), ("rule >=8 plus SU", [c for c in k if k[c][1] >= 8 or c == "SU"])):
        y = np.array([k[c][0] for c in use]); w = np.array([k[c][1] for c in use], float)
        print(level, name, len(use), "truncated %.3f" % ((w * np.maximum(y, 0)).sum() / w.sum()), "signed %.3f" % ((w * y).sum() / w.sum()))
