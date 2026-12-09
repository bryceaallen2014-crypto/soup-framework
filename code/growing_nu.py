import numpy as np
from scipy.integrate import quad, solve_ivp, cumulative_trapezoid
from scipy.interpolate import interp1d
from scipy.optimize import brentq
import cosmo
from cosmo import C, Model, total, omega_r
TNU0 = 1.676e-4                      # eV
MRAT = np.array([2.25, 8.94, 50.18]) / 61.37   # mass ratios (normal ordering, section 26), all scale together
# tables: rho/T^4 and p/T^4 per species (nu + nubar) vs y = m/T
ys = np.concatenate([[0], np.geomspace(1e-3, 1e5, 400)])
def rho_int(y): return quad(lambda q: q**2*np.sqrt(q*q+y*y)/(np.exp(q)+1), 0, 60 + 0*y, limit=200)[0]/np.pi**2
def p_int(y): return quad(lambda q: q**4/np.sqrt(q*q+y*y)/(np.exp(q)+1), 0, 60, limit=200)[0]/(3*np.pi**2)
R = np.array([rho_int(y) for y in ys]); P = np.array([p_int(y) for y in ys])
lr = interp1d(np.log(ys+1e-12), np.log(R), fill_value='extrapolate'); lp = interp1d(np.log(ys+1e-12), np.log(P), fill_value='extrapolate')
def nu_rho_p(sum_m, a, h):
    """total neutrino rho, p in units of critical density today"""
    rc = 8.09e-11 * h**2                 # eV^4
    T = TNU0 / a
    rho = 0.0; p = 0.0
    for r in MRAT:
        y = sum_m * r / T
        if y > 3e4:   # fully non-relativistic: rho = m n, n = 3 zeta(3)/(2 pi^2) T^3 * (4/3?) -> use table limit scaling
            n = 3*1.2020569/(2*np.pi**2) * T**3   # nu + nubar number density per species (g=2: 2*(3/4)*zeta3/pi^2 T^3)
            rho += sum_m*r*n; p += 0.0
        else:
            ly = np.log(y + 1e-12)
            rho += np.exp(lr(ly)) * T**4; p += np.exp(lp(ly)) * T**4
    return rho/rc, p/rc

def gn_sol(alpha, b, lnm, h, Ob, Oc, Og):
    """field psi with U = exp(-alpha psi), neutrino masses sum = exp(lnm + b psi) eV"""
    def rhs(x, y):
        t, ps, pd = y
        a = np.exp(x)
        sm = np.exp(lnm + b*ps)
        rn, pn = nu_rho_p(sm, a, h)
        U = np.exp(-alpha*ps)
        E = np.sqrt(Og/a**4 + (Ob+Oc)/a**3 + rn + (0.5*pd**2 + U)/3)
        return [1/E, pd/E, (-3*E*pd + alpha*U - 3*b*(rn - 3*pn))/E]
    x0 = np.log(1e-6); Or = Og
    # start on early scaling attractor: in radiation era Omega_phi = 4/alpha^2; set U accordingly
    a0 = 1e-6; rho_r = Og/a0**4 * (1 + 3*7/8*(4/11)**(4/3))
    U0 = 3 * (4/alpha**2) * rho_r / 2.0
    ps0 = -np.log(U0)/alpha
    return solve_ivp(rhs, [x0, 0.0], [1e-12/(2*np.sqrt(Or)), ps0, 0.0], method='Radau', rtol=1e-7, atol=1e-10, dense_output=True)

def make(p):
    """p = [h, ob, oc, alpha, b]; returns Model-like object usable by cosmo chi2 functions"""
    h, ob, oc, alpha, b = p
    M = Model.__new__(Model); M.kind = 'gnu'; M.h, M.ob, M.oc = h, ob, oc; M.ok = True
    Og = 2.469e-5/h**2; Ob = ob/h**2; Oc = oc/h**2
    M.Or = Og*(1 + 3.046*7/8*(4/11)**(4/3)); M.Om = (ob+oc)/h**2   # early values for CMB/rd helpers
    if alpha <= 1 or b <= 0:
        M.ok = False; return M
    def resid(lnm):
        s = gn_sol(alpha, b, lnm, h, Ob, Oc, Og); y = s.sol(0.0)
        sm = np.exp(lnm + b*y[1]); rn, pn = nu_rho_p(sm, 1.0, h)
        return Og + Ob + Oc + rn + (0.5*y[2]**2 + np.exp(-alpha*y[1]))/3 - 1
    try:
        grid = np.linspace(-40, 40, 33); vals = [resid(l) for l in grid]
        k = [i for i in range(len(grid)-1) if np.sign(vals[i]) != np.sign(vals[i+1])]
        if not k: M.ok = False; return M
        lnm = brentq(resid, grid[k[0]], grid[k[0]+1], xtol=1e-8)
    except Exception:
        M.ok = False; return M
    s = gn_sol(alpha, b, lnm, h, Ob, Oc, Og)
    M.sol, M.lnm, M.alpha, M.b = s, lnm, alpha, b
    y0 = s.sol(0.0); M.sum_today = np.exp(lnm + b*y0[1]); M.t0_gyr = y0[0]*9.7779/h
    z = np.concatenate([np.linspace(0, 3, 500), np.geomspace(3.01, 1200, 500)]); a = 1/(1+z)
    Y = s.sol(np.log(a))
    rn = np.array([nu_rho_p(np.exp(lnm + b*Y[1][i]), a[i], h)[0] for i in range(len(a))])
    rde = (0.5*Y[2]**2 + np.exp(-alpha*Y[1]))/3
    M.zg = z; M.rde = rde; M.rn = rn; M.psi = Y[1]
    M.de = rde + rn - M.Or*0 - (Og*(3.046*7/8*(4/11)**(4/3)))/a**4   # 'effective DE' = field + neutrinos minus massless-nu radiation
    M.E = np.sqrt(Og/a**4 + (Ob+Oc)/a**3 + rn + rde)
    M.ODE = rde[0]
    chi = cumulative_trapezoid(1/M.E, z, initial=0)*C/(100*h)
    M.chi = interp1d(z, chi, kind='cubic'); M.Ei = interp1d(z, M.E, kind='cubic')
    return M
def tot(p):
    M = make(p)
    if not M.ok: return 1e10
    try:
        return M.chi2_bao() + M.chi2_cmb() + M.chi2_sn()
    except Exception:
        return 1e10
