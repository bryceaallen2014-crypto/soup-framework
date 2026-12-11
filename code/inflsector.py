"""v295 (see inflsector_predeclared.md): one inflation phase vs Gyre's demands."""
import numpy as np, json
Mr, gs, As = 2.435e18, 106.75, 2.1e-9
H_of_T = lambda T: np.sqrt((np.pi**2 / 30) * gs * T**4 / 3) / Mr
r_of_H = lambda H: 2 * (H / Mr)**2 / (np.pi**2 * As)
H_of_r = lambda r: Mr * np.pi * np.sqrt(As * r / 2)
alpha = 1 / 137.036; Ccb = 2.7e-6
out = {}
out['J1'] = {str(ok): 0.5 * np.log(1 / ok) for ok in (0.0018, 1e-4)}
Hmin = H_of_T(5e10); Hmax = H_of_r(0.036)
out['J2'] = dict(H_I_min_GeV=Hmin, r_min=r_of_H(Hmin), H_I_max_GeV=Hmax, grade='PASS' if Hmin < Hmax else 'FAIL')
# D3: for each H, the minimum f from (a) no-wrap and (b) anisotropic rotation
def fmin(H):
    fa = H / (2 * np.pi)                                     # dtheta < 1
    fb = (alpha / (4 * np.pi)) * H / (2 * np.pi) / np.sqrt(Ccb)  # dbeta < sqrt(Ccb)
    return fa, fb
fa, fb = fmin(Hmax)
out['J3'] = dict(f_min_noWrap_at_Hmax=fa, f_min_aniso_at_Hmax=fb, binding='no-wrap' if fa > fb else 'anisotropy',
                 allowed=bool(max(fa, fb, 1.8e9) <= 7e15), grade='PASS' if max(fa, fb, 1.8e9) <= 7e15 else 'FAIL')
viol = [r for r in np.geomspace(1e-3, 0.036, 50) if max(fmin(H_of_r(r))) > 7e15]
out['J4'] = dict(r_values_contradicting=viol, failable=bool(viol),
                 conditional={f'r={r}': dict(H_I=H_of_r(r), f_min=max(fmin(H_of_r(r)))) for r in (1e-3, 0.01, 0.036)})
out['verdict'] = 'CONSISTENT; no failable prediction' if not viol else 'failable joint prediction exists'
print(json.dumps(out, indent=1, default=float)); json.dump(out, open('inflsector.json', 'w'), indent=1, default=float)
