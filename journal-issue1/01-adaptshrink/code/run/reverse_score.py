"""Scores the arm of RULES_17dec.md item 1 (bias towards no effect and larger effects).
Writes ../results/referee/reverse.csv and reverse_paired.csv. Usage: python -B reverse_score.py"""
import sys
sys.dont_write_bytecode = True
from common import *  # noqa: F403
import referee_analysis as R
import reverse_arm as V

CELLS = V.grid()
AS, RE = R.AS, R.RE
EST = [RE, "dl_hksj", "henmi_copas", "trim_and_fill", "pet_peese", "ubcma", "adaptshrink_ens", "adaptshrink_ens_calib",
       "adaptshrink_petgate", "adaptshrink_auto"]
NREP = 150                                  # complete repeats (RULES_17dec_NOTES.md)
files = [f for f in sorted((ROOT / "results" / "reverse").glob("cell_*/block_*.csv")) if int(f.stem[6:]) < NREP // V.BLOCK]
assert len(files) == len(CELLS) * NREP // V.BLOCK, len(files)
d = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
M = {m: g.set_index(["cell", "rep"])[R.COLS].sort_index() for m, g in d.groupby("method", sort=False)}
K = pd.read_csv(ROOT / "results" / "referee" / "dev_constants.csv").set_index("method")
levels = {str(mu): [i for i, c in enumerate(CELLS) if c["mu"] == mu] for mu in (-0.5, -0.3, 0.8)}
levels["all"] = list(range(len(CELLS)))

c, f = K.loc[AS, "c"], K.loc[AS, "f"]
full = dict(M)
full["shrunk_reml_dev"] = R.twin(M[RE], c, f)
_, _, full["reml_matched"] = R.test_matched(M[RE], M[AS])      # widened per setting to AS-auto's mean width
rows, pairs = [], []
ms = {n: R.measures(x) for n, x in full.items()}
for level, cells in levels.items():
    for n in EST + ["reml_matched", "shrunk_reml_dev"]:
        m = ms[n][ms[n].index.get_level_values("cell").isin(cells)]
        total = full[n].index.get_level_values("cell").isin(cells).sum()
        rows.append(dict(level=level, estimator=n, usable=len(m) / total, **R.summary(m, cells)))
    for n in EST:
        if n not in K.index:
            continue
        t = R.twin(M[RE], K.loc[n, "c"], K.loc[n, "f"])
        t = t[t.index.isin(M[n].index)]
        pairs.append(dict(level=level, method=n, benchmark="dev_fixed", c=K.loc[n, "c"], **R.paired(ms[n], R.measures(t), cells)))
    pairs.append(dict(level=level, method=AS, benchmark="widened", c=1.0, **R.paired(ms[AS], ms["reml_matched"], cells)))
out = ROOT / "results" / "referee"
pd.DataFrame(rows).to_csv(out / "reverse.csv", index=False)
pd.DataFrame(pairs).to_csv(out / "reverse_paired.csv", index=False)
print("done", len(d), "rows")
