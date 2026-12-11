"""v288 (see knotprobe_predeclared.md): Skyrme hedgehog with Gyre's stiffness f_pi = 92.1 MeV; e fitted to the Delta-N splitting."""
import numpy as np, json
from scipy.integrate import solve_ivp, trapezoid
from scipy.optimize import brentq
HBARC = 0.1973269804  # GeV fm

def rhs(x, y, b):
    F, P = y; s, s2 = np.sin(F), np.sin(2 * F)
    A = x * x / 4 + 2 * s * s
    return [P, (-(x / 2) * P - s2 * P * P + s2 / 4 + s * s * s2 / (x * x) + (b * b / 4) * x * x * s) / A]

def shoot(a, b, xmax):
    x0 = 1e-4
    ev1 = lambda x, y, b: y[0]; ev1.terminal = True; ev1.direction = -1           # F crosses 0 -> a too large
    ev2 = lambda x, y, b: y[1]; ev2.terminal = True; ev2.direction = 1            # F' turns positive -> a too small
    s = solve_ivp(rhs, [x0, xmax], [np.pi - a * x0, -a], args=(b,), events=[ev1, ev2], rtol=1e-11, atol=1e-13, dense_output=True)
    return s

def profile(b, xmax):
    lo, hi = 0.5, 6.0
    for _ in range(200):
        a = 0.5 * (lo + hi); s = shoot(a, b, xmax)
        if s.t_events[0].size: hi = a
        elif s.t_events[1].size: lo = a
        else: break
        if hi - lo < 1e-13: break
    s = shoot(a, b, xmax); xe = s.t[-1]
    x = np.linspace(1e-4, xe, 200001); F, P = s.sol(x)
    return a, x, np.clip(F, 0, np.pi), P, xe

def integrals(b, xmax):
    a, x, F, P, xe = profile(b, xmax)
    s2 = np.sin(F)**2
    m = trapezoid(x**2 * ((P**2 + 2 * s2 / x**2) / 8 + (s2 / x**2) * (s2 / x**2 + 2 * P**2) / 2 + b * b * (1 - np.cos(F)) / 4), x)
    br = s2 * (1 + 4 * (P**2 + s2 / x**2))
    Lam = trapezoid(x**2 * br, x)
    r2v = trapezoid(x**4 * br, x) / Lam
    bnorm = trapezoid(-(2 / np.pi) * s2 * P, x)
    r2s = trapezoid(-(2 / np.pi) * x**2 * s2 * P, x) / bnorm
    return dict(a=a, m=m, Lam=Lam, r2s_x=r2s, r2v_x=r2v, xend=xe, bnorm=bnorm)

def physical(Fpi, e, mpi, xmax=80):
    b = mpi / (e * Fpi); I = integrals(b, xmax)
    M = 4 * np.pi * Fpi / e * I['m']; lam = (2 * np.pi / 3) * I['Lam'] / (e**3 * Fpi)
    L = HBARC / (e * Fpi)       # fm per unit x
    r2s, r2v = I['r2s_x'] * L**2, I['r2v_x'] * L**2
    return dict(e=e, beta=b, M_cl=M, MN=M + 3 / (8 * lam), MD=M + 15 / (8 * lam), split=3 / (2 * lam),
                r_s=np.sqrt(r2s), r_v=np.sqrt(r2v), r_p=np.sqrt((r2s + r2v) / 2), rn2=(r2s - r2v) / 2, unit_fm=L,
                m_int=I['m'], Lam=I['Lam'], slope=I['a'], xend=I['xend'], bnorm=I['bnorm'])

out = {}
# T0 validation (massless; isovector radius diverges in the chiral limit - not reported)
t0 = physical(0.129, 5.45, 0.0, xmax=60)
out['T0'] = dict(MN=t0['MN'], MD=t0['MD'], r_s=t0['r_s'], m_int=t0['m_int'], Lam=t0['Lam'], slope=t0['slope'])
out['T0_pass'] = bool(abs(t0['MN'] / 0.939 - 1) < 0.01 and abs(t0['MD'] / 1.232 - 1) < 0.01 and abs(t0['r_s'] / 0.59 - 1) < 0.03)
print('T0', out['T0'], out['T0_pass'], flush=True)
# P1-P3: Gyre's stiffness, e from the Delta-N splitting
Fpi, mpi = 0.1842, 0.1380
e = brentq(lambda e: physical(Fpi, e, mpi)['split'] - 0.2931, 3.0, 9.0, xtol=1e-6)
R = physical(Fpi, e, mpi); out['fit'] = {k: float(v) for k, v in R.items()}
out['P1'] = dict(r_p=R['r_p'], target=0.8409, dev=R['r_p'] / 0.8409 - 1, grade='PASS' if abs(R['r_p'] / 0.8409 - 1) <= 0.15 else 'FAIL')
out['P2'] = dict(rn2=R['rn2'], target=-0.1155, grade='PASS' if R['rn2'] < 0 and abs(R['rn2'] / -0.1155 - 1) <= 0.5 else 'FAIL')
out['P3'] = dict(MN=R['MN'], excess=R['MN'] / 0.9389 - 1, grade='FAIL' if R['MN'] / 0.9389 - 1 > 0.2 else 'PASS')
# P4: tube of pion wall
fpi = Fpi / 2; sw = 8 * fpi**2 * mpi; r = R['unit_fm'] / HBARC          # GeV^-1
sig = 2 * np.pi * r * sw
out['P4'] = dict(wall_GeV3=sw, tube_radius_fm=R['unit_fm'], sigma_GeV2=sig, sqrt_sigma_MeV=1000 * np.sqrt(sig), lattice=0.19,
                 ratio=sig / 0.19, grade='PASS' if 0.5 <= sig / 0.19 <= 2 else 'FAIL',
                 tube_radius_needed_fm=0.19 / (2 * np.pi * sw) * HBARC)
print(json.dumps({k: out[k] for k in ('fit', 'P1', 'P2', 'P3', 'P4')}, indent=1))
json.dump(out, open('knotprobe.json', 'w'), indent=1)
