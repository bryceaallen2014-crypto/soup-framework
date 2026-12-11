"""Model functions copied unchanged from qcdde2.py (v283) for reuse by v284.
v283 (see qcdde2_predeclared.md): Zhitnitsky refined QCD dark energy (arXiv 2606.20036) vs DESI DR2 + Planck + Pantheon+.
rho_DE = 3 Hbar H beta(z)/(8 pi G), beta logistic with beta(-1) = 1. Control: rho_DE = rho_0 beta(z)/beta(0)."""
import numpy as np, json
from scipy.optimize import minimize
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import interp1d
from cosmo import Model, C

def beta(z, zq, dz):
    A = 1 + np.exp((-1 - zq) / dz)
    return A / (1 + np.exp(np.clip((z - zq) / dz, -700, 700)))

def make(p, variant):
    h, ob, oc, zq, dz = p
    M = Model('lcdm', [h, ob, oc])
    if not (0 < zq < 3 and 0.01 <= dz <= 3):
        M.ok = False; return M
    Om, Or = M.Om, M.Or; z = M.zg; X = Om * (1 + z)**3 + Or * (1 + z)**4
    Ode = 1 - Om - Or; bz = beta(z, zq, dz); b0 = beta(0.0, zq, dz)
    if variant == 'QCD':
        b = Ode / b0                       # Hbar / H0
        E = b * bz / 2 + np.sqrt((b * bz / 2)**2 + X)
        de = b * bz * E; M.Hbar_over_H0 = b
    else:                                  # control: same switch on a constant
        de = Ode * bz / b0
        E = np.sqrt(X + de)
    M.E = E; M.de = de; M.ODE = Ode
    chi = cumulative_trapezoid(1 / E, z, initial=0) * C / (100 * h)
    M.chi = interp1d(z, chi, kind='cubic'); M.Ei = interp1d(z, E, kind='cubic')
    return M

def chi2(p, v):
    try:
        M = make(p, v); return M.chi2(('bao', 'cmb', 'sn')) if M.ok else 1e10
    except Exception:
        return 1e10

