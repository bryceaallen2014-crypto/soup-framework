"""v329 (see voidthresh_predeclared.md): extra void expansion if translation switches on at a local density threshold."""
import numpy as np, json
from scipy.integrate import quad
g = json.load(open('gravthresh.json')); n = g['n']; rth = g['rho_th_over_today_critical']
Om, h = 0.31, 0.677; Ode = 1 - Om; H0 = 1 / (977.8 / (100 * h))   # 1/Gyr
S = lambda rho: 1 / (1 + (rho / rth)**n)
def D(z):
    E = lambda x: np.sqrt(Om * (1 + x)**3 + Ode)
    return E(z) * quad(lambda x: (1 + x) / E(x)**3, z, np.inf)[0]
D0 = D(0.0); S0 = S(Om)
out = {}
for d0 in (-0.5, -0.8):
    zs = np.linspace(0, 3, 301); dHH = []
    for z in zs:
        rm = Om * (1 + z)**3; dl = max(d0 * D(z) / D0, -0.95)
        de_v = Ode * S(rm * (1 + dl)) / S0; de_m = Ode * S(rm) / S0
        tot = rm + de_m; dHH.append(0.5 * (de_v - de_m) / tot)
    dHH = np.array(dHH)
    E = np.sqrt(Om * (1 + zs)**3 + Ode)
    stretch = float(np.trapezoid(dHH / (1 + zs), zs))     # Int dH dt = Int (dH/H) dz/(1+z)
    out[str(d0)] = dict(dH_over_H_today=float(dHH[0]), max_dH_over_H=float(dHH.max()), z_of_max=float(zs[dHH.argmax()]),
                        extra_stretch_since_z3=stretch, ordinary_gravity_dH_over_H=float(-0.5 * d0 / 3))
# clusters (delta ~ 200 today)
rc = Om * 201; out['cluster_translation_fraction_today'] = float(S(rc) / S0)
today = abs(out['-0.8']['dH_over_H_today'])
out['V1'] = 'OBSERVABLE' if today > 0.05 else ('FUTURE-TESTABLE' if today > 0.005 else 'UNOBSERVABLE')
json.dump(out, open('voidthresh.json', 'w'), indent=1); print(json.dumps(out, indent=1))
