"""v318 (see staticpol_predeclared.md): spacetime static as polarization-angle diffusion vs the CMB depolarization bound."""
import json, math
from scipy.optimize import brentq
lP, c = 1.616255e-35, 2.99792458e8; T = 13.7e9 * 3.156e7
def s2(l, p=0.47): N = (l / lP)**4; return N**(-2 * p) * T / (l / c)
v314 = json.load(open('staticcmb.json')); l_spec = v314['l_CMB_m']
mu = lambda l: 2 * s2(l)
l_pol = 10**brentq(lambda lg: math.log10(mu(10**lg)) - math.log10(0.024), -34, -10)
l_fut = 10**brentq(lambda lg: math.log10(mu(10**lg)) - math.log10(1e-3), -34, -10)
out = dict(l_pol_m=l_pol, l_spectral_m=l_spec, P1_narrows=bool(l_pol > l_spec), mu_at_spectral_edge=mu(l_spec),
           bound_over_mu_at_edge=0.024 / mu(l_spec), l_future_mu1em3_m=l_fut, P2_future_sees_in_window=bool(l_fut > l_spec),
           signature='frequency-independent depolarization (Contaldi et al.: 1/nu)')
json.dump(out, open('staticpol.json', 'w'), indent=1); print(json.dumps(out, indent=1))
