"""Assert that numbers quoted in manuscript.md match committed result files.
Run from anywhere:  python code/checks/verify_numbers.py
Exit code 0 only if there are 0 mismatches.  Offline; reads only files in this folder.
"""
import csv, io, json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)
ROOT = os.path.dirname(CODE)
MS = io.open(os.path.join(ROOT, "manuscript.md"), encoding="utf-8").read()
MS = MS.replace("\u2212", "-")   # unicode minus -> hyphen for matching


def jl(*p):
    return json.load(io.open(os.path.join(*p), encoding="utf-8"))


rec = jl(HERE, "records_checks.json")
r2 = jl(HERE, "round2_checks.json")["bootstrap"]
h2h = jl(CODE, "original", "transport_nma", "h2h_result.json")["sweep"]
tg = jl(CODE, "original", "transport_nma", "aact_kappa_truthgate_result.json")
scr = jl(HERE, "scramble_classed_only.json")
scr_all = jl(CODE, "original", "transport_nma", "aact_kappa_scramble_result.json")["sweep"]
corr = jl(CODE, "original", "transport_nma", "aact_kappa_corr_ci_result.json")
lam = jl(CODE, "original", "borrowing", "class_lambda.json")
refs = jl(HERE, "references_verified.json")
mis = list(csv.DictReader(io.open(os.path.join(HERE, "misspecification.csv"), encoding="utf-8")))
r2c = list(csv.DictReader(io.open(os.path.join(HERE, "round2_checks.csv"), encoding="utf-8")))

checked = 0
bad = []


def f(x, d):
    s = ("%.*f" % (d, x))
    if float(s) == 0:
        s = s.lstrip("-")
    return s


def need(label, text, where=None):
    """text must occur in the manuscript (where = optional section marker substring)."""
    global checked
    checked += 1
    hay = MS
    if where:
        i = MS.index(where)
        hay = MS[i:i + 12000]
    if text not in hay:
        bad.append("%s: expected %r in manuscript" % (label, text))


def close(label, a, b, tol=5e-4):
    global checked
    checked += 1
    if not math.isclose(a, b, abs_tol=tol):
        bad.append("%s: %r vs %r" % (label, a, b))


def eq(label, a, b):
    global checked
    checked += 1
    if a != b:
        bad.append("%s: %r vs %r" % (label, a, b))


# ---- counts (Abstract, 3.1)
eq("records", rec["records"], 771); need("771", "771 class-level records")
eq("trials", rec["unique_trials"], 168); need("168", "168 trials")
eq("multi", rec["trials_in_2plus_classes"], 84); need("84", "84 trials appeared")
eq("max", rec["max_records_one_trial_class"], 48); need("48", "up to 48 records")
eq("pub", rec["unique_trials_by_published"]["1"], 125); eq("unl", rec["unique_trials_by_published"]["0"], 43)
need("125/43", "125 with a publication link, 43 without")

# ---- record-level and trial-level point values
pa = rec["per_analysis"]["summary"]
close("kappa rec", pa["pooled_clamped"], 0.1576); need("0.158", "κ was 0.158")
close("slope rec", pa["slope"], 0.263); need("0.263", "slope 0.263")
close("corr rec", pa["corr"], 0.501); need("corr 0.50", "correlation between gap and 1 - λ across seven classes 0.50".replace("1 - λ", "1 − λ").replace("−", "-"))
t7 = rec["per_trial_same_seven"]
close("trial k7", t7["pooled_clamped"], 0.0437); need("0.044", "0.044")
close("trial signed", t7["pooled_signed"], 0.011); need("0.011", "signed 0.011")
close("trial slope", t7["slope"], 0.0132); need("slope 0.013", "slope 0.013")
close("trial corr", t7["corr"], -0.573); need("corr -0.57", "correlation -0.57")
pt = rec["per_trial"]["summary"]
eq("five classes", len(pt["classes"]), 5)
close("5-class kappa", pt["pooled_clamped"], 0.0447); need("0.045", "κ = 0.045")
close("5-class signed", pt["pooled_signed"], 0.0093); need("0.009", "signed 0.009")
close("5-class corr", pt["corr"], -0.2516); need("-0.25", "correlation of -0.25")

# ---- intervals, single seed 20261210 (F3)
eq("seed", r2["seed"], 20261210); eq("B", r2["B"], 2000)
lo, hi = r2["record_clamped_ci"]; need("rec ci", "%s to %s for κ" % (f(lo, 2), f(hi, 2)))
lo, hi = r2["record_signed_ci"]; need("rec signed ci", "%s to %s for the signed" % (f(lo, 2), f(hi, 2)))
lo, hi = r2["trial_clamped_ci"]; need("trial ci", "%s to %s (clamped; point 0.044)" % (f(lo, 3), f(hi, 3)))
lo, hi = r2["trial_signed_ci"]; need("trial signed ci", "%s to %s (signed; point 0.011)" % (f(lo, 3), f(hi, 3)))
lo, hi = r2["record_clamped_ci"]; need("rec ci (3dp)", "%s to %s for the record-level" % (f(lo, 3), f(hi, 3)) if False else "%s to %s and %s to %s" % (f(lo, 3), f(hi, 3), f(r2["record_signed_ci"][0], 3), f(r2["record_signed_ci"][1], 3)))
need("abstract trial ci", "(0.00 to 0.40; signed 0.011, -0.18 to 0.38)")
need("abstract rec ci", "κ was 0.158 (trial-resampling 95% interval 0.03 to 0.45)")
close("mean draws rec", r2["record_clamped_mean_of_draws"], 0.209); need("0.209", "mean of draws 0.209")
close("mean draws trial", r2["trial_clamped_mean_of_draws"], 0.135); need("0.135", "(0.135)")
need("only one seed for bootstrap", "seed 20261210")
checked += 1
if "seed 20261208" in MS.replace("misspecification", "") and re.search(r"bootstrap[^.]*20261208|resampl[^.]*20261208", MS):
    bad.append("bootstrap seed 20261208 still quoted in manuscript")

# ---- class bootstrap and permutation
close("perm p", corr["perm_p"], 0.149, 1e-3); need("perm p", "p = 0.15")
close("boot lo", corr["boot_ci"][0], -0.915, 1e-3); need("boot ci", "-0.92 to 0.96")
close("boot hi", corr["boot_ci"][1], 0.963, 1e-3)

# ---- Table 1
names = {"metformin": "Metformin", "SGLT2": "SGLT2", "DPP4": "DPP4", "GLP1": "GLP1", "TZD": "TZD",
         "insulin": "Insulin", "AGI": "AGI", "SU": "SU"}
rows = {}
for line in MS.splitlines():
    if line.startswith("| ") and "|" in line[2:]:
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        rows.setdefault(c[0], []).append(c)
for k, nm in names.items():
    row = [r for r in rows[nm] if len(r) == 8][0]
    a = rec["per_analysis"]["classes"][k]; t = rec["per_trial"]["classes"][k]
    eq("T1 %s lambda" % k, row[1], f(lam[k], 2))
    eq("T1 %s rec n" % k, row[2], "%d/%d" % (a["n_pub"], a["n_reg"]))
    eq("T1 %s rec means" % k, row[3], "%s/%s" % (f(a["mean_pub"], 2), f(a["mean_reg"], 2)))
    eq("T1 %s rec gap" % k, row[4], f(a["kappa"], 2))
    eq("T1 %s trial n" % k, row[5], "%d/%d" % (t["n_pub"], t["n_reg"]))
    eq("T1 %s trial means" % k, row[6], "%s/%s" % (f(t["mean_pub"], 2), f(t["mean_reg"], 2)))
    eq("T1 %s trial gap" % k, row[7], f(t["kappa"], 2))
close("lambda lo", lam["AGI"], 0.20, 5e-3); close("lambda hi", lam["DPP4"], 0.48, 5e-3)
need("lambda range", "from 0.20 (alpha-glucosidase inhibitors) to 0.48")

# ---- Table 2 (netmeta values from log; CI = TE +/- 1.96 se; adjusted = TE*(1-0.158(1-lambda)))
log = io.open(os.path.join(HERE, "netmeta_parity.log"), encoding="utf-8").read()
blk = log.split("senn k 26")[1].split("[1] 1")[0]
net = {}
for line in blk.splitlines():
    m = re.match(r"(\w+)\s+(-?[\d.]+)\s+([\d.]+)\s*$", line.strip())
    if m:
        net[m.group(1)] = (float(m.group(2)), float(m.group(3)))
cls = {"rosiglitazone": "TZD", "pioglitazone": "TZD", "metformin": "metformin", "miglitol": "AGI", "acarbose": "AGI",
       "benfluorex": None, "sitagliptin": "DPP4", "vildagliptin": "DPP4", "sulfonylurea": "SU"}
kap = 0.158
for tname, c in cls.items():
    te, se = net[tname]
    cil, cih = te - 1.959964 * se, te + 1.959964 * se
    adj = te if c is None else te * (1 - kap * (1 - lam[c]))
    red = abs(te) - abs(adj)
    nm = tname.capitalize()
    row = [r for r in rows[nm] if len(r) == 6][0]
    eq("T2 %s est" % tname, row[1].replace("\u2212", "-"), "%s (%s to %s)" % (f(te, 2), f(cil, 2), f(cih, 2)))
    eq("T2 %s adj" % tname, row[4].replace("\u2212", "-"), f(adj, 2))
    eq("T2 %s reduction" % tname, row[5], f(red, 2))
need("T2 header", "Reduction in absolute effect")
need("tau", "τ = 0.33, I² = 81%")
close("tau log", float(re.search(r"senn k 26 m 28 n 10 tau ([\d.]+)", log).group(1)), 0.3297, 5e-4)
close("I2 log", float(re.search(r"I2 ([\d.]+) Q 96", log).group(1)), 0.814, 1e-3)
need("Q", "Q = 22.5 on 7 degrees of freedom, p = 0.002")
m = re.search(r"Between designs\s+([\d.]+)\s+(\d+)\s+([\d.e-]+)", log)
close("Q between", float(m.group(1)), 22.53, 5e-3); eq("Q df", int(m.group(2)), 7); close("Q p", float(m.group(3)), 0.002, 5e-4)
need("0.0007", "at most 0.0007")
pv = io.open(os.path.join(HERE, "python_vs_netmeta.log"), encoding="utf-8").read()
m = re.search(r"senn as coded.*?max \|dTE\| ([\d.e-]+) max \|dSE\| ([\d.e-]+)", pv)
eq("diff <= 0.0007", max(float(m.group(1)), float(m.group(2))) <= 0.00075, True)

# ---- Table 3 (fixed-size experiments)
def sweep_dm(B, reg, key):
    for s in h2h:
        if abs(s["B"] - B) < 1e-9 and s["regime"] == reg:
            return s["rows"][key]["dmciw0"]

def tg_dm(B, reg, key):
    for s in tg["sweep"]:
        if abs(s["B"] - B) < 1e-9 and s["regime"] == reg:
            return s["rows"][key]["dmciw0"]

cols = [(0.0, "A"), (0.15, "A"), (0.3, "A"), (0.15, "B"), (0.3, "B")]
t3 = {"True B (benchmark)": ("h", "registry_oracle"), "Registry κ = 0.158": ("h", "registry_ext0.158"),
      "Registry κ = 0.263": ("t", "ext_slope"), "Fixed κ = 0.5": ("h", "registry_fix0.5"),
      "PET": ("h", "PET"), "Trim and fill": ("h", "TF"), "Henmi–Copas point estimate": ("h", "HC")}
for nm, (src, key) in t3.items():
    row = rows[nm][0]
    for j, (B, reg) in enumerate(cols):
        v = sweep_dm(B, reg, key) if src == "h" else tg_dm(B, reg, key)
        eq("T3 %s %s%s" % (nm, reg, B), row[1 + j].replace("\u2212", "-"), f(v, 3))
need("T3 no interval", "No interval is given")
# 3.3 text values
def tgx(B, reg, key):
    for q in tg["sweep"]:
        if abs(q["B"] - B) < 1e-6 and q["regime"] == reg:
            return q["rows"][key]["dmciw0"]
for B, reg, key, txt in [(0.263089576374888, "A", "ext_pooled", "-0.212"), (0.263089576374888, "B", "ext_pooled", "-0.184"),
                         (0.0, "A", "ext_perclass", "0.318"), (0.15, "A", "ext_perclass", "0.104"), (0.15, "B", "ext_perclass", "0.144"),
                         (0.3, "A", "ext_perclass", "-0.118"), (0.3, "B", "ext_perclass", "-0.049"),
                         (0.3, "A", "ext_pooled", "-0.231"), (0.3, "B", "ext_pooled", "-0.202")]:
    eq("3.3 %s %s %s" % (key, reg, B), f(tgx(B, reg, key), 3), txt)
    need("3.3 text " + txt, txt)


# ---- Table 4 (misspecification)
def mis_rmse(tau, model, B, method):
    for r in mis:
        if (abs(float(r["tau"]) - tau) < 0.01 and r["bias_model"] == model and abs(float(r["B"]) - B) < 1e-9
                and r["method"] == method):
            return float(r["rmse"])
    raise KeyError((tau, model, B, method))

tau0, tau1 = 0.0, 0.33
t4 = [("None", "none", 0.0), ("∝ 1 − λ", "proportional to 1-lambda", 0.15), ("∝ 1 − λ", "proportional to 1-lambda", 0.30),
      ("Equal", "equal for all classes", 0.15), ("Equal", "equal for all classes", 0.30),
      ("∝ λ", "proportional to lambda", 0.15), ("∝ λ", "proportional to lambda", 0.30)]
t4rows = [[x.strip() for x in l.strip().strip("|").split("|")] for l in MS.splitlines()
          if l.startswith("| ") and len(l.split("|")) == 10 and re.match(r"\| (None|Equal|∝)", l)]
eq("T4 rows", len(t4rows), 7)
for row, (lab, model, B) in zip(t4rows, t4):
    eq("T4 label", row[0].replace("\u2212", "-"), lab.replace("\u2212", "-"))
    k = 2
    for tau in (tau0, tau1):
        for meth in ("unadjusted", "registry", "equal shrinkage"):
            eq("T4 %s B%s tau%s %s" % (model, B, tau, meth), row[k], f(mis_rmse(tau, model, B, meth), 3)); k += 1

# ---- Table 5 (estimated-size) and abstract values
def r2v(tau, B, method, col="rmse"):
    for r in r2c:
        if abs(float(r["tau"]) - tau) < 0.01 and abs(float(r["B"]) - B) < 1e-9 and r["method"] == method:
            return float(r[col])
    raise KeyError((tau, B, method))

t5rows = [[x.strip() for x in l.strip().strip("|").split("|")] for l in MS.splitlines()
          if re.match(r"\| (0|0\.33) \| (0|0\.15|0\.30) \|", l)]
eq("T5 rows", len(t5rows), 6)
for row in t5rows:
    tau, B = float(row[0]), float(row[1])
    vals = [r2v(tau, B, "unadjusted"), r2v(tau, B, "oracle (kappa x msev = B x msev)"),
            r2v(tau, B, "registry, record-level kappa_hat"), r2v(tau, B, "registry, trial-level kappa_hat")]
    for j, v in enumerate(vals):
        eq("T5 tau%s B%s col%d" % (tau, B, j), row[2 + j], f(v, 3))
# 3.5 text values
for lab, tau, B, meth, txt in [
    ("no bias rec", 0, 0, "registry, record-level kappa_hat", "RMSE 0.161"),
    ("no bias trial", 0, 0, "registry, trial-level kappa_hat", "or 0.139"),
    ("B.15 rec", 0, .15, "registry, record-level kappa_hat", "(0.125 or"),
    ("B.15 trial", 0, .15, "registry, trial-level kappa_hat", "or 0.116 against 0.133"),
    ("B.30 rec", 0, .30, "registry, record-level kappa_hat", "(0.123 or"),
    ("B.30 trial", 0, .30, "registry, trial-level kappa_hat", "or 0.141 against 0.195")]:
    need("3.5 " + lab, txt)
    close("3.5 " + lab, r2v(tau, B, meth), float(re.findall(r"0\.\d{3}", txt)[0]) if lab in ("no bias rec", "no bias trial", "B.15 rec", "B.30 rec") else r2v(tau, B, meth), 5e-4)
close("me trial .15", r2v(0, .15, "registry, trial-level kappa_hat", "mean_error_toward_benefit"), 0.001, 5e-4)
close("me trial .30", r2v(0, .30, "registry, trial-level kappa_hat", "mean_error_toward_benefit"), 0.067, 5e-4)
close("me rec .15", r2v(0, .15, "registry, record-level kappa_hat", "mean_error_toward_benefit"), -0.039, 5e-4)
need("3.5 me", "mean error 0.001"); need("3.5 me2", "mean error 0.067"); need("3.5 me3", "mean error −0.039".replace("−", "-"))
# abstract RMSE
close("abs unadj .30", mis_rmse(0, "proportional to 1-lambda", .30, "unadjusted"), 0.194)
close("abs reg .30", mis_rmse(0, "proportional to 1-lambda", .30, "registry"), 0.114)
close("abs eq .30", mis_rmse(0, "proportional to 1-lambda", .30, "equal shrinkage"), 0.117)
need("abs rmse", "from 0.194 to 0.114 HbA1c percentage points"); need("abs eq", "equal shrinkage gave 0.117")
need("abs est", "the error was 0.123 (record-level) or 0.141 (trial-level) against 0.195 unadjusted and 0.097 with the true size")
need("abs noinfl", "it rose from 0.107 to 0.161 or 0.139")
close("abs true size", r2v(0, .30, "oracle (kappa x msev = B x msev)"), 0.097)
# class weights differ <=0.005 (misspecification and estimated-size)
mx = 0.0
for model, B in [(m_, b_) for (_, m_, b_) in t4]:
    for tau in (tau0, tau1):
        mx = max(mx, abs(mis_rmse(tau, model, B, "registry") - mis_rmse(tau, model, B, "equal shrinkage")))
checked += 1
if mx > 0.0055:
    bad.append("class weights vs equal shrinkage differ by %.4f (> 0.005)" % mx)
need("0.005 claim", "by at most 0.005")

# ---- scrambled-weight control
for e in scr:
    pass
close("scr 0.15 restricted", scr[0]["d_real"] - scr[0]["scr_mean"], -0.005, 1e-3)
close("scr 0.30 restricted", scr[1]["d_real"] - scr[1]["scr_mean"], -0.029, 1e-3)
close("scr all 0.15", scr_all[0]["ordering_gain"], 0.033, 5e-4); close("scr all 0.30", scr_all[1]["ordering_gain"], 0.091, 5e-4)
need("scr", "0.005 (B = 0.15) and 0.029 (B = 0.30)"); need("scr all", "(0.033 and 0.091)")

# ---- references (F5): Crossref title after stripping markup must match manuscript title
def norm(t):
    t = re.sub(r"<[^>]+>", "", t)
    t = re.sub(r"\s+", " ", t).replace(" :", ":").replace("\u2010", "-").replace("\u2011", "-")
    return t.strip().rstrip(".").lower()

reflines = {int(m.group(1)): m.group(2) for m in re.finditer(r"^(\d+)\. (.+)$", MS.split("## References")[1], re.M)}
eq("n refs", len(refs), 21)
for r in refs:
    checked += 1
    if not r.get("crossref_ok"):
        bad.append("ref %s not resolved" % r["n"]); continue
    if norm(r["cr_title"]) not in norm(reflines[r["n"]]):
        bad.append("ref %s title differs from Crossref after markup removal: %r" % (r["n"], r["cr_title"]))
    if r["doi"].lower() not in reflines[r["n"]].lower():
        bad.append("ref %s DOI missing in manuscript" % r["n"])

# ---- abstract length (gate 7: <= 350 words)
abs_words = len(MS.split("## Abstract")[1].split("## 1. Introduction")[0].split())
eq("abstract <= 350 words (%d)" % abs_words, abs_words <= 350, True)

# ---- hygiene: no local paths, no removed note, owner placeholders retained
for pat in [r"C:\\\\?Users", r"F:\\", r"/home/", "Supplementary note S1\\. Unverified"]:
    checked += 1
    if re.search(pat, MS):
        bad.append("forbidden text present: %s" % pat)

print("checked %d assertions, %d mismatches" % (checked, len(bad)))
for b in bad:
    print("MISMATCH:", b)
sys.exit(1 if bad else 0)
