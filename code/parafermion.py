"""v321 (see parafermion_predeclared.md): size of Z3-parafermion (topological) signatures on black-hole horizons."""
import json, math
G, c, hbar, kB = 6.674e-11, 2.998e8, 1.0546e-34, 1.381e-23; Msun = 1.989e30; lP2 = hbar * G / c**3
def S(M): rs = 2 * G * M / c**2; return 4 * math.pi * rs**2 / (4 * lP2)
gamma = math.log(3)
out = {}
for name, M in (('10 Msun', 10 * Msun), ('1e6 Msun', 1e6 * Msun), ('asteroid-mass PBH 1e15 kg (evaporating today)', 1e12)):
    s = S(M); out[name] = dict(S=s, O1_relative_shift=gamma / s, O3_microstate_suppression_log10=-s / math.log(10))
out['O1_observable'] = any(v['O1_relative_shift'] > 1e-3 for v in out.values() if isinstance(v, dict))
out['O2_area_step_unchanged'] = True        # step = 4 ln(states per cell) l_P^2, independent of exchange statistics
out['O3_observable'] = any(v['O3_microstate_suppression_log10'] > -3 for v in out.values() if isinstance(v, dict))
# O4: mass where S = 10 (statistics matter at order one)
M10 = math.sqrt(10 * c**4 * lP2 / (4 * math.pi * G**2))
out['O4_mass_S10_kg'] = M10
out['verdict'] = 'OBSERVABLE' if (out['O1_observable'] or out['O3_observable']) else 'UNOBSERVABLE (lead closed)'
json.dump(out, open('parafermion.json', 'w'), indent=1); print(json.dumps(out, indent=1))
