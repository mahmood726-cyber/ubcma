import sys, json
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H.parent / "original" / "transport_nma"))
sys.modules.setdefault("pytest", sys)  # stops the imported scripts re-wrapping stdout
from h2h_bench import senn_contrasts, fit_nma, Comparison
from linde_nma import linde_contrasts
senn = dict(acarbose=(-0.841771,0.245808), benfluorex=(-0.731128,0.286069), metformin=(-1.126760,0.154261), miglitol=(-0.949704,0.231756),
            pioglitazone=(-1.129076,0.219631), rosiglitazone=(-1.233453,0.127798), sitagliptin=(-0.570000,0.354093), sulfonylurea=(-0.416540,0.240871), vildagliptin=(-0.700000,0.353426))
linde = {"Hypericum":(0.686647,0.115638),"Low-dose SARI":(0.578497,0.212074),"NaSSa":(0.131968,0.170878),"NRI":(0.348618,0.268317),"rMAO-A":(0.052175,0.218485),"SNRI":(0.553185,0.169256),"SSRI":(0.517580,0.091167),"TCA":(0.545058,0.098113)}
def cmp(name, comps, ref, R):
    f = fit_nma(comps, reference=ref, random=True); i = f.treatments.index(ref)
    d = [(abs(f.TE[f.treatments.index(t), i]-v[0]), abs(f.seTE[f.treatments.index(t), i]-v[1])) for t, v in R.items()]
    print(name, "k", f.k, "m", f.m, "tau", round(float(f.tau),6), "I2", round(float(f.I2),4), "max |dTE|", max(a for a,_ in d), "max |dSE|", max(b for _,b in d))
cmp("senn as coded", senn_contrasts(), "placebo", senn)
lc = linde_contrasts()
cmp("linde as coded", lc, "Placebo", linde)
# add the third pairwise contrast of every three-arm study
by = {}
for c in lc: by.setdefault(c.studlab, []).append(c)
import pandas as pd
d = pd.read_csv(H.parent / "data" / "dat.linde2015.csv")
full = []
for s, cs in by.items():
    full += cs
    if len(cs) == 2:
        row = d[d.id.astype(str) == s].iloc[0]
        a = {row[f"treatment{k}"]: (row[f"n{k}"], row[f"resp{k}"]) for k in (1,2,3)}
        t1, t2 = cs[1].t1, cs[0].t1
        cc = 0.5 if any(r <= 0 or r >= n for n, r in a.values()) else 0.0
        lo = lambda t: (np.log((a[t][1]+cc)/(a[t][0]-a[t][1]+cc)), 1/(a[t][1]+cc)+1/(a[t][0]-a[t][1]+cc))
        full.append(Comparison(s, t1, t2, lo(t1)[0]-lo(t2)[0], float(np.sqrt(lo(t1)[1]+lo(t2)[1]))))
cmp("linde with all contrasts", full, "Placebo", linde)
