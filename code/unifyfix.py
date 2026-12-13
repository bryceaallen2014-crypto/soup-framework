"""v349 (see unifyfix_predeclared.md): new-particle combinations that make the SM forces meet at Gyre's grain scale."""
import json, math, itertools, numpy as np
base = np.array(json.load(open('unify.json'))['at_mu_g'])        # two-loop SM 1/alpha at mu_g
mu_g = json.load(open('unify.json'))['mu_g']
menu = {'Q': (2/15, 2, 4/3), 'U': (16/15, 0, 2/3), 'D': (4/15, 0, 2/3), 'L': (2/5, 2/3, 0), 'E': (4/5, 0, 0),
        'H': (1/10, 1/6, 0), 'W': (0, 4/3, 0), 'G': (0, 0, 2)}
names = list(menu); DB = np.array([menu[n] for n in names])
res = {}
for M in (1e3, 1e10, 1e15):
    L = math.log(mu_g / M); sols = []
    for cnt in itertools.product(range(4), repeat=len(names)):
        c = np.array(cnt)
        if not c.any(): continue
        a = base - (c @ DB) * L / (2 * math.pi)
        if a.min() <= 10: continue
        if (a.max() - a.min()) / a.min() <= 0.03:
            sols.append((int(c.sum()), {n: int(k) for n, k in zip(names, cnt) if k}, a.round(2).tolist()))
    sols.sort(key=lambda s: s[0])
    res[f'{M:.0e}'] = dict(n_solutions=len(sols), fewest=sols[:5])
    print(f'M={M:.0e}: {len(sols)} combos; fewest:', sols[:3], flush=True)
L1 = False   # ledger carries no SM charge: universal shift only (analytic, stated in advance)
L2 = res['1e+03']['n_solutions'] > 0
out = dict(base_at_mu_g=base.tolist(), L1=dict(pass_=L1, reason='ledger is gauge-blind: universal shift cannot change the gaps'), L2=dict(pass_=bool(L2)), by_threshold=res)
json.dump(out, open('unifyfix.json', 'w'), indent=1); print('L1', L1, 'L2', L2)
