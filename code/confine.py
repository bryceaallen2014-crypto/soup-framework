"""v290 (see confine_predeclared.md): order-of-magnitude kill checks for confinement from the twist medium."""
import numpy as np, json
sig = 0.44**2; MP = 1.22089e19; lP = 1 / MP           # GeV^-1
out = {}
bc = 1.0111; ac = 1 / (4 * np.pi * bc)
out['K1'] = dict(alpha_c=ac, alpha_em=1 / 137.036, alpha_s_1GeV=0.5, ordering=bool(1 / 137.036 < ac < 0.5),
                 n_ality=False, grade='FAIL (structural: no N-ality)')
rho = 1 / (2.096 * lP)**2; s2 = 1.5 * rho
out['K2'] = dict(sigma_grain_GeV2=s2, ratio=s2 / sig, grade='FAIL' if s2 / sig > 1e3 else 'PASS')
fmin = (1 / 137.036) / (2 * np.pi * 6.3e-13); s3 = np.pi * fmin**2 * 100
out['K3'] = dict(f_min_GeV=fmin, f_max_GeV=7e15, sigma_min_GeV2=s3, ratio=s3 / sig, grade='FAIL' if s3 / sig > 1e3 else 'PASS')
T = np.sqrt(sig / (2 * np.pi))
out['K4'] = dict(T_unruh_MeV=1000 * T, T_crossover_MeV=156.5, dev=T / 0.1565 - 1, grade='PASS (consistent, borrowed)' if abs(T / 0.1565 - 1) <= 0.15 else 'FAIL')
R = 1 / T; A = 4 * np.pi * R**2
out['K4b'] = dict(horizon_radius_fm=R * 0.1973, area_planck_cells=A / (4 * np.log(3) * lP**2), grade='no Gyre prediction')
out['verdict'] = 'twist medium does not confine on its own; confinement = borrowed QCD; C4 = interpretation'
print(json.dumps(out, indent=1)); json.dump(out, open('confine.json', 'w'), indent=1)
