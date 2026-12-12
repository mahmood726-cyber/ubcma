import sys, json
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H.parent / "original" / "transport_nma"))
sys.modules.setdefault("pytest", sys)  # stops the imported scripts re-wrapping stdout
from h2h_bench import senn_contrasts, fit_nma, Comparison
senn = dict(acarbose=(-0.841771,0.245808), benfluorex=(-0.731128,0.286069), metformin=(-1.126760,0.154261), miglitol=(-0.949704,0.231756),
            pioglitazone=(-1.129076,0.219631), rosiglitazone=(-1.233453,0.127798), sitagliptin=(-0.570000,0.354093), sulfonylurea=(-0.416540,0.240871), vildagliptin=(-0.700000,0.353426))
def cmp(name, comps, ref, R):
    f = fit_nma(comps, reference=ref, random=True); i = f.treatments.index(ref)
    d = [(abs(f.TE[f.treatments.index(t), i]-v[0]), abs(f.seTE[f.treatments.index(t), i]-v[1])) for t, v in R.items()]
    print(name, "k", f.k, "m", f.m, "tau", round(float(f.tau),6), "I2", round(float(f.I2),4), "max |dTE|", max(a for a,_ in d), "max |dSE|", max(b for _,b in d))
cmp("senn as coded", senn_contrasts(), "placebo", senn)
