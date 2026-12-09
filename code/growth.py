import json, numpy as np
from cosmo import *
from scipy.integrate import solve_ivp
f = json.load(open('fits.json'))['bao+cmb+sn']; iv = json.load(open('ivac.json'))
models = {'lcdm': Model('lcdm', f['lcdm']['x']), 'pipe': Model('pipe', f['pipe']['x']), 'ivac': Model('ivac', iv['x']), 'ivac_prop': Model('ivac', iv['x'])}
def bg(M, a):
    """returns E, rho_c, rho_b, Q/rho_c (H0 units, rho in crit-today units)"""
    Ob = (M.ob + 0.000645) / M.h**2
    if M.kind == 'ivac':
        y = M.sol.sol(np.log(a)); u = y[3]; rc = u / a**3
        E = np.sqrt(M.Or / a**4 + (Ob + u) / a**3 + M.R_inf * y[1])
        Q = -M.R_inf * y[2]           # energy into DM per volume per time
        return E, rc, Ob / a**3, Q / rc
    rc = (M.oc / M.h**2) / a**3
    return float(M.Ei(1 / a - 1)), rc, Ob / a**3, 0.0
def grow(M, prop=False):
    def rhs(x, s):
        dc, db, y = s; a = np.exp(x)
        E, rc, rb, q = bg(M, a)
        return [(-y - (0 if prop else q) * dc) / E, (-y) / E, (-2 * E * y - 1.5 * (rc * dc + rb * db)) / E]
    a0 = 1e-3; E0 = bg(M, a0)[0]
    return solve_ivp(rhs, [np.log(a0), 0], [a0, a0, -E0 * a0], rtol=1e-9, atol=1e-14, dense_output=True)
res = {}
for k, M in models.items():
    s = grow(M, prop=(k=='ivac_prop'))
    def dm(a, M=M, s=s):
        E, rc, rb, q = bg(M, a); d = s.sol(np.log(a)); return (rc * d[0] + rb * d[1]) / (rc + rb)
    D0 = dm(1.0)
    Om0 = ((M.ob + 0.000645) / M.h**2 + (M.Oc0 if k.startswith('ivac') else M.oc / M.h**2))
    res[k] = {'D0': D0, 'Om0': Om0, 'dm': dm}
s8L = 0.811
print('model  sigma8  Om0  S8   (sigma8 normalized: same early amplitude, LCDM fit -> 0.811)')
for k, r in res.items():
    s8 = s8L * r['D0'] / res['lcdm']['D0']; r['s8'] = s8
    print(k, round(s8, 4), round(r['Om0'], 4), round(s8 * np.sqrt(r['Om0'] / 0.3), 4))
print('f sigma8 ratio vs LCDM')
for z in [0.3, 0.5, 0.7, 1.0, 1.5]:
    a = 1 / (1 + z); h = 1e-4; row = []
    for k, r in res.items():
        fz = (np.log(r['dm'](a * np.exp(h))) - np.log(r['dm'](a * np.exp(-h)))) / (2 * h)
        r.setdefault('fs8', {})[z] = r['s8'] * r['dm'](a) / r['D0'] * fz
    print(z, {k: round(float(res[k]['fs8'][z]), 3) for k in res})
