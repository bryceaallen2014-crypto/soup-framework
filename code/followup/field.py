"""Free light as a field in a well at the floor level, opened by clumping, damped by Hubble friction (derived):
    d2y/dt2 + g H dy/dt + m^2 f_coll(t) (y - y_out) = 0,   g = 3 (standard Hubble friction) unless fitted.
Dark matter pays per particle: du/dx = -a^3 dy/dx (as in drivers.py). Units: H0 = 1.  Free numbers: m (and g if fitted)."""
import sys, numpy as np
sys.path.insert(0, '/home/claude/soup_src'); sys.path.insert(0, '/home/claude/work')
import cosmo, drivers
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.interpolate import interp1d
from scipy.optimize import brentq
def sol(m, g, yout, Ob, Oce, Or, xs, S):
    def rhs(x, Y):
        t, y, v, u = Y; a = np.exp(x)
        E = np.sqrt(max(Or / a**4 + (Ob + u) / a**3 + y, 1e-300)); f = np.interp(x, xs, S)
        return [1 / E, v / E, (-g * E * v - m * m * f * (y - yout)) / E, -a**3 * v / E]
    return solve_ivp(rhs, [np.log(1e-7), 0.0], [1e-14 / (2 * np.sqrt(Or)), 0, 0, Oce], method='LSODA', rtol=1e-7, atol=1e-12, dense_output=True)
class Fld(cosmo.Model):
    def __init__(self, p, g=3.0):
        h, wb, wc, m = p[:4]
        if len(p) > 4: g = p[4]
        self.kind = 'fld'; self.h, self.ob, self.oc = h, wb, wc
        self.Om = (wb + wc + cosmo.WNU) / h**2; self.Or = cosmo.omega_r(h); self.ok = False
        if m <= 0 or g < 0: return
        Ob = (wb + cosmo.WNU) / h**2; Oce = wc / h**2; xs, S = drivers.drive_table('c', self.Om, self.Or)
        f = lambda Y: (lambda v: self.Or + Ob + v[3] + v[1] - 1)(sol(m, g, Y, Ob, Oce, self.Or, xs, S).sol(0.0))
        try: yo = brentq(f, 0.05, 8.0, xtol=1e-7)
        except Exception: return
        s = sol(m, g, yo, Ob, Oce, self.Or, xs, S); self.s = s; self.Oce = Oce; self.yout = yo
        z = np.concatenate([np.linspace(0, 3, 600), np.geomspace(3.01, 1200, 600)]); a = 1 / (1 + z); Y = s.sol(np.log(a))
        if np.any(Y[3] < 0): return
        self.Oc0 = Y[3][0]; self.ODE = Y[1][0]
        self.de = np.clip(Y[1], 0, None) + (Y[3] - Oce) / a**3
        self.zg = z; self.E = np.sqrt(self.Or * (1 + z)**4 + (Ob + Y[3]) * (1 + z)**3 + Y[1])
        chi = cumulative_trapezoid(1 / self.E, z, initial=0) * cosmo.C / (100 * h)
        self.chi = interp1d(z, chi, kind='cubic'); self.Ei = interp1d(z, self.E, kind='cubic'); self.ok = True
