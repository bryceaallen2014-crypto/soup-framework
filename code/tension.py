"""v335 (see tension_predeclared.md): DE6-T1, size of dark energy from the ledger's own numbers."""
import json, math
lP = 1.616255e-35; EP = 1.9561e9; c = 2.99792458e8; G = 6.6743e-11; Mpc = 3.0857e22
H0 = 67.4e3 / Mpc; OL = 0.685
rhoL = OL * 3 * H0**2 * c**2 / (8 * math.pi * G)          # J/m^3
rhoP = EP / lP**3
a = 4 * math.log(3) * lP**2; d = 2.096 * lP
ls = {'ls_low': 1.18e-21, 'ls_high': 1e-19}
log3 = lambda x: math.log(x) / math.log(3)
out = dict(rhoL_J_m3=rhoL, rhoL_over_rhoP=rhoL / rhoP, route2={}, route3={})
for k, l in ls.items():
    rho0 = EP / a / l; nn = log3(rho0 / rhoL)
    cand = {'a_cells_across': l / d, 'b_cells_on_patch': (l / d)**2, 'c_addr_2D': log3((l / d)**2), 'd_addr_3D': log3((l / d)**3),
            'e_addr_4D_diamond': log3((l / lP)**4), 'f_proton_cells': log3(4 * math.pi * (0.84e-15)**2 / a),
            'g_hubble_cells[drifts]': log3(4 * math.pi * (c / H0)**2 / a)}
    out['route2'][k] = dict(n_needed=nn, candidates={n: dict(n=v, off=v - nn, hit=abs(v - nn) <= 1) for n, v in cand.items()})
def r3(R): return math.sqrt(2 / 3) * math.sqrt(4 * math.pi * R**2 / a) * EP / (4 * math.pi * R**3 / 3)
Hrec = H0 * math.sqrt(0.315 * 1091**3 * (1 + 1091 / 3400))
Rs = {'ls_low': 1.18e-21, 'ls_high': 1e-19, 'proton': 0.84e-15, 'BBN_horizon_2ct_1s': 2 * c * 1.0, 'recombination_c_over_H': c / Hrec,
      'hubble_today[drifts]': c / H0}
for k, R in Rs.items(): out['route3'][k] = dict(R_m=R, log10_ratio=math.log10(r3(R) / rhoL))
# R needed for route 3: rho ~ 1/R^2
k0 = r3(1.0); out['route3_R_needed_m'] = math.sqrt(k0 / rhoL); out['route3_R_needed_over_hubble'] = out['route3_R_needed_m'] / (c / H0)
fixed_hit = any(c_['hit'] for r in out['route2'].values() for n, c_ in r['candidates'].items() if 'drifts' not in n) or \
    any(abs(v['log10_ratio']) <= math.log10(2) for k, v in out['route3'].items() if 'drifts' not in k)
all_logs = [v['log10_ratio'] for v in out['route3'].values()] + \
    [c_['off'] * math.log10(3) for r in out['route2'].values() for c_ in r['candidates'].values()]
near3 = any(abs(x) <= 3 for x in all_logs); near10 = any(abs(x) <= 10 for x in all_logs)
out['verdict'] = 'PASS' if fixed_hit else ('PARTIAL' if near3 else ('FAIL' if not near10 else 'FAIL (closest within 1e10 but not 1e3)'))
json.dump(out, open('tension.json', 'w'), indent=1); print(json.dumps(out, indent=1))
