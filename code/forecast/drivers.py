"""Step 3: flagship exchange machinery with DERIVED drive rules (no fitted opening exponent).
dy/dx = 3F;  tau dF/dt = k*S(x)*(y_out - y) - F;  dark matter loses a^3 dy (energy-conserving, as shadow.py).
Drives S(x), each normalised to 1 today:
  'h' horizon:   S = (H0/H)^2 / today's value -> Hubble-horizon area (translation boundary picture)
  'c' clumping:  S = f_coll(>1e8 Msun/h), Press-Schechter, sigma(1e8)=5.69 (CAMB, Planck-like), LCDM growth
  'b' entropy:   S = (rho_BH / rho_BH,0)^2, rho_BH = integral of Madau & Dickinson (2014) SFR history
                 (black-hole accretion tracks star formation); entropy ~ sum M^2 with masses growing together."""
import sys, numpy as np
sys.path.insert(0, '/home/claude/soup_src')
import cosmo
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.interpolate import interp1d
from scipy.optimize import brentq
from scipy.special import erfc
SIG8M = 5.688
_NCACHE = {}
def drive_table(kind, Om, Or):
    if kind.startswith('n') and kind in _NCACHE: return _NCACHE[kind]
    xs = np.linspace(np.log(1e-7), 0, 600 if not kind.startswith('n') else 300); a = np.exp(xs)
    if kind in ('c', 'hc') or kind.startswith('cH'):
        D = cosmo.D_lcdm(a, Om); D = D / D[-1]
        return xs, erfc(1.686 / (np.sqrt(2) * SIG8M * np.maximum(D, 1e-30))) / erfc(1.686 / (np.sqrt(2) * SIG8M))
    if kind == 'b':
        z = 1 / a - 1; psi = 0.015 * (1 + z)**2.7 / (1 + ((1 + z) / 2.9)**5.6)
        E = np.sqrt(Or / a**4 + Om / a**3 + (1 - Om - Or)); dt = 1 / E  # dt/dx in 1/H0 units
        rho = cumulative_trapezoid(psi * dt, xs, initial=0); return xs, (rho / rho[-1])**2
    if kind.startswith('n'):
        # lightest neutrino becoming non-relativistic: S = 1 - 3 w_nu(a), Fermi-Dirac relic, mass fixed (meV in name)
        m = float(kind[1:]) * 1e-3; T0 = 1.6757e-4; qs = np.linspace(1e-4, 30, 3000); fd = qs**2 / (np.exp(qs) + 1)
        S = []
        for aa in a:
            mt = m * aa / T0; E = np.sqrt(qs**2 + mt**2)
            rho = np.trapezoid(fd * E, qs); P = np.trapezoid(fd * qs**2 / (3 * E), qs); S.append(1 - 3 * P / rho)
        S = np.array(S); _NCACHE[kind] = (xs, S / S[-1]); return _NCACHE[kind]
    if kind == 'b1':
        z = 1 / a - 1; psi = 0.015 * (1 + z)**2.7 / (1 + ((1 + z) / 2.9)**5.6)
        E = np.sqrt(Or / a**4 + Om / a**3 + (1 - Om - Or)); rho = cumulative_trapezoid(psi / E, xs, initial=0); return xs, rho / rho[-1]
    return xs, None
EXCH = 1.0
def sol(kind, k, tau_gyr, yout, h, Ob, Oce, Or, xs, S):
    tau = tau_gyr if kind.startswith('cH') else tau_gyr * h / 9.7779
    def rhs(x, Y):
        t, y, F, u = Y; a = np.exp(x)
        E = np.sqrt(max(Or / a**4 + (Ob + u) / a**3 + y, 1e-300))
        s = k * np.interp(x, xs, S) if kind.startswith('cH') else k if kind == 'e' else k / E**2 if kind == 'h' else (k * np.interp(x, xs, S) / E**2 if kind == 'hc' else k * np.interp(x, xs, S))
        T = tau / E if kind.startswith('cH') else tau  # 'cH': momentum = c / H at every moment
        return [1 / E, 3 * F, (s * (yout - y) - F) / (T * E), -EXCH * a**3 * 3 * F]
    return solve_ivp(rhs, [np.log(1e-7), 0.0], [1e-14 / (2 * np.sqrt(Or)), 0, 0, Oce], method='LSODA', rtol=1e-7, atol=1e-12, dense_output=True)
class Drv(cosmo.Model):
    def __init__(self, kind, p):
        h, wb, wc, k, tau = p
        self.kind = 'drv_' + kind; self.h, self.ob, self.oc = h, wb, wc
        self.Om = (wb + wc + cosmo.WNU) / h**2; self.Or = cosmo.omega_r(h); self.ok = False
        if k <= 0 or tau <= 0.05: return
        Ob = (wb + cosmo.WNU) / h**2; Oce = wc / h**2; xs, S = drive_table(kind, self.Om, self.Or)
        f = lambda Y: (lambda v: self.Or + Ob + v[3] + v[1] - 1)(sol(kind, k, tau, Y, h, Ob, Oce, self.Or, xs, S).sol(0.0))
        try: yo = brentq(f, 0.2, 5.0, xtol=1e-7)
        except Exception: return
        s = sol(kind, k, tau, yo, h, Ob, Oce, self.Or, xs, S); self.s = s; self.Ob_ = Ob; self.Oce = Oce; self.yout = yo
        z = np.concatenate([np.linspace(0, 3, 600), np.geomspace(3.01, 1200, 600)]); a = 1 / (1 + z); Y = s.sol(np.log(a))
        if np.any(Y[3] < 0): return
        self.Oc0 = Y[3][0]; self.ODE = Y[1][0]
        self.de = np.clip(Y[1], 0, None) + (Y[3] - Oce) / a**3
        self.zg = z; self.E = np.sqrt(self.Or * (1 + z)**4 + (Ob + Y[3]) * (1 + z)**3 + Y[1])
        chi = cumulative_trapezoid(1 / self.E, z, initial=0) * cosmo.C / (100 * h)
        self.chi = interp1d(z, chi, kind='cubic'); self.Ei = interp1d(z, self.E, kind='cubic'); self.ok = True
    def ODE_early(self, a):
        Y = self.s.sol(np.log(max(a, 1e-7))); return max(Y[1], 0) + (Y[3] - self.Oce) / a**3
