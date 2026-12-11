"""v319 (see hbhiggs_predeclared.md): Higgs vev / Planck mass from horizon cell counts N^-p (strict bar)."""
import json, math
from fractions import Fraction
import numpy as np
v = 246.22; targets = {'M_P': v / 1.2209e19, 'M_Pred': v / 2.435e18}
lP = 1.616255e-35; c = 2.99792458e8; H0 = 67.7e3 / 3.0857e22
A = 4 * math.pi * (c / H0)**2
counts = {'N_A': A / lP**2, 'N_3': A / (4 * math.log(3) * lP**2)}
ps = sorted({Fraction(m, n) for n in range(2, 17) for m in range(1, n)})
tol = math.log10(1.05)
hits = []; ntries = 0
for tn, t in targets.items():
    for cn, N in counts.items():
        for p in ps:
            ntries += 1; d = -float(p) * math.log10(N) - math.log10(t)
            if abs(d) <= tol: hits.append(dict(target=tn, count=cn, p=str(p), log10_miss=d))
# nearest misses
near = []
for tn, t in targets.items():
    for cn, N in counts.items():
        best = min(ps, key=lambda p: abs(-float(p) * math.log10(N) - math.log10(t)))
        near.append(dict(target=tn, count=cn, p=str(best), factor_off=10**abs(-float(best) * math.log10(N) - math.log10(t))))
# look-elsewhere: fraction of random log-targets in [-20, -12] hit by this set at this tolerance
rng = np.random.default_rng(319); R = rng.uniform(-20, -12, 200000)
vals = np.array([-float(p) * math.log10(N) for N in counts.values() for p in ps])
hitfrac = float(np.mean(np.min(np.abs(R[:, None] - vals[None, :]), axis=1) <= tol)) * 1.0
# H2: drift since BBN
lgH = math.log10(1e20)
h2 = {str(p): abs(2 * float(p) * lgH) < math.log10(1.1) for p in ps}
any_h2 = any(h2.values())
out = dict(counts={k: v_ for k, v_ in counts.items()}, n_tries=ntries, hits=hits, nearest=near, look_elsewhere_chance_per_target=hitfrac,
           H1=bool(hits), H2_any_p_passes=any_h2, smallest_p=str(min(ps)), drift_factor_smallest_p=10**(2 * float(min(ps)) * lgH),
           verdict='PASS' if (hits and any_h2 and hitfrac < 0.01) else 'FAIL')
json.dump(out, open('hbhiggs.json', 'w'), indent=1); print(json.dumps(out, indent=1))
