"""v296 (see parentspin_predeclared.md): inherited shear from a spinning parent, diluted by inflation and later expansion."""
import numpy as np, json
from scipy.integrate import quad
Om, Or, OL = 0.31, 9.1e-5, 0.69; gs = 106.75; T0 = 2.35e-13   # GeV
def E(a): return np.sqrt(Or / a**4 + Om / a**3 + OL)
out = {}
for Trh in (5e10, 1e15):
    ae = (3.91 / gs)**(1 / 3) * T0 / Trh                        # entropy conservation
    G = (ae * E(ae))**2 / (1.0 * E(1.0))**2                      # Omega_k ~ 1/(aH)^2: today / end of inflation
    D = (ae**-3 / E(ae))**-1 * (1.0 / E(1.0))                    # (sigma/H)_0 / (sigma/H)_e with sigma ~ a^-3
    for ok in (0.0018, 1e-4):
        e2N = ok / G; N = -0.5 * np.log(e2N)
        for astar in (0.1, 1.0):
            sh = astar * e2N**1.5 * D
            out[f'Trh{Trh:.0e}_Ok{ok}_a{astar}'] = dict(N=float(N), log10_G=float(np.log10(G)), log10_D=float(np.log10(D)),
                                                       log10_sigmaH0=float(np.log10(sh)), excluded=bool(sh > 4.7e-11))
out['A1_excluded_any'] = any(v['excluded'] for v in out.values() if isinstance(v, dict))
out['A2'] = 'spin alone cannot pick the slip sense (no pseudoscalar from J); infall helicity J.v can, sign random -> no sign prediction'
print(json.dumps(out, indent=1)); json.dump(out, open('parentspin.json', 'w'), indent=1)
