"""v347 (see dmmass_predeclared.md): candidate condensate dark-matter masses from Gyre's scales vs the allowed window."""
import json, math, itertools
hbar_eVs = 6.582119569e-16; hbarc_eVm = 1.973269804e-7
H0 = 67.4e3 / 3.0857e22
S = {'m_H': hbar_eVs * H0, 'm_L': 2.2399e-3, 'm_P': 1.220890e28 / 2.096, 'm_s1': hbarc_eVm / 1.18e-21, 'm_s2': hbarc_eVm / 1e-19}
lo, hi = 2e-21, 1e-19
def dist(m):
    if lo <= m <= hi: return 0.0
    return math.log10(lo / m) if m < lo else -math.log10(m / hi)
cands = {k: dict(kind='SINGLE', m=v, orders_from_W=dist(v)) for k, v in S.items()}
for a, b in itertools.combinations(S, 2):
    m = math.sqrt(S[a] * S[b]); cands[f'sqrt({a}*{b})'] = dict(kind='PAIR', m=m, orders_from_W=dist(m))
for k, v in sorted(cands.items(), key=lambda kv: abs(kv[1]['orders_from_W'])): print(f"{k:22s} {v['kind']:6s} {v['m']:.3e} eV  {v['orders_from_W']:+.2f}")
single = [k for k, v in cands.items() if v['kind'] == 'SINGLE' and v['orders_from_W'] == 0]
pair = [k for k, v in cands.items() if v['kind'] == 'PAIR' and v['orders_from_W'] == 0]
verdict = 'PASS' if single else ('COINCIDENCE' if pair else 'FAIL')
near = min(cands, key=lambda k: abs(cands[k]['orders_from_W']))
json.dump(dict(window=[lo, hi], scales=S, candidates=cands, single_hits=single, pair_hits=pair, nearest=near, verdict=verdict), open('dmmass.json', 'w'), indent=1)
print('VERDICT', verdict, 'nearest', near)
