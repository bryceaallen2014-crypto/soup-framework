"""Fit LCDM, CPL (w0wa) and the soup pipeline model to DESI DR2 BAO + Planck 2018
distance priors + Pantheon+ supernovae."""
import numpy as np, pandas as pd, sys
from scipy.integrate import solve_ivp, cumulative_trapezoid, quad
from scipy.interpolate import interp1d
from scipy.optimize import minimize, brentq

C = 299792.458
NEFF = 3.046
WNU = 0.000645  # omega_nu h^2 for sum m_nu = 0.06 eV; step 4 varies it
# ---------------- data ----------------
BD = '/tmp/bao_data/desi_bao_dr2/'
bao = pd.read_csv(BD + 'desi_gaussian_bao_ALL_GCcomb_mean.txt', sep=r'\s+', comment='#', header=None, names=['z', 'v', 'q'])
bao_icov = np.linalg.inv(np.loadtxt(BD + 'desi_gaussian_bao_ALL_GCcomb_cov.txt'))

cmb_mean = np.array([1.7502, 301.471, 0.02236])
sig = np.array([0.0046, 0.0895, 0.00015])
corr = np.array([[1, .46, -.66], [.46, 1, -.33], [-.66, -.33, 1]])
cmb_icov = np.linalg.inv(corr * np.outer(sig, sig))

SD = '/tmp/DataRelease/Pantheon+_Data/4_DISTANCES_AND_COVAR/'
sn = pd.read_csv(SD + 'Pantheon+SH0ES.dat', sep=r'\s+')
cov = np.loadtxt(SD + 'Pantheon+SH0ES_STAT+SYS.cov', skiprows=1).reshape(len(sn), len(sn))
m = (sn.zHD > 0.01).values & (sn.IS_CALIBRATOR == 0).values
sn = sn[m]; cov = cov[np.ix_(m, m)]
sn_icov = np.linalg.inv(cov)
sn_z, sn_zhel, sn_mu = sn.zHD.values, sn.zHEL.values, sn.MU_SH0ES.values

# ---------------- background ----------------
def omega_r(h):
    og = 2.469e-5 / h**2
    return og * (1 + 0.2271 * NEFF)

def pipeline_g(tau_o, zeta, h, R_inf, Om, Or):
    """Integrate a(t) with DE density = R_inf * g(t), g unit step response of
    tau_p g'' + g' + kappa (g - 1) = 0, g(0)=g'(0)=0. Times in units of 1/H0."""
    H0_gyr = h / 9.7779
    tp = tau_o / (2 * zeta) * H0_gyr
    ka = 1 / (2 * zeta * tau_o) / H0_gyr
    def rhs(x, y):
        t, g, phi = y
        a = np.exp(x)
        E = np.sqrt(Or / a**4 + Om / a**3 + R_inf * max(g, 0) + 1e-300)
        return [1 / E, phi / E, (ka * (1 - g) - phi) / (tp * E)]
    x0 = np.log(1e-7)
    t0 = 1e-14 / (2 * np.sqrt(Or))  # radiation era t = a^2 / (2 sqrt(Or))
    sol = solve_ivp(rhs, [x0, np.log(3.0)], [t0, 0, 0], rtol=1e-8, atol=1e-12, dense_output=True)
    return sol

class Model:
    def __init__(self, kind, p):
        self.kind = kind
        h, ob, oc = p[:3]
        self.h, self.ob, self.oc = h, ob, oc
        self.Om = (ob + oc + WNU) / h**2
        self.Or = omega_r(h)
        self.ODE = 1 - self.Om - self.Or
        self.ok = True
        z = np.concatenate([np.linspace(0, 3, 600), np.geomspace(3.01, 1200, 600)])
        a = 1 / (1 + z)
        if kind == 'lcdm':
            de = self.ODE * np.ones_like(z)
        elif kind == 'cpl':
            w0, wa = p[3:5]
            de = self.ODE * a**(-3 * (1 + w0 + wa)) * np.exp(-3 * wa * (1 - a))
        elif kind == 'pipe':
            tau_o, zeta = p[3:5]
            if tau_o <= 0 or zeta <= 0:
                self.ok = False; return
            def resid(R):
                s = pipeline_g(tau_o, zeta, h, R, self.Om, self.Or)
                return R * s.sol(0.0)[1] - self.ODE
            try:
                R = brentq(resid, 0.05 * self.ODE, 50 * self.ODE, xtol=1e-7)
            except ValueError:
                self.ok = False; return
            s = pipeline_g(tau_o, zeta, h, R, self.Om, self.Or)
            self.R_inf, self.sol = R, s
            de = R * np.clip(s.sol(np.log(a))[1], 0, None)
            self.t0_gyr = s.sol(0.0)[0] * 9.7779 / h
        self.zg = z
        self.E = np.sqrt(self.Or * (1 + z)**4 + self.Om * (1 + z)**3 + de)
        self.de = de
        chi = cumulative_trapezoid(1 / self.E, z, initial=0) * C / (100 * h)
        self.chi = interp1d(z, chi, kind='cubic')
        self.Ei = interp1d(z, self.E, kind='cubic')

    def rd(self):
        return 147.05 * (self.ob / 0.02236)**-0.13 * ((self.ob + self.oc) / 0.1432)**-0.23 * (NEFF / 3.04)**-0.1

    def chi2_bao(self):
        rd = self.rd(); th = []
        for z, q in zip(bao.z, bao.q):
            DM = self.chi(z); DH = C / (100 * self.h * self.Ei(z))
            th.append({'DM_over_rs': DM, 'DH_over_rs': DH, 'DV_over_rs': (z * DM**2 * DH)**(1 / 3)}[q] / rd)
        d = np.array(th) - bao.v.values
        return d @ bao_icov @ d

    def chi2_cmb(self):
        ob, om = self.ob, self.ob + self.oc
        g1 = 0.0783 * ob**-0.238 / (1 + 39.5 * ob**0.763)
        g2 = 0.560 / (1 + 21.1 * ob**1.81)
        zs = 1048 * (1 + 0.00124 * ob**-0.738) * (1 + g1 * om**g2)
        og = 2.469e-5
        H0 = 100 * self.h
        f = lambda a: 1 / (a**2 * H0 * np.sqrt(self.Or / a**4 + self.Om / a**3 + self.ODE_early(a)) * np.sqrt(3 * (1 + 3 * ob / (4 * og) * a)))
        rs = C * quad(f, 1e-8, 1 / (1 + zs), limit=200)[0]
        DM = self.chi(zs)
        R = np.sqrt(self.Om) * 100 * self.h * DM / C
        lA = np.pi * DM / rs
        d = np.array([R, lA, ob]) - cmb_mean
        return d @ cmb_icov @ d

    def ODE_early(self, a):
        return float(np.interp(1 / a - 1, self.zg, self.de))

    def chi2_sn(self):
        dl = (1 + sn_zhel) * self.chi(sn_z)
        d = sn_mu - 5 * np.log10(dl) - 25
        A = d @ sn_icov @ d; B = np.sum(sn_icov @ d); Cc = sn_icov.sum()
        return A - B**2 / Cc

    def chi2(self, use=('bao', 'cmb', 'sn')):
        if not self.ok:
            return 1e10
        return sum(getattr(self, 'chi2_' + u)() for u in use)

def total(kind, p, use):
    try:
        return Model(kind, p).chi2(use)
    except Exception:
        return 1e10

# ---- Hubble-damped model: g'' + gam*H g' + m^2 (g-1) = 0, g(0)=g'(0)=0, m in units of H0 ----
def hub_g(m, gam, R_inf, Om, Or):
    def rhs(x, y):
        t, g, phi = y
        a = np.exp(x)
        E = np.sqrt(Or / a**4 + Om / a**3 + R_inf * max(g, 0) + 1e-300)
        return [1 / E, phi / E, (m**2 * (1 - g) - gam * E * phi) / E]
    x0 = np.log(1e-7)
    return solve_ivp(rhs, [x0, np.log(3.0)], [1e-14 / (2 * np.sqrt(Or)), 0, 0], rtol=1e-8, atol=1e-12, dense_output=True)

_orig_init = Model.__init__
def _init(self, kind, p):
    if kind not in ('hub1', 'hub2'):
        return _orig_init(self, kind, p)
    self.kind = kind
    h, ob, oc = p[:3]
    self.h, self.ob, self.oc = h, ob, oc
    self.Om = (ob + oc + 0.000645) / h**2
    self.Or = omega_r(h); self.ODE = 1 - self.Om - self.Or; self.ok = True
    m = p[3]; gam = 3.0 if kind == 'hub1' else p[4]
    if m <= 0 or gam <= 0:
        self.ok = False; return
    def resid(R):
        return R * hub_g(m, gam, R, self.Om, self.Or).sol(0.0)[1] - self.ODE
    try:
        R = brentq(resid, 0.05 * self.ODE, 50 * self.ODE, xtol=1e-7)
    except ValueError:
        self.ok = False; return
    s = hub_g(m, gam, R, self.Om, self.Or)
    self.R_inf, self.sol, self.m, self.gam = R, s, m, gam
    z = np.concatenate([np.linspace(0, 3, 600), np.geomspace(3.01, 1200, 600)]); a = 1 / (1 + z)
    de = R * np.clip(s.sol(np.log(a))[1], 0, None)
    self.t0_gyr = s.sol(0.0)[0] * 9.7779 / h
    self.zg = z; self.de = de
    self.E = np.sqrt(self.Or * (1 + z)**4 + self.Om * (1 + z)**3 + de)
    chi = cumulative_trapezoid(1 / self.E, z, initial=0) * C / (100 * h)
    self.chi = interp1d(z, chi, kind='cubic'); self.Ei = interp1d(z, self.E, kind='cubic')
Model.__init__ = _init

def set_sn(name):
    global sn_z, sn_zhel, sn_mu, sn_icov
    D = '/tmp/sn_data/'
    if name == 'pantheon+':
        return
    if name == 'union3':
        d = np.loadtxt(D + 'Union3/lcparam_full.txt', usecols=(1, 2, 4))
        c = np.loadtxt(D + 'Union3/mag_covmat.txt'); n = int(c[0]); c = c[1:].reshape(n, n)
        sn_z, sn_zhel, sn_mu = d[:, 0], d[:, 1], d[:, 2]; sn_icov = np.linalg.inv(c)
    elif name == 'desy5':
        d = pd.read_csv(D + 'DESY5/DES-SN5YR_HD.csv')
        c = np.loadtxt(D + 'DESY5/covsys_000.txt'); n = int(c[0]); c = c[1:].reshape(n, n)
        c[np.diag_indices(n)] += d.MUERR_FINAL.values**2
        sn_z, sn_zhel, sn_mu = d.zHD.values, d.zHEL.values, d.MU.values; sn_icov = np.linalg.inv(c)
    elif name == 'dovekie':
        d = pd.read_csv(D + 'DES-Dovekie/DES-Dovekie_HD.csv')
        f = np.load(D + 'DES-Dovekie/covtot_inv_000.npz'); n = int(f['nsn'][0])
        ic = np.zeros((n, n)); ic[np.triu_indices(n)] = f['cov']; il = np.tril_indices(n, -1); ic[il] = ic.T[il]
        sn_z, sn_zhel, sn_mu = d.zHD.values, d.zHEL.values, d.MU.values; sn_icov = ic
    print(name, len(sn_z), sn_icov.shape, flush=True)

# ---- self-similar pipeline: tau_p = alpha/H, kappa = beta*H (H in units of H0) ----
def ss_g(alpha, beta, R_inf, Om, Or, x_on=None):
    # inflow switches on at x_on = ln a_on (step start); before that no dark energy
    if x_on is None:
        x_on = np.log(1e-7)
    t_on = quad(lambda a: 1 / (a * np.sqrt(Or / a**4 + Om / a**3)), 1e-12, np.exp(x_on), limit=200)[0]
    def rhs(x, y):
        t, g, phi = y
        a = np.exp(x)
        E = np.sqrt(Or / a**4 + Om / a**3 + R_inf * max(g, 0) + 1e-300)
        tp = alpha / E; ka = beta * E
        return [1 / E, phi / E, (ka * (1 - g) - phi) / (tp * E)]
    s = solve_ivp(rhs, [x_on, np.log(3.0)], [t_on, 0, 0], rtol=1e-8, atol=1e-12, dense_output=True)
    class Wrap:
        def __init__(self, s): self.s = s
        def sol(self, x):
            x = np.asarray(x, dtype=float); out = self.s.sol(np.clip(x, x_on, None))
            before = x < x_on
            if out.ndim == 1:
                if before: out = out.copy(); out[1] = 0; out[2] = 0
            else:
                out[1:, before] = 0
            return out
    return Wrap(s)

_prev_init = Model.__init__
def _init_ss(self, kind, p):
    if kind not in ('ss', 'sson'):
        return _prev_init(self, kind, p)
    self.kind = kind
    h, ob, oc = p[:3]
    self.h, self.ob, self.oc = h, ob, oc
    self.Om = (ob + oc + 0.000645) / h**2; self.Or = omega_r(h); self.ODE = 1 - self.Om - self.Or; self.ok = True
    alpha, beta = p[3], p[4]
    x_on = -np.log(1 + p[5]) if kind == 'sson' else None
    if alpha <= 0 or beta <= 0 or (kind == 'sson' and p[5] <= 0):
        self.ok = False; return
    def resid(R):
        return R * ss_g(alpha, beta, R, self.Om, self.Or, x_on).sol(0.0)[1] - self.ODE
    try:
        R = brentq(resid, 0.05 * self.ODE, 50 * self.ODE, xtol=1e-7)
    except ValueError:
        self.ok = False; return
    s = ss_g(alpha, beta, R, self.Om, self.Or, x_on)
    self.R_inf, self.sol = R, s
    z = np.concatenate([np.linspace(0, 3, 600), np.geomspace(3.01, 1200, 600)]); a = 1 / (1 + z)
    de = R * np.clip(s.sol(np.log(a))[1], 0, None)
    self.t0_gyr = s.sol(0.0)[0] * 9.7779 / h; self.zg = z; self.de = de
    self.E = np.sqrt(self.Or * (1 + z)**4 + self.Om * (1 + z)**3 + de)
    chi = cumulative_trapezoid(1 / self.E, z, initial=0) * C / (100 * h)
    self.chi = interp1d(z, chi, kind='cubic'); self.Ei = interp1d(z, self.E, kind='cubic')
Model.__init__ = _init_ss

# ---- interacting vacuum: dark matter -> vacuum (w=-1) with pipeline dynamics ----
def ivac_sol(tau_o, zeta, h, R, Ob, Oc_e, Or):
    H0_gyr = h / 9.7779
    tp = tau_o / (2 * zeta) * H0_gyr
    ka = 1 / (2 * zeta * tau_o) / H0_gyr
    def rhs(x, y):
        t, g, phi, u = y
        a = np.exp(x)
        E = np.sqrt(max(Or / a**4 + (Ob + u) / a**3 + R * g, 1e-300))
        dg = phi / E
        return [1 / E, dg, (ka * (1 - g) - phi) / (tp * E), -R * a**3 * dg]
    x0 = np.log(1e-7)
    return solve_ivp(rhs, [x0, np.log(3.0)], [1e-14 / (2 * np.sqrt(Or)), 0, 0, Oc_e], rtol=1e-9, atol=1e-14, dense_output=True)

_prev2 = Model.__init__
def _init_iv(self, kind, p):
    if kind != 'ivac':
        return _prev2(self, kind, p)
    self.kind = kind
    h, ob, oc = p[:3]; tau_o, zeta = p[3:5]
    self.h, self.ob, self.oc = h, ob, oc
    self.Om = (ob + oc + 0.000645) / h**2          # early (pre-transfer) matter, used by CMB/rd
    self.Or = omega_r(h); self.ok = True
    Ob = (ob + 0.000645) / h**2; Oce = oc / h**2
    if tau_o <= 0 or zeta <= 0:
        self.ok = False; return
    def resid(R):
        s = ivac_sol(tau_o, zeta, h, R, Ob, Oce, self.Or); y = s.sol(0.0)
        return self.Or + Ob + y[3] + R * y[1] - 1
    try:
        R = brentq(resid, 0.05, 5.0, xtol=1e-9)
    except ValueError:
        self.ok = False; return
    s = ivac_sol(tau_o, zeta, h, R, Ob, Oce, self.Or)
    self.R_inf, self.sol, self.Ob_, self.Oce = R, s, Ob, Oce
    y0 = s.sol(0.0); self.Oc0 = y0[3]; self.OV0 = R * y0[1]; self.ODE = self.OV0
    self.t0_gyr = y0[0] * 9.7779 / h
    z = np.concatenate([np.linspace(0, 3, 600), np.geomspace(3.01, 1200, 600)]); a = 1 / (1 + z)
    Y = s.sol(np.log(a))
    self.rc = Y[3] / a**3; self.de = R * np.clip(Y[1], 0, None) + (Y[3] - Oce) / a**3   # effective DE vs standard DM
    self.zg = z
    self.E = np.sqrt(self.Or * (1 + z)**4 + (Ob + Y[3]) * (1 + z)**3 + R * Y[1])
    if np.any(Y[3] < 0):
        self.ok = False; return
    chi = cumulative_trapezoid(1 / self.E, z, initial=0) * C / (100 * h)
    self.chi = interp1d(z, chi, kind='cubic'); self.Ei = interp1d(z, self.E, kind='cubic')
Model.__init__ = _init_iv

# ---- knot-driven ("pushing") vacuum: tau_p V'' + V' = Gam*rho_c - kap*V ; energy from dark matter ----
def push_sol(tp_gyr, ka_gyr, Gam, h, Ob, Oc_e, Or):
    H0g = h / 9.7779
    tp = tp_gyr * H0g; ka = ka_gyr / H0g; G = Gam / H0g
    def rhs(x, y):
        t, V, phi, u = y
        a = np.exp(x)
        rc = u / a**3
        E = np.sqrt(max(Or / a**4 + (Ob + u) / a**3 + V, 1e-300))
        return [1 / E, phi / E, (G * rc - ka * V - phi) / (tp * E), -a**3 * phi / E]
    x0 = np.log(1e-7)
    return solve_ivp(rhs, [x0, np.log(3.0)], [1e-14 / (2 * np.sqrt(Or)), 0, 0, Oc_e], rtol=1e-9, atol=1e-14, dense_output=True)

_prev3 = Model.__init__
def _init_push(self, kind, p):
    if kind != 'push':
        return _prev3(self, kind, p)
    self.kind = kind
    h, ob, oc = p[:3]; tp, ka = p[3:5]
    self.h, self.ob, self.oc = h, ob, oc
    self.Om = (ob + oc + 0.000645) / h**2; self.Or = omega_r(h); self.ok = True
    Ob = (ob + 0.000645) / h**2; Oce = oc / h**2
    if tp <= 0 or ka <= 0:
        self.ok = False; return
    def resid(lg):
        s = push_sol(tp, ka, np.exp(lg), h, Ob, Oce, self.Or); y = s.y[:, -1] if False else s.sol(0.0)
        return self.Or + Ob + y[3] + y[1] - 1
    try:
        lg = brentq(resid, np.log(1e-4), np.log(1e3), xtol=1e-9)
    except (ValueError, Exception):
        self.ok = False; return
    s = push_sol(tp, ka, np.exp(lg), h, Ob, Oce, self.Or)
    self.Gam, self.sol, self.Oce = np.exp(lg), s, Oce
    y0 = s.sol(0.0); self.Oc0 = y0[3]; self.OV0 = y0[1]; self.ODE = y0[1]; self.R_inf = y0[1]
    self.t0_gyr = y0[0] * 9.7779 / h
    z = np.concatenate([np.linspace(0, 3, 600), np.geomspace(3.01, 1200, 600)]); a = 1 / (1 + z)
    Y = s.sol(np.log(a))
    if np.any(Y[3] < 0):
        self.ok = False; return
    self.zg = z; self.de = Y[1] + (Y[3] - Oce) / a**3
    self.E = np.sqrt(self.Or * (1 + z)**4 + (Ob + Y[3]) * (1 + z)**3 + Y[1])
    chi = cumulative_trapezoid(1 / self.E, z, initial=0) * C / (100 * h)
    self.chi = interp1d(z, chi, kind='cubic'); self.Ei = interp1d(z, self.E, kind='cubic')
Model.__init__ = _init_push

# ---- structure-driven pushing: source = Gam * rho_c * f_coll(a), f_coll = erfc(1.686 / (sqrt2 sigM D(a))) ----
from scipy.special import erfc
def D_lcdm(a, Om=0.31):
    def g(a):
        Oma = Om / (Om + (1 - Om) * a**3); OLa = 1 - Oma
        return 2.5 * Oma / (Oma**(4/7) - OLa + (1 + Oma / 2) * (1 + OLa / 70))
    return a * g(a) / g(1.0)
def pushs_sol(tp_gyr, ka_gyr, Gam, sigM, h, Ob, Oc_e, Or):
    H0g = h / 9.7779
    tp = tp_gyr * H0g; ka = ka_gyr / H0g; G = Gam / H0g
    def rhs(x, y):
        t, V, phi, u = y
        a = np.exp(x); rc = u / a**3
        F = erfc(1.686 / (np.sqrt(2) * sigM * D_lcdm(a))) if a > 1e-3 else 0.0
        E = np.sqrt(max(Or / a**4 + (Ob + u) / a**3 + V, 1e-300))
        return [1 / E, phi / E, (G * rc * F - ka * V - phi) / (tp * E), -a**3 * phi / E]
    x0 = np.log(1e-7)
    return solve_ivp(rhs, [x0, np.log(3.0)], [1e-14 / (2 * np.sqrt(Or)), 0, 0, Oc_e], rtol=1e-8, atol=1e-13, dense_output=True)

_prev4 = Model.__init__
def _init_pushs(self, kind, p):
    if kind != 'pushs':
        return _prev4(self, kind, p)
    self.kind = kind
    h, ob, oc = p[:3]; tp, ka, sigM = p[3:6]
    self.h, self.ob, self.oc = h, ob, oc
    self.Om = (ob + oc + 0.000645) / h**2; self.Or = omega_r(h); self.ok = True
    Ob = (ob + 0.000645) / h**2; Oce = oc / h**2
    if tp <= 0 or ka <= 0 or sigM <= 0.2 or sigM > 20:
        self.ok = False; return
    def resid(lg):
        y = pushs_sol(tp, ka, np.exp(lg), sigM, h, Ob, Oce, self.Or).sol(0.0)
        return self.Or + Ob + y[3] + y[1] - 1
    try:
        lg = brentq(resid, np.log(1e-5), np.log(1e3), xtol=1e-9)
    except Exception:
        self.ok = False; return
    s = pushs_sol(tp, ka, np.exp(lg), sigM, h, Ob, Oce, self.Or)
    self.Gam, self.sol, self.Oce = np.exp(lg), s, Oce
    y0 = s.sol(0.0); self.Oc0 = y0[3]; self.OV0 = y0[1]; self.ODE = y0[1]; self.R_inf = y0[1]
    self.t0_gyr = y0[0] * 9.7779 / h
    z = np.concatenate([np.linspace(0, 3, 600), np.geomspace(3.01, 1200, 600)]); a = 1 / (1 + z)
    Y = s.sol(np.log(a))
    if np.any(Y[3] < 0) or np.any(Y[1] < -1e-6):
        self.ok = False; return
    self.zg = z; self.de = Y[1] + (Y[3] - Oce) / a**3
    self.E = np.sqrt(self.Or * (1 + z)**4 + (Ob + Y[3]) * (1 + z)**3 + Y[1])
    chi = cumulative_trapezoid(1 / self.E, z, initial=0) * C / (100 * h)
    self.chi = interp1d(z, chi, kind='cubic'); self.Ei = interp1d(z, self.E, kind='cubic')
Model.__init__ = _init_pushs

# ---- catalyzed reaction: delayed logistic vacuum, energy drawn from dark matter ----
# dV/dt = r V (1 - L/K), L = V delayed by tau through a 3-stage chain; V(0) = s*K (seed)
def cat_sol(r_gyr, tau_gyr, log10s, K, h, Ob, Oc_e, Or, nst=3, opn=False):
    H0g = h / 9.7779
    r = r_gyr / H0g; tau = max(tau_gyr, 1e-6) * H0g; s = 10**log10s
    def rhs(x, y):
        t, V = y[0], y[1]; L = y[2:2 + nst]; u = y[2 + nst]
        a = np.exp(x)
        E = np.sqrt(max(Or / a**4 + (Ob + u) / a**3 + V, 1e-300))
        lag = V if tau_gyr <= 0 else L[-1]
        dV = r * V * (1 - lag / K)
        dL = np.zeros(nst); prev = V
        if tau_gyr <= 0:
            return np.concatenate([[1 / E, dV / E], dL, [0.0 if opn else -a**3 * dV / E]])
        for i in range(nst):
            dL[i] = (prev - L[i]) * nst / tau; prev = L[i]
        return np.concatenate([[1 / E, dV / E], dL / E, [0.0 if opn else -a**3 * dV / E]])
    x0 = np.log(1e-7)
    y0 = np.concatenate([[1e-14 / (2 * np.sqrt(Or)), s * K], np.full(nst, s * K), [Oc_e]])
    return solve_ivp(rhs, [x0, np.log(3.0)], y0, rtol=1e-8, atol=1e-14, dense_output=True, method='LSODA' if False else 'RK45')

_prev5 = Model.__init__
def _init_cat(self, kind, p):
    if kind not in ('cat', 'cat0', 'catO', 'catO0'):
        return _prev5(self, kind, p)
    self.kind = kind
    h, ob, oc = p[:3]
    opn = kind.startswith('catO')
    if kind in ('cat', 'catO'):
        rr, tau, ls = p[3:6]
    else:
        rr, ls = p[3:5]; tau = 0.0
    self.h, self.ob, self.oc = h, ob, oc
    self.Om = (ob + oc + 0.000645) / h**2; self.Or = omega_r(h); self.ok = True
    Ob = (ob + 0.000645) / h**2; Oce = oc / h**2
    if rr <= 0 or tau < 0 or ls > -0.5 or ls < -40:
        self.ok = False; return
    def resid(K):
        y = cat_sol(rr, tau, ls, K, h, Ob, Oce, self.Or, opn=opn).sol(0.0)
        return self.Or + Ob + y[-1] + y[1] - 1
    try:
        K = brentq(resid, 0.02, 20.0, xtol=1e-9)
    except Exception:
        self.ok = False; return
    s = cat_sol(rr, tau, ls, K, h, Ob, Oce, self.Or, opn=opn)
    self.K, self.sol, self.Oce = K, s, Oce
    y0 = s.sol(0.0); self.Oc0 = y0[-1]; self.OV0 = y0[1]; self.ODE = y0[1]; self.R_inf = K
    self.t0_gyr = y0[0] * 9.7779 / h
    z = np.concatenate([np.linspace(0, 3, 600), np.geomspace(3.01, 1200, 600)]); a = 1 / (1 + z)
    Y = s.sol(np.log(a))
    if np.any(Y[-1] < 0) or np.any(Y[1] < 0):
        self.ok = False; return
    self.zg = z; self.de = Y[1] + (Y[-1] - Oce) / a**3
    self.E = np.sqrt(self.Or * (1 + z)**4 + (Ob + Y[-1]) * (1 + z)**3 + Y[1])
    chi = cumulative_trapezoid(1 / self.E, z, initial=0) * C / (100 * h)
    self.chi = interp1d(z, chi, kind='cubic'); self.Ei = interp1d(z, self.E, kind='cubic')
Model.__init__ = _init_cat

# ---- mass-varying dark matter: canonical field psi (units of reduced Planck mass), U = U0 + mu^2 psi^2 / 2,
#      m_DM ∝ exp(beta*psi). H0 = 1 units, densities in critical units: rho_psi = (psi_dot^2/2 + U)/3 ----
def mv_sol(mu, beta, U0, h, Ob, Oc_e, Or):
    def rhs(x, y):
        t, ps, pd = y
        a = np.exp(x)
        rc = Oc_e / a**3 * np.exp(beta * ps)
        U = U0 + 0.5 * mu**2 * ps**2
        E2 = Or / a**4 + Ob / a**3 + rc + (0.5 * pd**2 + U) / 3
        E = np.sqrt(max(E2, 1e-300))
        return [1 / E, pd / E, (-3 * E * pd - mu**2 * ps - 3 * beta * rc) / E]
    x0 = np.log(1e-6)
    return solve_ivp(rhs, [x0, np.log(3.0)], [1e-12 / (2 * np.sqrt(Or)), 0.0, 0.0], rtol=1e-9, atol=1e-12, dense_output=True)

_prev6 = Model.__init__
def _init_mv(self, kind, p):
    if kind != 'mvdm':
        return _prev6(self, kind, p)
    self.kind = kind
    h, ob, oc, mu, beta = p
    self.h, self.ob, self.oc = h, ob, oc
    self.Om = (ob + oc + 0.000645) / h**2; self.Or = omega_r(h); self.ok = True
    Ob = (ob + 0.000645) / h**2; Oce = oc / h**2
    if mu < 0 or abs(beta) > 2:
        self.ok = False; return
    def today(U0):
        s = mv_sol(mu, beta, U0, h, Ob, Oce, self.Or); y = s.sol(0.0)
        rc = Oce * np.exp(beta * y[1]); rde = (0.5 * y[2]**2 + U0 + 0.5 * mu**2 * y[1]**2) / 3
        return s, rc, rde
    try:
        U0 = brentq(lambda U: (lambda r: self.Or + Ob + r[1] + r[2] - 1)(today(U)), 0.05, 30.0, xtol=1e-9)
    except Exception:
        self.ok = False; return
    s, rc0, rde0 = today(U0)
    self.U0, self.sol, self.mu, self.beta, self.Oce = U0, s, mu, beta, Oce
    self.Oc0 = rc0; self.ODE = rde0; self.R_inf = rde0
    self.t0_gyr = s.sol(0.0)[0] * 9.7779 / h
    z = np.concatenate([np.linspace(0, 3, 600), np.geomspace(3.01, 1200, 600)]); a = 1 / (1 + z)
    Y = s.sol(np.log(a))
    rc = Oce / a**3 * np.exp(beta * Y[1]); rde = (0.5 * Y[2]**2 + U0 + 0.5 * mu**2 * Y[1]**2) / 3
    self.zg = z; self.de = rde + rc - Oce / a**3
    self.E = np.sqrt(self.Or * (1 + z)**4 + Ob * (1 + z)**3 + rc + rde)
    chi = cumulative_trapezoid(1 / self.E, z, initial=0) * C / (100 * h)
    self.chi = interp1d(z, chi, kind='cubic'); self.Ei = interp1d(z, self.E, kind='cubic')
Model.__init__ = _init_mv

# ---- pseudo-Goldstone (cosine) field coupled to dark matter: U = A (1 + cos(psi/F)), m_DM ∝ exp(beta psi) ----
def pngb_sol(th, beta, F, A, h, Ob, Oc_e, Or):
    def rhs(x, y):
        t, ps, pd = y
        a = np.exp(x)
        rc = Oc_e / a**3 * np.exp(beta * ps)
        U = A * (1 + np.cos(ps / F))
        E = np.sqrt(max(Or / a**4 + Ob / a**3 + rc + (0.5 * pd**2 + U) / 3, 1e-300))
        dU = -A / F * np.sin(ps / F)
        return [1 / E, pd / E, (-3 * E * pd - dU - 3 * beta * rc) / E]
    x0 = np.log(1e-6)
    return solve_ivp(rhs, [x0, np.log(3.0)], [1e-12 / (2 * np.sqrt(Or)), th * F, 0.0], rtol=1e-9, atol=1e-12, dense_output=True)

_prev7 = Model.__init__
def _init_pngb(self, kind, p):
    if kind != 'pngb':
        return _prev7(self, kind, p)
    self.kind = kind
    h, ob, oc, th, beta, F = p
    self.h, self.ob, self.oc = h, ob, oc
    self.Om = (ob + oc + 0.000645) / h**2; self.Or = omega_r(h); self.ok = True
    Ob = (ob + 0.000645) / h**2; Oce = oc / h**2
    if not (0 < th < np.pi) or F <= 0.02 or F > 20 or abs(beta) > 2:
        self.ok = False; return
    def today(A):
        s = pngb_sol(th, beta, F, A, h, Ob, Oce, self.Or); y = s.sol(0.0)
        rc = Oce * np.exp(beta * y[1]); rde = (0.5 * y[2]**2 + A * (1 + np.cos(y[1] / F))) / 3
        return s, rc, rde
    try:
        A = brentq(lambda A: (lambda r: self.Or + Ob + r[1] + r[2] - 1)(today(A)), 0.05, 200.0, xtol=1e-10)
    except Exception:
        self.ok = False; return
    s, rc0, rde0 = today(A)
    self.A, self.sol, self.Oce, self.F = A, s, Oce, F
    self.Oc0 = rc0; self.ODE = rde0; self.R_inf = rde0
    self.mass_H0 = np.sqrt(A) / F                     # field mass (curvature at the top) in units of H0
    self.t0_gyr = s.sol(0.0)[0] * 9.7779 / h
    z = np.concatenate([np.linspace(0, 3, 600), np.geomspace(3.01, 1200, 600)]); a = 1 / (1 + z)
    Y = s.sol(np.log(a))
    rc = Oce / a**3 * np.exp(beta * Y[1]); rde = (0.5 * Y[2]**2 + A * (1 + np.cos(Y[1] / F))) / 3
    self.zg = z; self.de = rde + rc - Oce / a**3
    self.E = np.sqrt(self.Or * (1 + z)**4 + Ob * (1 + z)**3 + rc + rde)
    chi = cumulative_trapezoid(1 / self.E, z, initial=0) * C / (100 * h)
    self.chi = interp1d(z, chi, kind='cubic'); self.Ei = interp1d(z, self.E, kind='cubic')
Model.__init__ = _init_pngb
