"""v315 (see mirrordm_predeclared.md): grain-scale mirror sector as dark matter - generous abundance bounds."""
import numpy as np, json, math
mP = 2.435e18          # reduced Planck mass, GeV
HI = 4.7e13; Trh = 0.25 * math.sqrt(1.22e19 * HI)
target = 0.12
out = dict(H_I_max=HI, T_rh_max=Trh)
rows = {}
for m in (1e18, 3e18, 1.22e19):
    lg_fi = math.log10(target * 1e10) - 2 * (m - Trh) / Trh / math.log(10)
    lg_inf = math.log10(target * 1e10) - 2 * math.pi * m / HI / math.log(10)
    rows[f'{m:.2e}'] = dict(log10_Omegah2_freezein_bound=lg_fi, log10_Omegah2_inflation_bound=lg_inf)
out['rows'] = rows
best = max(max(r.values()) for r in rows.values())
out['best_log10_bound'] = best; out['M1'] = bool(best >= math.log10(0.012))
# M3: heaviest mass the generous freeze-in bound can still make at 0.12 (solve 1e10 * exp(-2(m-T)/T) = 1)
out['M3_max_mass_GeV'] = Trh * (1 + math.log(1e10) / 2)
out['M3_smoothing_scale_GeV'] = [1.97327e-16 / 1e-19, 1.97327e-16 / 1.2e-21]
out['verdict'] = 'PASS' if out['M1'] else 'FAIL: grain-scale mirror sector cannot be the dark matter'
json.dump(out, open('mirrordm.json', 'w'), indent=1); print(json.dumps(out, indent=1))
