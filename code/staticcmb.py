"""v314 (see staticcmb_predeclared.md): Gyre photon energy swerves (fractional kicks) vs the CMB blackbody."""
import numpy as np, json
from scipy.optimize import brentq
lP, c = 1.616255e-35, 2.99792458e8
T = 13.7e9 * 3.156e7
def s2(l, p=0.47):
    N = (l / lP)**4; delta = N**(-p); tau = l / c; return delta**2 * T / tau
x = np.linspace(0.01, 25, 6000); B = x**3 / np.expm1(x); peak = B.max()
u = np.linspace(-8, 8, 801)
def dist(s):
    if s < 1e-6: return 0.0
    w = np.exp(-u**2 / 2); w /= w.sum()
    # smeared(x) = sum_u w(u) * B(x e^{-s u}) * e^{-s u}^? : photon number conserved; intensity per log-energy -> use occupation smoothing
    # I(x) ~ x^3 n(x); energies scaled by e^{s u}: n_sm(x) = sum w n(x e^{-s u}) (number spectrum per ln E shifts rigidly)
    n = lambda y: 1 / np.expm1(y)
    nsm = sum(wi * n(x * np.exp(-s * ui)) for wi, ui in zip(w, u))
    return float(np.max(np.abs(x**3 * nsm - B)) / peak)
s_FIRAS = brentq(lambda s: dist(s) - 5e-5, 1e-5, 1.0)
s_PIX = brentq(lambda s: dist(s) - 5e-8, 1e-7, 1e-2)
l_CMB = 10**brentq(lambda lg: s2(10**lg) - s_FIRAS**2, -34, -10)
l_PIX = 10**brentq(lambda lg: s2(10**lg) - s_PIX**2, -34, -10)
l_CMB_05 = 10**brentq(lambda lg: s2(10**lg, 0.5) - s_FIRAS**2, -34, -10)
lo, hi = 1.2e-22, 1e-19
share = (np.log10(min(l_PIX, hi)) - np.log10(max(l_CMB, lo))) / (np.log10(hi) - np.log10(max(l_CMB, lo)))
# C3: equivalent k1 at CMB peak energy today (2.82 kT, T0 2.725 K)
E = 2.82 * 1.380649e-23 * 2.725
N = (l_CMB / lP)**4; delta = N**(-0.47); tau = l_CMB / c
k1_eq = E * delta**2 / (2 * tau)
out = dict(s_FIRAS=s_FIRAS, s_PIXIE=s_PIX, l_CMB_m=l_CMB, l_CMB_m_exponent05=l_CMB_05, l_PIXIE_m=l_PIX,
           C1=bool(l_CMB < 1e-19), new_window_m=[max(l_CMB, lo), hi], C2_band_m=[l_CMB, l_PIX], C2_log_share_of_window=float(share),
           k1_eq_SI=k1_eq, DPS_k1_bound_SI=3e-44, s_at_old_edge_1p2e22=float(np.sqrt(s2(1.2e-22))))
json.dump(out, open('staticcmb.json', 'w'), indent=1); print(json.dumps(out, indent=1))
