"""Round 2: check numbers in manuscript.md against result CSVs (tables2). Run from anywhere:
python verify_numbers.py   -> prints OK/MISMATCH per check, writes ../results/verify_numbers.log"""
import re, sys, io, json
from pathlib import Path
import pandas as pd
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
root = Path(__file__).resolve().parent.parent
T = root / 'results' / 'tables2'
ms = (root.parent / 'manuscript.md').read_text(encoding='utf-8')
out, bad = [], 0
def chk(name, claimed, actual, tol):
    global bad
    ok = abs(claimed - actual) <= tol
    bad += (not ok)
    out.append(f"{'OK      ' if ok else 'MISMATCH'} {name}: text {claimed} vs file {actual:.4f}")
def table(prefix):
    lines = ms.split('\n'); i = next(k for k, l in enumerate(lines) if l.startswith(prefix))
    rows = []
    for l in lines[i + 1:]:
        if l.startswith('|'):
            rows.append([c.strip() for c in l.strip().strip('|').split('|')])
        elif rows: break
    return rows[2:]
num = lambda s: float(re.match(r'-?[\d.]+', s.replace('+', '')).group())
names = {'DL + HKSJ': 'dl_hksj', 'REML + HKSJ': 'reml_hksj', 'Trim and fill': 'trim_and_fill', 'PET-PEESE': 'pet_peese',
         'Henmi-Copas': 'henmi_copas', 'Step selection model': 'vevea_hedges', 'p-curve': 'p_curve',
         'p-uniform*-type': 'p_uniform_star', 'UBCMA': 'ubcma', 'AS-solo': 'adaptshrink_solo', 'AS-ensemble': 'adaptshrink_ens',
         'AS-fast': 'adaptshrink_fast', 'AS-calibrated': 'adaptshrink_ens_calib', 'AS-gated': 'adaptshrink_petgate',
         'AS-auto': 'adaptshrink_auto', 'REML, width-matched (scenario)': 're_matched',
         'REML centre, AS-auto width (same data set)': 're_same_width', 'REML, one width factor': 're_one_factor'}
for gen, tag in (('amended', 'Table 2.'), ('original', 'Table 6.')):
    P = pd.read_csv(T / f'{gen}_performance.csv'); P = P[P.stratum == 'all'].set_index('method')
    U = pd.read_csv(T / f'{gen}_usable.csv').set_index('method')['u']
    for r in table('**' + tag):
        m = names[r[0]]; p = P.loc[m]
        chk(f'{tag} {r[0]} bias', num(r[2]), p.bias, 0.0006); chk(f'{tag} {r[0]} rmse', num(r[3]), p.rmse, 0.0006)
        chk(f'{tag} {r[0]} cov%', num(r[4]), 100 * p['cov'], 0.06); chk(f'{tag} {r[0]} width', num(r[5]), p.width, 0.0006)
        chk(f'{tag} {r[0]} score', num(r[6]), p.score, 0.006)
        if m in U.index: chk(f'{tag} {r[0]} usable%', num(r[1]), 100 * U[m], 0.06)
# Table 3
J = {g: pd.read_csv(T / f'{g}_jackknife.csv') for g in ('amended', 'original')}
for g in ('amended', 'original'):
    Q = pd.read_csv(T / f'{g}_paired.csv'); Q = Q[Q.stratum == 'all']
    for other, i in (('re_matched', 1), ('re_one_factor', 2), ('re_same_width', 3)):
        d = Q[(Q.ref == 'adaptshrink_auto') & (Q.other == other)].iloc[0]
        row = [r for r in table('**Table 3.') if r[0].startswith({'re_matched': 'AS-auto minus REML width-matched', 're_one_factor': 'AS-auto minus REML with one', 're_same_width': 'AS-auto minus REML centre'}[other])][0]
        c = 1 if g == 'amended' else 3
        chk(f'T3 {g} {other} cov diff', num(row[c].split('(')[0]), 100 * d.d_cov, 0.06)
        chk(f'T3 {g} {other} score diff', num(row[c + 1].split('(')[0]), d.d_score, 0.0006)
    d = Q[(Q.ref == 'adaptshrink_auto') & (Q.other == 'reml_hksj')].iloc[0]
    row = [r for r in table('**Table 3.') if r[0].startswith('AS-auto minus REML (total)')][0]
    c = 1 if g == 'amended' else 3
    chk(f'T3 {g} total cov', num(row[c].split('(')[0]), 100 * d.d_cov, 0.06); chk(f'T3 {g} total score', num(row[c+1].split('(')[0]), d.d_score, 0.0006)
# Table 4 (quality x selection) and Table 5
P = pd.read_csv(T / 'amended_performance.csv'); Q = pd.read_csv(T / 'amended_paired.csv')
for r in table('**Table 4.'):
    lv = f"{ {'absent':'none','present':'moderate'}[r[0]] }|{r[1]}"
    g = lambda m, c: P[(P.stratum == 'quality_mechanism') & (P.level == lv) & (P.method == m)].iloc[0][c]
    chk(f'T4 {lv} REML cov', num(r[2]), 100 * g('reml_hksj', 'cov'), 0.06); chk(f'T4 {lv} REML rmse', num(r[3]), g('reml_hksj', 'rmse'), 0.0006)
    chk(f'T4 {lv} WM cov', num(r[4]), 100 * g('re_matched', 'cov'), 0.06); chk(f'T4 {lv} AS cov', num(r[5]), 100 * g('adaptshrink_auto', 'cov'), 0.06)
    chk(f'T4 {lv} AS rmse', num(r[7]), g('adaptshrink_auto', 'rmse'), 0.0006); chk(f'T4 {lv} HC rmse', num(r[8]), g('henmi_copas', 'rmse'), 0.0006)
    chk(f'T4 {lv} TF rmse', num(r[9]), g('trim_and_fill', 'rmse'), 0.0006)
    d = Q[(Q.stratum == 'quality_mechanism') & (Q.level == lv) & (Q.ref == 'adaptshrink_auto') & (Q.other == 're_matched')].iloc[0]
    chk(f'T4 {lv} diff', num(r[6].split('(')[0]), 100 * d.d_cov, 0.06)
for r in table('**Table 5.'):
    st, lvl = [s.strip() for s in r[0].split('=')]
    st = {'tau': 'tau', 'k': 'k', 'Outcome': 'outcome'}[st]
    lvl = {'0.05': '0.05', '0.2': '0.2', '0.4': '0.4', '8': '8', '25': '25'}.get(lvl, lvl)
    sub = P[(P.stratum == st) & (P.level.astype(str) == lvl)]
    g = lambda m, c: sub[sub.method == m].iloc[0][c]
    chk(f'T5 {r[0]} REML cov', num(r[2]), 100 * g('reml_hksj', 'cov'), 0.06); chk(f'T5 {r[0]} WM cov', num(r[3]), 100 * g('re_matched', 'cov'), 0.06)
    chk(f'T5 {r[0]} AS cov', num(r[4]), 100 * g('adaptshrink_auto', 'cov'), 0.06)
    chk(f'T5 {r[0]} REML rmse', num(r[6]), g('reml_hksj', 'rmse'), 0.0006); chk(f'T5 {r[0]} AS rmse', num(r[7]), g('adaptshrink_auto', 'rmse'), 0.0006)
# text-only claims
I = json.load(open(T / 'amended_info.json')); O = json.load(open(T / 'original_info.json'))
chk('UBCMA member lost % (amended)', 8.3, 100 * I['ubcma_member_lost'], 0.05)
chk('width when lost', 0.98, I['auto_mean_width_member_lost'], 0.005); chk('width when kept', 0.57, I['auto_mean_width_member_kept'], 0.005)
chk('one-factor width factor', 1.70, I['width_factor_one'], 0.006)
N = pd.read_csv(T / 'amended_scenario_counts.csv'); n = lambda o, m, c: int(N[(N.other == o) & (N.measure == m)].iloc[0][c])
chk('MSE materially lower in 55', 55, n('reml_hksj', 'sq', 'ref_materially_lower'), 0); chk('MSE higher 26', 26, n('reml_hksj', 'sq', 'ref_materially_higher'), 0)
chk('cov vs WM higher 16', 16, n('re_matched', 'cov', 'ref_materially_higher'), 0); chk('cov vs WM lower 35', 35, n('re_matched', 'cov', 'ref_materially_lower'), 0)
chk('score vs WM WORSE (AS-auto score higher) 43', 43, n('re_matched', 'score', 'ref_materially_higher'), 0); chk('score vs WM BETTER (AS-auto score lower) 15', 15, n('re_matched', 'score', 'ref_materially_lower'), 0)
# step-selection coverage by method (text: AS-auto 65.8, AS-fast 92, p-uni 79, step 78, PET 75)
S = P[P.stratum == 'mechanism']; lv = S.level.unique()
gm = lambda m: 100 * S[(S.level == 'step') & (S.method == m)].iloc[0]['cov']
for m, c in (('adaptshrink_auto', 65.8), ('adaptshrink_fast', 92), ('p_uniform_star', 79), ('vevea_hedges', 78), ('pet_peese', 75)): chk(f'step cov {m}', c, gm(m), 0.6)
A = P[P.stratum == 'all'].set_index('method')
chk('Abstract RMSE AS-auto', 0.179, A.loc['adaptshrink_auto', 'rmse'], 0.0006); chk('Abstract RMSE REML', 0.193, A.loc['reml_hksj', 'rmse'], 0.0006)
qm = lambda m, l, c: P[(P.stratum == 'quality_mechanism') & (P.level == l) & (P.method == m)].iloc[0][c]
chk('no sel no bias RMSE REML 0.092', 0.092, qm('reml_hksj', 'none|none', 'rmse'), 0.0006); chk('...AS 0.111', 0.111, qm('adaptshrink_auto', 'none|none', 'rmse'), 0.0006)
txt = '\n'.join(out); print(txt); print(f'\nTOTAL checks {len(out)}, mismatches {bad}')
(root / 'results' / 'verify_numbers.log').write_text(txt + f'\n\nTOTAL checks {len(out)}, mismatches {bad}\n', encoding='utf-8')

# magnesium (appended Round 2)
mg = json.load(open(root / 'results' / 'magnesium_corrected.json')); e = mg['estimates']
chk('Mg DL-HKSJ est', -0.50, e['dl_hksj']['logor'], 0.005); chk('Mg DL lo', -0.67, e['dl_hksj']['lo'], 0.005); chk('Mg DL hi', -0.32, e['dl_hksj']['hi'], 0.005)
chk('Mg AS-auto est', -0.43, e['adaptshrink_auto']['logor'], 0.005); chk('Mg AS-auto lo', -0.72, e['adaptshrink_auto']['lo'], 0.005); chk('Mg AS-auto hi', -0.15, e['adaptshrink_auto']['hi'], 0.005)
chk('Mg mega', 0.05, mg['meta']['mega_logor'], 0.005); chk('Mg mega SE', 0.029, mg['meta']['mega_se'], 0.0005); chk('Mg n', 8213, mg['meta']['n_small'], 0); chk('Mg k', 20, mg['meta']['k_small'], 0)
chk('Mg methods with CI reaching 0 (p-curve only)', 1, sum(v['hi'] >= 0 for v in e.values()), 0)
txt = '\n'.join(out); print('\n'.join(out[-11:])); print(f'\nTOTAL checks {len(out)}, mismatches {bad}')
(root / 'results' / 'verify_numbers.log').write_text(txt + f'\n\nTOTAL checks {len(out)}, mismatches {bad}\n', encoding='utf-8')
