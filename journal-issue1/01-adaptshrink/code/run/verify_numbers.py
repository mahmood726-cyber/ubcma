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

out, bad = [], 0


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
0.94 0.96 1 1.96 2 2.5 3 4 4.30 5 6 8 9 10 12 12.7 16 20 24 25 36 40 54 58 60 64 80 88 95 96 100 144 199 300
1000 2026 0.005 0.025 0.19 1.5 1.6 11 3.13.13 2.4.6 1.17.1 2.3.3 4.6.0 5.0.1 0.2.8 256""".split())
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
for m, g in pd.concat([r_pkg, cop]).groupby("method"):
    M[m] = g.drop(columns="method").merge(truth, on=["cell", "rep"])
for k in ("auto_blind", "auto_noisy", "puni_star", "selmodel", "trimfill_re", "copas_shi"):
    chk(f"{k}: one row per data set", not M[k].duplicated(["cell", "rep"]).any(), f"{len(M[k])} rows")
chk("data set counts", len(M["auto_blind"]) == 96000 and len(M["auto_noisy"]) == 9600 and len(M["puni_star"]) == 9600
    and len(M["copas_shi"]) == 2400)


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


def devfactors():
    rows = []
    for name in ("v1", "c2", "l2"):
        x = pd.read_csv(RES / "orig_grids_corrected" / f"{name}.csv")
        x["scen"] = name + x[["mu", "tau", "k", "mechanism", "strength", "outcome"]].astype(str).agg("|".join, axis=1)
        rows.append(x[x.method.isin(["adaptshrink_auto", "reml_hksj"])])
    x = ok_rows(pd.concat(rows))
    a = x[x.method == "adaptshrink_auto"].set_index(["scen", "rep"])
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
for text, label, reps in ((ms, "Table 1", 1000), (ms, "Table 4", 100), (supp, "Table S6", 100), (supp, "Table S7", 25)):
    for row in table(text, label):
        e = byname[row[0]]
        s = stats(M[e][M[e].rep < reps])
        for col, key, tol in ((2, "bias", 0.0006), (3, "rmse", 0.0006), (4, "cov", 0.06), (5, "width", 0.0006), (6, "score", 0.006)):
            near(f"{label} {row[0]} {key}", num(row[col]), s[key], tol)
n5 = 0
for row in table(ms, "Table 5"):
    e = byname[row[0]]
    k, twin = width_matched(e, True)
    keys = ok_rows(M[e])[["cell", "rep"]]
    a, b = stats(M[e].merge(twin[["cell", "rep"]], on=["cell", "rep"])), stats(twin.merge(keys, on=["cell", "rep"]))
    near(f"Table 5 {row[0]} factor", num(row[2]), k, 0.006)
    for col, val, tol in ((3, a["rmse"], 0.0006), (4, b["rmse"], 0.0006), (6, a["cov"], 0.06), (7, b["cov"], 0.06),
                          (8, a["score"], 0.006), (9, b["score"], 0.006)):
        near(f"Table 5 {row[0]} col{col}", num(row[col]), val, tol)
    chk(f"words: {row[0]} has larger RMSE than its shrunk REML", a["rmse"] > b["rmse"])
    n5 += 1
chk("Table 5 rows", n5 == 14, str(n5))
S = {e: stats(M[e]) for e in ("adaptshrink_auto", "reml_hksj", "reml_matched", "shrunk_reml_dev", "auto_blind")}
a = ms.split("## Abstract")[1].split("**Keywords")[0]
for label, val, fmt in (("AS coverage", S["adaptshrink_auto"]["cov"], "{:.1f}%"), ("REML coverage", S["reml_hksj"]["cov"], "{:.1f}%"),
                        ("widened coverage", S["reml_matched"]["cov"], "{:.1f}%"), ("AS rmse", S["adaptshrink_auto"]["rmse"], "{:.3f}"),
                        ("REML rmse", S["reml_hksj"]["rmse"], "{:.3f}"), ("shrunk rmse", S["shrunk_reml_dev"]["rmse"], "{:.3f}"),
                        ("shrunk coverage", S["shrunk_reml_dev"]["cov"], "{:.1f}%"), ("blind coverage", S["auto_blind"]["cov"], "{:.1f}%")):
    chk(f"abstract contains recomputed {label}", fmt.format(val) in a, fmt.format(val))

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
for name, rel in (("DESIGN_AMENDMENT.md", "DESIGN_AMENDMENT.md"), ("RULES.txt", "code/results/referee/RULES.txt")):
    chk(f"hash of {name}", hashlib.sha256((PAPER / rel).read_bytes()).hexdigest() in supp)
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
tables_1_5 = [row[0] for lab in ("Table 1", "Table 5") for row in table(ms, lab)]
chk("p-curve and own failed estimators absent from Tables 1 and 5",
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
chk("AI use stated in Methods", "An AI system (Claude, Anthropic)" in ms.split("## Methods")[1].split("## Results")[0])
chk("design file in code archive is identical", (PAPER / "DESIGN_AMENDMENT.md").read_bytes() == (CODE / "DESIGN_AMENDMENT.md").read_bytes())
paths = [str(p.relative_to(CODE)) for p in CODE.rglob("*") if p.suffix in (".py", ".R", ".md", ".txt", ".json", ".csv")
         and p.stat().st_size < 2_000_000 and re.search(r"[CF]:[\\/]|/Users/", p.read_text(encoding="utf-8", errors="ignore"))
         and p.name not in ("verify_numbers.py", "verify_numbers_pre_panel.py")]
chk("no local paths in code/", not paths, str(paths[:5]))
words = len(a.split())
chk("abstract at most 350 words", words <= 350, str(words))
body = ms.split("## Introduction")[1].split("## Statements")[0]
chk("no owner placeholders in the body", "OWNER" not in body)

(RES / "verify_numbers.log").write_text("\n".join(out) + f"\n{len(out)} checks, {bad} mismatches; {n_expr} templated expressions\n", encoding="utf-8")
print("\n".join(l for l in out if l.startswith("MISMATCH")))
print(f"{len(out)} checks, {bad} mismatches; {n_expr} templated expressions")
sys.exit(1 if bad else 0)
