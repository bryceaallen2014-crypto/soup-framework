"""v346 (see dipgrav_predeclared.md): Eotvos test of candidate ledger-displacement rules, Ti vs Pt."""
import json, math
mp, mn, me = 938.27209, 939.56542, 0.51099895          # MeV
bodies = {'Ti48': dict(Z=22, A=48, B=418.699, S=30.7), 'Pt195': dict(Z=78, A=195, B=1545.68, S=41.6)}
res = {}
for k, b in bodies.items():
    N = b['A'] - b['Z']; m = b['Z'] * (mp + me) + N * mn - b['B']      # MeV per atom (atomic binding negligible)
    b['m'] = m; b['q'] = dict(E=m, K=b['A'], C=b['A'] + b['Z'], S=b['S'])   # S per mole, mass per mole ~ m
def eta(rule):
    a, c = bodies['Ti48'], bodies['Pt195']; r1, r2 = a['q'][rule] / a['m'], c['q'][rule] / c['m']
    return abs(2 * (r1 - r2) / (r1 + r2))
bound = 1.5e-15
for rule in ('E', 'K', 'C', 'S'):
    e = eta(rule); res[rule] = dict(eta=e, passes=bool(e < bound), orders_over=(math.log10(e / bound) if e > 0 else None))
    print(rule, e, res[rule])
U2 = res['K']['passes'] or res['C']['passes']; U3 = res['S']['passes']
out = dict(rules=res, bound=bound, U1=res['E']['passes'], U2=bool(U2), U3=bool(U3), verdict='PASS' if (U2 or U3) else 'FAIL',
           inverse_square='analytic: screen cells ~ r^2 (area law) -> F ~ 1/r^2 (built in)')
json.dump(out, open('dipgrav.json', 'w'), indent=1); print(out['verdict'])
