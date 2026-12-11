"""v313 (see everyw_predeclared.md): R-B, each point's own event horizon with trit equipartition: Li HDE at fixed c^2 = 1/(2 ln 3)."""
import numpy as np, json, math
from scipy.optimize import minimize
src = open('hde.py').read().split('best=None')[0]
ns = {}; exec(src, ns); make, chi2, L, x0 = ns['make'], ns['chi2'], ns['L'], ns['x0']
c = math.sqrt(1 / (2 * math.log(3)))
f = lambda q: chi2(list(q) + [c])
r = minimize(f, x0, method='Nelder-Mead', options={'xatol': 1e-8, 'fatol': 1e-6, 'maxiter': 6000})
r = minimize(f, r.x, method='Nelder-Mead', options={'xatol': 1e-8, 'fatol': 1e-6, 'maxiter': 6000})
M = make(list(r.x) + [c]); z = M.zg; O = M.de / M.E**2; w = -1 / 3 - 2 * np.sqrt(O) / (3 * c)
out = dict(c=c, c2=1 / (2 * math.log(3)), delta_chi2=float(r.fun - L), w_today=float(M.w0), w_z1=float(np.interp(1, z, w)),
           parts=dict(bao=float(M.chi2_bao()), cmb=float(M.chi2_cmb()), sn=float(M.chi2_sn())),
           E1_killed=bool(r.fun - L >= 9), RA_w='-1 exactly; drift <~ (H l_P)^2 ~ 1e-122 (v255)', verdict_RA_only=bool(r.fun - L >= 9))
json.dump(out, open('everyw.json', 'w'), indent=1); print(json.dumps(out, indent=1))
