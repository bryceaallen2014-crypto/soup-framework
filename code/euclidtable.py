"""v332 (see euclidtable_predeclared.md): decision table for prediction 9. Rebuilds the five v330 fits exactly."""
import json, numpy as np, itertools
src = open('growthtb.py').read().split("g0 = out")[0]
src = src.replace("def gchi2(M, Ocl, Om0):\n", "REC = []\ndef gchi2(M, Ocl, Om0):\n    REC.append((M, Ocl, Om0))\n")
ns = {'__name__': 'gt'}; exec(src, ns)
names = ['LCDM', 'QCD', 'particle_rate', 'dec4_drain', 'overshoot']
C = 299792.458; ZF = ['0.5', '0.9', '1.5']; ZB = ['1.5', '2.33', '3.0']
tab = {}
for nm, (M, Ocl, Om0) in zip(names, ns['REC']):
    z, D, f = ns['stats'](M, Ocl); s8z = ns['A'] * D
    fs8 = {zz: float(np.interp(float(zz), z[::-1], (f * s8z)[::-1])) for zz in ZF}
    rd = M.rd()
    DH = {zz: float(C / (100 * M.h * M.Ei(float(zz))) / rd) for zz in ZB}
    DM = {zz: float(M.chi(float(zz)) / rd) for zz in ZB}
    tab[nm] = dict(S8=ns['out'][nm]['S8'], fs8=fs8, DH=DH, DM=DM)
    print(nm, tab[nm], flush=True)
SIG = dict(S8=(0.002, 0.004), fs8=0.02, DH={'1.5': 0.01, '2.33': 0.007, '3.0': 0.01}, DM={'1.5': 0.01, '2.33': 0.006, '3.0': 0.01})
def seps(a, b):
    """list of observables separating models a,b at 3 sigma (pessimistic S8)."""
    A, B = tab[a], tab[b]; s = []; req = {}
    d = abs(A['S8'] - B['S8']); req['S8'] = d / 3
    if d >= 3 * SIG['S8'][1]: s.append('S8(pess)')
    elif d >= 3 * SIG['S8'][0]: s.append('S8(opt only)')
    for zz in ZF:
        r = abs(A['fs8'][zz] / B['fs8'][zz] - 1); req['fs8@' + zz] = r / 3
        if r >= 3 * SIG['fs8']: s.append('fs8@' + zz)
    for q in ('DH', 'DM'):
        for zz in ZB:
            r = abs(A[q][zz] / B[q][zz] - 1); req[q + '@' + zz] = r / 3
            if r >= 3 * SIG[q][zz]: s.append(q + '@' + zz)
    return s, req
pairs = {}
for a, b in itertools.combinations(names, 2):
    s, req = seps(a, b); pairs[a + '|' + b] = dict(separated_by=s, required_sigma=req)
# E1
de = ['QCD', 'particle_rate', 'overshoot']
near = min(de, key=lambda k: abs(tab[k]['S8'] - tab['LCDM']['S8']))
gaps = dict(drain_vs_constant=abs(tab['dec4_drain']['S8'] - tab['LCDM']['S8']), constant_vs_DEonly=abs(tab[near]['S8'] - tab['LCDM']['S8']))
reqE1 = min(gaps.values()) / 3
E1 = 'PASS' if reqE1 >= 0.004 else ('PARTIAL' if reqE1 >= 0.002 else 'FAIL')
# E2
dep = [a + '|' + b for a, b in itertools.combinations(de, 2)]
ok = [p for p in dep if any(not x.endswith('(opt only)') for x in pairs[p]['separated_by'])]
E2 = 'PASS' if len(ok) == len(dep) else ('PARTIAL' if ok else 'FAIL')
# E3
e3 = {m: dict(DH=abs(tab[m]['DH']['2.33'] / tab['LCDM']['DH']['2.33'] - 1), DM=abs(tab[m]['DM']['2.33'] / tab['LCDM']['DM']['2.33'] - 1)) for m in de + ['dec4_drain']}
mx = max(max(v['DH'] / 0.021, v['DM'] / 0.018) for v in e3.values())
E3 = 'PASS' if mx >= 1 else 'FAIL'
res = dict(table=tab, pairs=pairs, assumed_sigma=SIG, E1=dict(verdict=E1, gaps=gaps, required_sigma=reqE1, nearest_DEonly=near),
           E2=dict(verdict=E2, separated_pairs=ok, all_pairs=dep), E3=dict(verdict=E3, frac_vs_LCDM_at_2p33=e3, max_over_threshold=mx),
           overall='DECISIVE' if E1 == 'PASS' else ('CONDITIONAL' if E1 == 'PARTIAL' else 'NOT DECISIVE'))
json.dump(res, open('euclidtable.json', 'w'), indent=1)
print(json.dumps({k: res[k] for k in ('E1', 'E2', 'E3', 'overall')}, indent=1))
for p, v in pairs.items(): print(p, v['separated_by'], {k: round(x, 4) for k, x in v['required_sigma'].items()})
