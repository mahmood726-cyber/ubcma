"""Check the revised paper against saved results. Usage: python -B verify_numbers.py
1. manuscript.md and supplement.md equal a fresh render of their sources (every templated result comes
   from a saved file).
2. Numbers typed directly into the sources are only design constants (listed below).
3. Headline and table values are recomputed from the per-repeat files by separate code.
4. Statements made in words are tested.
Writes ../results/verify_numbers.log; exit code 1 on any mismatch."""
import hashlib, re, sys
from pathlib import Path
import numpy as np, pandas as pd

sys.dont_write_bytecode = True
RUN = Path(__file__).resolve().parent
CODE = RUN.parent
PAPER = CODE.parent
RES = CODE / "results"
REF = RES / "referee"
sys.path[:0] = [str(CODE / "paper"), str(RUN)]
import paper_build as PB  # noqa: E402
import heldout  # noqa: E402

out, bad, unverifiable = [], 0, 0


def chk(name, ok, detail=""):
    global bad
    bad += (not ok)
    out.append(f"{'OK      ' if ok else 'MISMATCH'} {name} {detail}")


def near(name, claimed, actual, tol):
    chk(name, abs(claimed - actual) <= tol, f"text {claimed} vs recomputed {actual:.5f}")


ms = (PAPER / "manuscript.md").read_text(encoding="utf-8")
supp = (PAPER / "supplement.md").read_text(encoding="utf-8")

# ---- 1. render
new_ms, new_supp, order = PB.render()
chk("manuscript equals fresh render", new_ms == ms)
chk("supplement equals fresh render", new_supp == supp)
n_expr = 0
# ---- 2. typed numbers (design constants, software versions, identifiers)
ALLOWED = set("""0 0.0 0.02 0.05 0.06 0.08 0.1 0.10 0.12 0.15 0.2 0.22 0.25 0.28 0.3 0.35 0.4 0.5 0.60 0.75 0.8 0.9
0.94 0.96 1 1.96 2 2.5 3 4 4.30 5 6 8 9 10 12 12.7 16 17 20 24 25 36 40 54 58 60 64 80 88 95 96 100 144 199 300
1000 2026 0.005 0.025 0.19 1.5 1.6 11 3.13.13 2.4.6 1.17.1 2.3.3 4.6.0 5.0.1 0.2.8 256 132 150 250
101 103 104 321 33 4.0.0""".split())  # last line: stopped-run counts (checked against results/referee/stopped_17dec) and the RoBMA version
for name in ("manuscript_source.md", "supplement_source.md"):
    src = (CODE / "paper" / name).read_text(encoding="utf-8")
    n_expr += len(re.findall(r"\{\{.+?\}\}", src))
    bare = re.sub(r"\{\{.+?\}\}|\[@[\w,]+\]|`[^`]*`|\(figures/[^)]*\)|ORCID: [\d-]+|1e-10", " ", src)
    bare = re.sub(r"\b(?:S|Table |Figure |SHA-)\d+", " ", bare)
    found = re.findall(r"(?<![\w.])\d+(?:\.\d+)*(?![\w])", bare)
    extra = sorted({x for x in found if x not in ALLOWED})
    chk(f"typed numbers in {name} are design constants", not extra, str(extra))

# ---- 3. independent recomputation
CELLS = heldout.grid()
SEL = [i for i, c in enumerate(CELLS) if c["mechanism"] != "none"]


def raw(folder, cells):
    fr = [pd.read_csv(f) for i in cells for f in sorted((RES / "heldout2" / folder / f"cell_{i:03d}").glob("block_*.csv"))]
    return pd.concat(fr, ignore_index=True)


d = pd.concat([raw("amended", SEL), raw("shared", [i for i in range(96) if i not in SEL])], ignore_index=True)


def arm(mode, p):
    b = pd.concat([pd.read_csv(f) for f in sorted((REF / f"ubcma_{mode}").glob("part_*.csv"))])
    b = b[((b.gen == "amended") & b.cell.isin(SEL)) | (b.gen == "shared")]
    return pd.DataFrame(dict(cell=b.cell, rep=b.rep, true_mu=b.true_mu, mu_hat=b[f"{p}_mu"], ci_low=b[f"{p}_lo"],
                             ci_high=b[f"{p}_hi"], converged=b[f"{p}_conv"]))


M = {m: g.drop(columns="method") for m, g in d.groupby("method")}
M.update(auto_blind=arm("blind", "a"), ubcma_blind=arm("blind", "u"), auto_noisy=arm("noisy", "a"),
         ubcma_noisy=arm("noisy", "u"))
r_pkg = pd.concat([pd.read_csv(f) for f in sorted((REF / "r_comparators").glob("r_*.csv"))])
cop = pd.read_csv(REF / "copas_reps.csv").assign(method="copas_shi")
truth = M["reml_hksj"][["cell", "rep", "true_mu"]]
lim = pd.read_csv(REF / "limit_reps.csv").assign(method="limitmeta")
for m, g in pd.concat([r_pkg, cop, lim]).groupby("method"):
    M[m] = g.drop(columns="method").merge(truth, on=["cell", "rep"])
for k in ("auto_blind", "auto_noisy", "puni_star", "selmodel", "trimfill_re", "copas_shi"):
    chk(f"{k}: one row per data set", not M[k].duplicated(["cell", "rep"]).any(), f"{len(M[k])} rows")
chk("data set counts", len(M["auto_blind"]) == 96000 and len(M["auto_noisy"]) == 9600 and len(M["puni_star"]) == 9600
    and len(M["copas_shi"]) == 2400 and len(M["limitmeta"]) == 9600)


def ok_rows(f):
    f = f[f.converged.astype(float) == 1]
    return f[np.isfinite(f.mu_hat) & np.isfinite(f.ci_low) & np.isfinite(f.ci_high)]


def stats(f):
    f = ok_rows(f)
    err = f.mu_hat - f.true_mu
    w = f.ci_high - f.ci_low
    cov = ((f.ci_low <= f.true_mu) & (f.true_mu <= f.ci_high)).astype(float)
    sc = w + 40 * ((f.ci_low - f.true_mu).clip(lower=0) + (f.true_mu - f.ci_high).clip(lower=0))
    g = pd.DataFrame(dict(cell=f.cell, sq=err ** 2, err=err, cov=cov, w=w, sc=sc)).groupby("cell").mean().mean()
    return dict(rmse=np.sqrt(g.sq), bias=g.err, cov=100 * g["cov"], width=g.w, score=g.sc)


def devfactors(method="adaptshrink_auto"):
    rows = []
    for name in ("v1", "c2", "l2"):
        x = pd.read_csv(RES / "orig_grids_corrected" / f"{name}.csv")
        x["scen"] = name + x[["mu", "tau", "k", "mechanism", "strength", "outcome"]].astype(str).agg("|".join, axis=1)
        rows.append(x[x.method.isin([method, "reml_hksj"])])
    x = ok_rows(pd.concat(rows))
    a = x[x.method == method].set_index(["scen", "rep"])
    r = x[x.method == "reml_hksj"].set_index(["scen", "rep"])
    j = r.join(a, rsuffix="_a", how="inner")
    g = pd.DataFrame(dict(r=j.mu_hat, a=j.mu_hat_a, w=j.ci_high - j.ci_low, wa=j.ci_high_a - j.ci_low_a)) \
        .groupby(level="scen").mean().mean()
    return g.a / g.r, g.wa / g.w


c, f = devfactors()
near("shrinkage factor", float(PB.f3(PB.C("c"))), c, 0.0006)
near("width factor", float(PB.f3(PB.C("f"))), f, 0.0006)
re_ = M["reml_hksj"]
half = (re_.ci_high - re_.ci_low) / 2
M["shrunk_reml_dev"] = re_.assign(mu_hat=c * re_.mu_hat, ci_low=c * re_.mu_hat - f * half, ci_high=c * re_.mu_hat + f * half)


def width_matched(target, shrink):
    t = ok_rows(M[target])[["cell", "rep", "mu_hat", "ci_low", "ci_high"]]
    j = re_.merge(t, on=["cell", "rep"], suffixes=("", "_m"))
    g = pd.DataFrame(dict(cell=j.cell, r=j.mu_hat, m=j.mu_hat_m, w=j.ci_high - j.ci_low, wm=j.ci_high_m - j.ci_low_m)) \
        .groupby("cell").mean()
    k = g.m.mean() / g.r.mean() if shrink else 1.0
    h = (j.ci_high - j.ci_low) / 2 * j.cell.map(g.wm / g.w)
    return k, j.assign(mu_hat=k * j.mu_hat, ci_low=k * j.mu_hat - h, ci_high=k * j.mu_hat + h)[re_.columns]


M["reml_matched"] = width_matched("adaptshrink_auto", False)[1]
byname = {v: k for k, v in PB.NAMES.items()}


def table(text, label):
    lines = text.split("\n")
    i = next(k for k, l in enumerate(lines) if l.startswith(f"**{label}."))
    rows = []
    for l in lines[i + 1:]:
        if l.startswith("|"):
            rows.append([x.strip() for x in l.strip().strip("|").split("|")])
        elif rows:
            break
    return rows[2:]


num = lambda s: float(s.split("(")[0].replace(",", "").replace("+", ""))
for text, label, reps in ((ms, "Table 3", 1000), (ms, "Table 7", 100), (supp, "Table S6", 100), (supp, "Table S7", 25)):
    for row in table(text, label):
        e = byname[row[0]]
        s = stats(M[e][M[e].rep < reps])
        for col, key, tol in ((2, "bias", 0.0006), (3, "rmse", 0.0006), (4, "cov", 0.06), (5, "width", 0.0006), (6, "score", 0.006)):
            near(f"{label} {row[0]} {key}", num(row[col]), s[key], tol)
# checks against widened and against shrunk-and-widened REML (Table 1, established methods; Table 6, variants)
n_checks, gain = 0, {}
for label in ("Table 1", "Table 6"):
    for row in table(ms, label):
        e = byname[row[0]]
        keys = ok_rows(M[e])[["cell", "rep"]]
        k, twin = width_matched(e, True)
        _, wide = width_matched(e, False)
        a = stats(M[e].merge(twin[["cell", "rep"]], on=["cell", "rep"]))
        b = stats(twin.merge(keys, on=["cell", "rep"]))
        w = stats(wide.merge(keys, on=["cell", "rep"]))
        r0 = stats(re_.merge(keys, on=["cell", "rep"]))
        near(f"{label} {row[0]} data sets", num(row[1]), len(keys), 0.5)
        near(f"{label} {row[0]} factor", num(row[12]), k, 0.006)
        for col, val, tol in ((2, a["cov"], 0.06), (3, w["cov"], 0.06), (4, b["cov"], 0.06), (5, a["rmse"], 0.0006),
                              (6, r0["rmse"], 0.0006), (7, b["rmse"], 0.0006), (9, a["score"], 0.006),
                              (10, w["score"], 0.006), (11, b["score"], 0.006)):
            near(f"{label} {row[0]} col{col}", num(row[col]), val, tol)
        chk(f"words: {row[0]} has larger RMSE than its shrunk REML", a["rmse"] > b["rmse"])
        if label == "Table 1":
            gain[e] = (a["cov"] - w["cov"], a["cov"] - b["cov"])
        n_checks += 1
chk("Table 1 and Table 6 rows", n_checks == 14, str(n_checks))
chk("words: only the two trim-and-fill forms cover 2 points more than widened REML",
    {e for e, g in gain.items() if g[0] >= 2} == {"trim_and_fill", "trimfill_re"}, str(gain))
chk("words: PET-PEESE and p-uniform* at least 2 points less than widened REML",
    {e for e, g in gain.items() if g[0] <= -2} == {"pet_peese", "puni_star"})
chk("words: none covers 2 points more than shrunk-and-widened REML", all(g[1] < 2 for g in gain.values()))
# Table 2: both factors from the development simulations
for row in table(ms, "Table 2"):
    e = byname[row[0]]
    dc, df_ = devfactors(e)
    h = (re_.ci_high - re_.ci_low) / 2
    t = re_.assign(mu_hat=dc * re_.mu_hat, ci_low=dc * re_.mu_hat - df_ * h, ci_high=dc * re_.mu_hat + df_ * h)
    keys = ok_rows(M[e])[["cell", "rep"]]
    a, b = stats(M[e]), stats(t.merge(keys, on=["cell", "rep"]))
    near(f"Table 2 {row[0]} factor", num(row[2]), dc, 0.006)
    for col, val, tol in ((3, a["rmse"], 0.0006), (4, b["rmse"], 0.0006), (6, a["cov"], 0.06), (7, b["cov"], 0.06),
                          (8, a["score"], 0.006), (9, b["score"], 0.006)):
        near(f"Table 2 {row[0]} col{col}", num(row[col]), val, tol)
    chk(f"words: Table 2 {row[0]} larger RMSE, not 2 points more coverage", a["rmse"] > b["rmse"] and a["cov"] - b["cov"] < 2)
S = {e: stats(M[e]) for e in ("adaptshrink_auto", "reml_hksj", "reml_matched", "shrunk_reml_dev", "auto_blind")}
a = ms.split("## Abstract")[1].split("**Keywords")[0]
for label, val, fmt in (("AS coverage", S["adaptshrink_auto"]["cov"], "{:.1f}%"), ("REML coverage", S["reml_hksj"]["cov"], "{:.1f}%"),
                        ("widened coverage", S["reml_matched"]["cov"], "{:.1f}%"), ("AS rmse", S["adaptshrink_auto"]["rmse"], "{:.3f}"),
                        ("REML rmse", S["reml_hksj"]["rmse"], "{:.3f}"), ("shrunk rmse", S["shrunk_reml_dev"]["rmse"], "{:.3f}"),
                        ("blind coverage", S["auto_blind"]["cov"], "{:.1f}%")):
    chk(f"abstract contains recomputed {label}", fmt.format(val) in a, fmt.format(val))

# ---- arm with negative and large effects, recomputed from its per-repeat files
import reverse_arm as RA  # noqa: E402
RC = RA.grid()
rv = pd.concat([pd.read_csv(f) for f in sorted((RES / "reverse").glob("cell_*/block_*.csv"))
                if int(f.stem[6:]) < 150 // RA.BLOCK], ignore_index=True)
chk("reverse arm: 132 settings, 150 repeats each", len(RC) == 132 and rv[["cell", "rep"]].drop_duplicates().shape[0] == 132 * 150)
RVM = {m: g[["cell", "rep", "true_mu", "mu_hat", "ci_low", "ci_high", "converged"]] for m, g in rv.groupby("method")}
rre = RVM["reml_hksj"].sort_values(["cell", "rep"]).reset_index(drop=True)
ras = RVM["adaptshrink_auto"].sort_values(["cell", "rep"]).reset_index(drop=True)
chk("reverse arm: REML and AS-auto usable on every data set", len(ok_rows(rre)) == len(rre) and len(ok_rows(ras)) == len(ras))
half = (rre.ci_high - rre.ci_low) / 2
ratio = (ras.ci_high - ras.ci_low).groupby(ras.cell).mean() / (rre.ci_high - rre.ci_low).groupby(rre.cell).mean()
wh = half * rre.cell.map(ratio)
RVM["reml_matched"] = rre.assign(ci_low=rre.mu_hat - wh, ci_high=rre.mu_hat + wh)
RVM["shrunk_reml_dev"] = rre.assign(mu_hat=c * rre.mu_hat, ci_low=c * rre.mu_hat - f * half, ci_high=c * rre.mu_hat + f * half)
rvs = {(lv, m): stats(g[g.cell.isin([i for i, x in enumerate(RC) if x["mu"] == lv])]) for m, g in RVM.items() for lv in (-0.5, -0.3, 0.8)}
for row in table(ms, "Table 9"):
    e = byname[row[0]] if row[0] in byname else {"REML, widened to AS-auto width": "reml_matched", "REML, shrunk and widened": "shrunk_reml_dev"}[row[0]]
    for i, lv in enumerate((-0.5, -0.3, 0.8)):
        near(f"Table 9 {row[0]} rmse {lv}", num(row[1 + i]), rvs[lv, e]["rmse"], 0.0006)
        near(f"Table 9 {row[0]} bias {lv}", num(row[4 + i]), rvs[lv, e]["bias"], 0.0006)
        near(f"Table 9 {row[0]} coverage {lv}", num(row[7 + i]), rvs[lv, e]["cov"], 0.06)
chk("words: widened REML covers more than AS-auto at all three effects",
    all(rvs[lv, "reml_matched"]["cov"] > rvs[lv, "adaptshrink_auto"]["cov"] for lv in (-0.5, -0.3, 0.8)))
chk("words: AS-auto RMSE within 0.005 of REML at each effect",
    all(abs(rvs[lv, "adaptshrink_auto"]["rmse"] - rvs[lv, "reml_hksj"]["rmse"]) <= 0.005 for lv in (-0.5, -0.3, 0.8)))
chk("words: shrunk REML vs AS-auto RMSE larger at -0.5, about the same at -0.3, smaller at 0.8",
    rvs[-0.5, "shrunk_reml_dev"]["rmse"] - rvs[-0.5, "adaptshrink_auto"]["rmse"] >= 0.005
    and abs(rvs[-0.3, "shrunk_reml_dev"]["rmse"] - rvs[-0.3, "adaptshrink_auto"]["rmse"]) < 0.005
    and rvs[0.8, "adaptshrink_auto"]["rmse"] - rvs[0.8, "shrunk_reml_dev"]["rmse"] >= 0.005)
rp = pd.read_csv(REF / "reverse_paired.csv", dtype={"level": str})
x = rp[(rp.benchmark == "dev_fixed") & (rp.level != "all") & (rp.method != "adaptshrink_auto")]
chk("words: no other method at least 0.005 below its shrunk REML in the added arm", (x.d_rmse > -0.005).all(), f"min {x.d_rmse.min():.4f}")

# ---- 4. statements in words
st = pd.read_csv(REF / "strata.csv", dtype={"level": str})
st = st[(st.gen == "amended") & (st.stratum != "quality_mechanism")]
t = st.pivot_table(index=["stratum", "level"], columns="estimator", values="rmse", aggfunc="first")
wins = [i for i in t.index if t.loc[i, "adaptshrink_auto"] < t.loc[i, "shrunk_reml_dev"]]
chk("AS-auto RMSE below shrunk REML only at tau 0.05", wins == [("tau", "0.05")], str(wins))
sens = pd.read_csv(REF / "shrink_sensitivity.csv")
chk("factors 0.60-0.94 beat AS-auto, 0.96 does not",
    (sens[sens.c <= 0.945].rmse < S["adaptshrink_auto"]["rmse"]).all() and (sens[sens.c >= 0.955].rmse > S["adaptshrink_auto"]["rmse"]).all())
bm = pd.read_csv(REF / "benchmarks.csv")
chk("development-fixed factors: same direction", (bm[bm.benchmark == "dev_fixed"].d_rmse > 0).all())
p = pd.read_csv(REF / "paired.csv")
x = p[(p.set == "all") & (p["first"] == "adaptshrink_auto") & p.second.isin(["shrunk_reml_dev", "shifted_reml_method"])]
chk("shrunk and shifted REML beat AS-auto RMSE in both generators", (x.d_rmse > 0).all() and len(x) == 4)
for key in ("rmse", "cov"):
    s100 = {e: stats(M[e][M[e].rep < 100])[key] for e in ("adaptshrink_auto", "auto_noisy", "auto_blind")}
    lo, hi = sorted([s100["adaptshrink_auto"], s100["auto_blind"]])
    chk(f"20% wrong ratings lie between true and none ({key})", lo <= s100["auto_noisy"] <= hi,
        str({k: round(float(v), 4) for k, v in s100.items()}))
w100 = {e: stats(M[e][M[e].rep < 100])["width"] for e in ("adaptshrink_auto", "auto_noisy")}
chk("20% wrong ratings give wider intervals than true ratings", w100["auto_noisy"] > w100["adaptshrink_auto"])
for name, rel in (("DESIGN_AMENDMENT.md", "DESIGN_AMENDMENT.md"), ("RULES.txt", "code/results/referee/RULES.txt"),
                  ("RULES_17dec.md", "RULES_17dec.md")):
    f_ = PAPER / rel
    if not f_.exists():
        # The file is not in the repository; only its SHA-256 survives in the supplement. It is NOT
        # recreated here (a recreated file would not match the recorded hash and would be invented).
        # Reported as UNVERIFIABLE: neither a pass nor a mismatch, and it makes the exit code non-zero.
        unverifiable += 1
        out.append(f"UNVERIFIABLE hash of {name} (file absent from repository; hash recorded in supplement cannot be checked)")
        continue
    chk(f"hash of {name}", hashlib.sha256(f_.read_bytes()).hexdigest() in supp)
# ---- 5. text added after the panel review of 12 December 2026
same = re_.merge(ok_rows(M["adaptshrink_auto"])[["cell", "rep", "ci_low", "ci_high"]], on=["cell", "rep"], suffixes=("", "_m"))
h_as = (same.ci_high_m - same.ci_low_m) / 2
same = same.assign(ci_low=same.mu_hat - h_as, ci_high=same.mu_hat + h_as)[re_.columns]
keys = same[["cell", "rep"]]
as_s, same_s = stats(M["adaptshrink_auto"].merge(keys, on=["cell", "rep"])), stats(same)
gain = as_s["cov"] - same_s["cov"]
near("same-width coverage gain", float(re.search(r"its estimate added ([\d.]+) points of coverage", ms).group(1)), gain, 0.06)
chk("same-width gain is material, interval score better", gain >= 2 and as_s["score"] < same_s["score"])
chk("per-setting widening matches AS-auto coverage", S["reml_matched"]["cov"] >= S["adaptshrink_auto"]["cov"] - 2)
pcur = M["p_curve"]
near("p-curve RMSE", float(re.search(r"where it did give one was ([\d.]+)", ms).group(1)), stats(pcur)["rmse"], 0.0006)
tables_1_5 = [row[0] for lab in ("Table 1", "Table 3", "Table 6") for row in table(ms, lab)]
chk("p-curve and own failed estimators absent from Tables 1, 3 and 6",
    not {PB.NAMES[x] for x in ("p_curve", "p_uniform_star", "vevea_hedges")} & set(tables_1_5))
diag = pd.read_csv(REF / "broken_diagnosis.csv").set_index("set")
for est in ("p_uniform_star", "vevea_hedges"):
    r = diag.loc[f"{est} error over 1"]
    chk(f"{est}: errors over 1 mostly with nearly every study significant", r.share_at_most_1_nonsignificant > 0.5)
    chk(f"{est}: most of the others had at most one significant study",
        r.share_at_most_1_significant / (1 - r.share_at_most_1_nonsignificant) > 0.5,
        f"{r.share_at_most_1_significant / (1 - r.share_at_most_1_nonsignificant):.3f}")


def extreme(est):
    f = ok_rows(M[est][M[est].rep < 100])
    return int(((f.mu_hat - f.true_mu).abs() > 1).sum())


counts = {e: extreme(e) for e in ("p_uniform_star", "vevea_hedges", "puni_star", "selmodel")}
chk("standard software had extreme estimates less often than our two versions (same data sets)",
    counts["puni_star"] < counts["p_uniform_star"] and counts["selmodel"] < counts["vevea_hedges"], str(counts))
chk("no-selection, no-quality-bias settings exist (so 'any bias')",
    any(c_["mechanism"] == "none" and c_["quality"] == "none" for c_ in CELLS))
am = (RUN / "amended.py").read_text(encoding="utf-8")
chk("seed statement matches the code",
    "default_rng([SEED_AMENDED, cell, rep])" in am and "OLD.SEED + i * 100000 + rep" in am
    and f"default_rng([20261209, setting, repeat])" in ms and f"{heldout.SEED} + 100000 x setting + repeat" in ms)
cm = (RUN / "common.py").read_text(encoding="utf-8")
chk("AS-gated blends estimates and half-widths with the same weights",
    "mu = (1 - g) * re[\"mu_hat\"] + g * em" in cm and "h = (1 - g) * hw + g * (eh + FB2.CALIB_A * eD)" in cm)
comp = (CODE / "src" / "ubcma" / "comparators.py").read_text(encoding="utf-8")
chk("PET-PEESE rule matches the code", "if p_val <= 0.05:" in comp and "two-sided P of 0.05 or less" in ms)
results_part = ms.split("## Results")[1].split("## Discussion")[0]
reflist = ms.split("## References")[1]
for start in ("Li J,", "ISIS-4 (", "Magnesium in Coronaries"):
    num_ = re.search(r"^(\d+)\. " + re.escape(start), reflist, re.M).group(1)
    cited_ = {x for g in re.findall(r"\[([\d,]+)\]", results_part) for x in g.split(",")}
    chk(f"reference {num_} cited in Results", num_ in cited_)
nums_ = [int(x) for x in re.findall(r"^(\d+)\. ", reflist, re.M)]
body_cited = {int(x) for g in re.findall(r"\[([\d,]+)\]", ms.split("## References")[0]) for x in g.split(",")}
chk("every listed reference is cited in the main text", set(nums_) == body_cited, str(sorted(set(nums_) ^ body_cited)))
kv = re.search(r"^(\d+)\. Kvarven", reflist, re.M).group(1)
chk("Kvarven cited for 'three corrections'", re.search(r"three corrections did not substantively improve meta-analytic estimates \[%s\]" % kv, ms) is not None)
chk("AI use stated in Methods", "An AI system (Claude, Anthropic)" in ms.split("\n## Methods")[1].split("## Results")[0])
chk("design file in code archive is identical", (PAPER / "DESIGN_AMENDMENT.md").read_bytes() == (CODE / "DESIGN_AMENDMENT.md").read_bytes())
paths = [str(p.relative_to(CODE)) for p in CODE.rglob("*") if p.suffix in (".py", ".R", ".md", ".txt", ".json", ".csv")
         and p.stat().st_size < 2_000_000 and re.search(r"[CF]:[\\/]|/Users/", p.read_text(encoding="utf-8", errors="ignore"))
         and p.name != "verify_numbers.py" and "_pre_" not in p.name]   # _pre_ copies are not published
chk("no local paths in code/", not paths, str(paths[:5]))
words = len(a.split())
chk("abstract at most 350 words", words <= 350, str(words))
body = ms.split("## Introduction")[1].split("## Statements")[0]
chk("no owner placeholders in the body", "OWNER" not in body)
# ---- 6. added after the panel review of 17 December 2026 (round 2)
methods_part = ms.split("\n## Methods")[1].split("## Results")[0]
chk("Methods: 'On all data sets' covers only methods run on all data sets",
    "three methods in our own code" in methods_part and "first 100 repeats of each setting only" in methods_part
    and not re.search(r"On all data sets:[^.]*published software", methods_part))
chk("own-code methods on all data sets, published software on subsets",
    all(len(M[e]) == 96000 for e in ("trim_and_fill", "pet_peese", "henmi_copas"))
    and all(len(M[e]) == 9600 for e in ("selmodel", "puni_star", "trimfill_re", "limitmeta")) and len(M["copas_shi"]) == 2400)
chk("abstract states the subsets and that RoBMA was not evaluated", "run on 100 repeats of each setting (Copas-Shi on 25)" in a and "robust Bayesian meta-analysis was not evaluated" in a)
chk("abstract limits both claims to the main settings", "In the main settings, no established method" in a and "In the main settings, AdaptShrink showed" in a)
# stopped runs: counts in the text against the saved partial output
_st = RES / "referee" / "stopped_17dec"
_rb = pd.read_csv(_st / "robma_partial_0.csv")
chk("stopped RoBMA run: 10 data sets, first repeat of 10 settings", len(_rb) == 10 and _rb.cell.nunique() == 10 and set(_rb.rep) == {0}
    and "holds 10 data sets (the first repeat of 10 of the 96 settings)" in supp and "stopped after 10 data sets" in ms)
_ex = pd.concat([pd.read_csv(f) for f in sorted(_st.glob("extension_r_*.csv"))])[["cell", "rep"]].drop_duplicates()
_n = _ex.groupby("rep").size().to_dict()
chk("stopped extension: 321 data sets, repeats 101-103 complete and 33 of repeat 104", len(_ex) == 321
    and _n == {100: 96, 101: 96, 102: 96, 103: 33}
    and "321 further data sets (repeats 101 to 103 of all 96 settings and 33 data sets of repeat 104)" in supp)
chk("Cochrane interest declared", "works for Cochrane" in ms.split("**Competing interests:**")[1].split("\n")[0])
chk("availability does not claim that per-repeat results are supplied", "per-repeat results and the scripts" not in ms)
arch = PAPER / "archive_17dec" / "per_repeat_results.zip"
import zipfile
names = set(zipfile.ZipFile(arch).namelist()) if arch.exists() else set()
need = {p_.relative_to(PAPER).as_posix() for sub in ("heldout", "heldout2", "reverse") for p_ in (RES / sub).rglob("*.csv")}
chk("archive holds every per-repeat file", need and need <= names, f"{len(need - names)} missing of {len(need)}")
chk("archive holds no magnesium study rows", not any("li2007" in x or "magnesium" in x for x in names))
chk("true effect 0.5 occurs only with binary outcomes", {c_["outcome"] for c_ in CELLS if c_["mu"] == 0.5} == {"logor"}
    and "occurred only with binary outcomes" in ms)
chk("lowest shrinkage factor tried is 0.60", abs(sens.c.min() - 0.60) < 1e-9 and "0.60 (the lowest tried)" in ms)
tf = x_rev = rp[(rp.benchmark == "dev_fixed") & (rp.level == "-0.5") & (rp.method != "adaptshrink_auto")]
tfr = tf.set_index("method").loc["trim_and_fill"]
chk("trim-and-fill at -0.5 is closest to the 0.005 rule, text values", tfr.d_rmse == tf.d_rmse.min()
    and f"difference of {tfr.d_rmse:.4f}" in ms and f"covered {100 * tfr.d_cov:.1f} points more often than its shrunk REML" in ms)
# median absolute error and same-data-set RMSE, recomputed here
bm1 = bm[(bm.gen == "amended") & (bm.benchmark == "test_matched")].set_index("method")
asr = ok_rows(M["adaptshrink_auto"])
for row in table(supp, "Table S11"):
    e = byname[row[0]]
    j = ok_rows(M[e]).merge(asr[["cell", "rep", "mu_hat"]], on=["cell", "rep"], suffixes=("", "_as"))
    j = j.merge(re_[["cell", "rep", "mu_hat"]].rename(columns={"mu_hat": "re"}), on=["cell", "rep"])
    mse = lambda col: np.sqrt(((j[col] - j.true_mu) ** 2).groupby(j.cell).mean().mean())
    vals = [len(j), (j.mu_hat - j.true_mu).abs().median(), (bm1.c[e] * j.re - j.true_mu).abs().median(),
            (j.mu_hat_as - j.true_mu).abs().median(), mse("mu_hat"), mse("mu_hat_as")]
    for col, val in enumerate(vals, 1):
        near(f"Table S11 {row[0]} col{col}", num(row[col]), val, 0.5 if col == 1 else 0.0006)
    chk(f"words: AS-auto lower RMSE than {row[0]} on the same data sets", vals[5] < vals[4])
    chk(f"words: median absolute error, {row[0]} below shrunk REML only if Copas-Shi", (vals[1] < vals[2]) == (e == "copas_shi"))
chk("words: p-uniform* interval score better than AS-auto on its data sets",
    stats(M["puni_star"])["score"] < stats(M["adaptshrink_auto"].merge(ok_rows(M["puni_star"])[["cell", "rep"]], on=["cell", "rep"]))["score"])

(RES / "verify_numbers.log").write_text("\n".join(out) + f"\n{len(out)} checks, {bad} mismatches, {unverifiable} unverifiable; {n_expr} templated expressions\n", encoding="utf-8")
print("\n".join(l for l in out if l.startswith("MISMATCH")))
print(f"{len(out)} checks, {bad} mismatches, {unverifiable} unverifiable; {n_expr} templated expressions")
sys.exit(1 if bad else (2 if unverifiable else 0))
