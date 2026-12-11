"""v299 (see swerves_predeclared.md): swerve diffusion constant for Gyre's smoothed fields vs k < 1e-61 GeV^3."""
import numpy as np, json
from scipy.optimize import brentq
mP, lP_m, hbarc_GeVm = 1.22089e19, 1.616255e-35, 1.97327e-16
m = 0.05e-9; kmax = 1e-61
out = {}
out['K1'] = dict(k_mP3=mP**3, k_m2mP=m**2 * mP, ratio_mP3=mP**3 / kmax, ratio_m2mP=m**2 * mP / kmax, grade='EXCLUDED')
def k_of(l, p=0.47):
    N = (l / lP_m)**4; tau = l / hbarc_GeVm; return m**2 * N**(-2 * p) / tau
res = {}
for p in (0.47, 0.5):
    lmin = 10**brentq(lambda lg: np.log10(k_of(10**lg, p)) + 61, -34, -10)
    res[str(p)] = {'k_at_1e-31': k_of(1e-31, p), 'k_at_1e-19': k_of(1e-19, p), 'l_min_m': lmin, 'window_survives': bool(lmin < 1e-19)}
out['K2'] = res
out['K2_grade'] = 'PASS' if res['0.47']['window_survives'] else 'FAIL'
out['new_window_m'] = [res['0.47']['l_min_m'], 1e-19]
print(json.dumps(out, indent=1)); json.dump(out, open('swerves.json', 'w'), indent=1)
