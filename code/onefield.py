"""v298 (see onefield_predeclared.md): can the baryon (Skyrme) field also carry light? Paper kill checks."""
import numpy as np, json
from scipy.integrate import solve_ivp
mpi, hbarc = 0.1396, 0.1973269804            # GeV, GeV fm
out = {}
rng_fm = hbarc / (2 * mpi); mgam_eff_eV = 2 * mpi * 1e9
out['K1'] = dict(range_fm=rng_fm, effective_photon_mass_eV=mgam_eff_eV, limit_eV=1e-18, ratio=mgam_eff_eV / 1e-18,
                 grade='FAIL' if mgam_eff_eV / 1e-18 > 1e3 else 'PASS')
# K2: massless hedgehog tail F(r) -> k/r^2 (ANW chiral limit); Ranada field of n ~ |dn|^2 -> fit falloff numerically
def rhs(x, y):
    F, P = y; s, s2 = np.sin(F), np.sin(2 * F); A = x * x / 4 + 2 * s * s
    return [P, (-(x / 2) * P - s2 * P * P + s2 / 4 + s * s * s2 / (x * x)) / A]
def shoot(a):
    e1 = lambda x, y: y[0]; e1.terminal = True; e1.direction = -1
    e2 = lambda x, y: y[1]; e2.terminal = True; e2.direction = 1
    return solve_ivp(rhs, [1e-4, 40], [np.pi - a * 1e-4, -a], events=[e1, e2], rtol=1e-11, atol=1e-13, dense_output=True)
lo, hi = 0.5, 3.0
for _ in range(120):
    a = (lo + hi) / 2; s = shoot(a)
    if s.t_events[0].size: hi = a
    elif s.t_events[1].size: lo = a
    else: break
s = shoot(a); x = np.geomspace(4, min(s.t[-1], 25), 200); F, P = s.sol(x)
tail = np.polyfit(np.log(x), np.log(np.abs(F)), 1)[0]
# Ranada-type field strength magnitude for a hedgehog: |F_ij| ~ |sin F * F'| / r  (cross of radial and angular gradients)
Fr = np.abs(np.sin(F) * P) / x
expo = np.polyfit(np.log(x), np.log(Fr), 1)[0]
out['K2'] = dict(profile_tail_exponent=float(tail), field_falloff_exponent=float(expo), coulomb=-2.0,
                 grade='FAIL' if abs(expo + 2) > 0.5 else 'PASS')
out['K3'] = 'FAIL (structural): F quadratic in n -> light waves do not superpose linearly'
out['verdict'] = "V2's one-field light excluded; 'one shimmering field' = one substrate of grains (V5), not one continuum field"
print(json.dumps(out, indent=1)); json.dump(out, open('onefield.json', 'w'), indent=1)
