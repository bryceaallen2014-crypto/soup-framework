"""Exact axisymmetric minimal surfaces in the conformally flat ball ds = |dx| / (1 + kappa r^2) (v344).
Profile curves are geodesics of the 2D metric F^2 |dx|^2, F = rho Omega^2; solved by shooting to the cap rim on r = 1."""
import math, numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def rhs(s, y, kap):
    rho, z, phi, A = y; q = 1 + kap * (rho * rho + z * z)
    ur = 1 / rho - 4 * kap * rho / q; uz = -4 * kap * z / q
    F = rho / q**2
    return [math.cos(phi), math.sin(phi), -math.sin(phi) * ur + math.cos(phi) * uz, 2 * math.pi * F]
def hit(s, y, kap): return y[0]**2 + y[1]**2 - 1.0
hit.terminal = True; hit.direction = 1
def shoot(y0, kap):
    sol = solve_ivp(rhs, [0, 6], y0, args=(kap,), events=hit, rtol=1e-10, atol=1e-12, max_step=0.01)
    if sol.t_events[0].size == 0: return None
    return sol.y_events[0][0]
def cap_area(f, kap):
    """surface from the axis (perpendicular) to the rim circle of a cap of area fraction f (around +z)."""
    th = math.acos(1 - 2 * f); h = math.cos(th); eps = 1e-5
    def g(z0):
        y = shoot([eps, z0, 0.0, 0.0], kap); return (y[1] - h) if y is not None else np.nan
    zs = np.linspace(-0.999, 0.999, 401); gs = np.array([g(z) for z in zs]); best = None
    for i in range(len(zs) - 1):
        if np.isfinite(gs[i]) and np.isfinite(gs[i + 1]) and gs[i] * gs[i + 1] < 0:
            z0 = brentq(g, zs[i], zs[i + 1], xtol=1e-12); A = shoot([eps, z0, 0.0, 0.0], kap)[3]
            best = A if best is None else min(best, A)
    return best
def tube_area(f, kap):
    """connected surface between the rims of two opposite caps: neck at z = 0 (by symmetry), doubled."""
    th = math.acos(1 - 2 * f); h = math.cos(th)
    def g(rn):
        y = shoot([rn, 0.0, math.pi / 2, 0.0], kap); return (y[1] - h) if y is not None else np.nan
    rs = np.linspace(0.005, 0.999, 400); gs = np.array([g(r) for r in rs]); best = None
    for i in range(len(rs) - 1):
        if np.isfinite(gs[i]) and np.isfinite(gs[i + 1]) and gs[i] * gs[i + 1] < 0:
            rn = brentq(g, rs[i], rs[i + 1], xtol=1e-12); A = 2 * shoot([rn, 0.0, math.pi / 2, 0.0], kap)[3]
            best = A if best is None else min(best, A)
    return best
def tg_cap_area(f, kap, n=20000):
    """exact totally geodesic disk (constant curvature 4 kappa): coordinate sphere with |c|^2 - R^2 = -1/kappa through the rim."""
    th = math.acos(1 - 2 * f); a, h = math.sin(th), math.cos(th)
    if abs(kap) < 1e-12: return math.pi * a * a
    zc = (1 - 1 / kap) / (2 * h); Rs = math.sqrt(a * a + (h - zc)**2)
    za = zc + Rs if abs(zc + Rs) < 1 else zc - Rs                          # axis point inside the ball
    ps_a = math.atan2(0.0, za - zc); ps_r = math.atan2(a, h - zc)
    ps = np.linspace(ps_a, ps_r, n); rho = Rs * np.abs(np.sin(ps)); z = zc + Rs * np.cos(ps)
    q = 1 + kap * (rho**2 + z**2); F = rho / q**2; ds = Rs * np.abs(np.diff(ps))
    return float(np.sum(2 * math.pi * 0.5 * (F[1:] + F[:-1]) * ds))
