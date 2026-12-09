"""Step 1 of the soup work plan: refit constant / pipeline / flagship with the FULL Planck 2018 CMB
(low-l TT + SRoll2 low-l EE + plik-lite TTTEEE + PR3 lensing) instead of the 3-number distance prior.
DESI DR2 BAO and Pantheon+ are computed from the same CAMB background (rdrag from CAMB).
Soup models enter CAMB as a tabulated effective dark-energy w(a) (PPF, allows phantom crossing).
For the flagship the dark-matter exchange is folded into that effective fluid (DM perturbations keep
standard density); a ~2% late-time DM change makes this a small approximation for lensing."""
import sys, os, json, time, numpy as np
sys.path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..'))
import cosmo, shadow, shadow_s8
import camb
from cobaya.model import get_model
from cobaya.theory import Theory

CUR = {}  # current CAMB results, shared with the theory class

class SoupCAMB(Theory):
    params = {'cid': None}
    def get_can_provide(self): return ['Cl']
    def calculate(self, state, want_derived=True, **pv):
        state['Cl'] = CUR['cl']
    def get_Cl(self, ell_factor=False, units='FIRASmuK2'):
        return self.current_state['Cl'][1 if ell_factor else 0]

LIKES = ['planck_2018_lowl.TT', 'planck_2018_lowl.EE_sroll2',
         'planck_2018_highl_plik.TTTEEE_lite_native', 'planck_2018_lensing.native']
_model = None
def planck_model():
    global _model
    if _model is None:
        _model = get_model({'likelihood': {k: None for k in LIKES},
                            'theory': {'soup': {'external': SoupCAMB}},
                            'params': {'cid': {'prior': {'min': 0, 'max': 1e12}}, 'A_planck': {'prior': {'min': 0.9, 'max': 1.1}}},
                            'packages_path': '/tmp/packages'})
    return _model

def de_shape(kind, h, wb, wc, mp):
    """Return (z grid, rho_DE_eff(z)/rho_DE_eff(0)) from the soup code's own background."""
    if kind == 'lcdm': return None
    if kind == 'pipe': M = cosmo.Model('pipe', [h, wb, wc] + list(mp))
    elif kind == 'flag': M = shadow.Shadow([h, wb, wc] + list(mp))
    if not M.ok: return None
    de = np.array(M.de, float)
    if not np.all(np.isfinite(de)) or de[0] <= 0: return None
    return M, M.zg, de / de[0]

def w_table(z, r):
    """Smooth w(a) on a uniform ln a grid. Where rho_DE < 1e-5 of today (negligible, numerically noisy)
    w is held at its value at that boundary, so the density keeps falling smoothly into the past."""
    from scipy.signal import savgol_filter
    a = 1 / (1 + z); o = np.argsort(a); a, r = a[o], r[o]
    la_g = np.linspace(np.log(1 / 1201), 0, 500)
    r_g = np.interp(la_g, np.log(a), r)
    good = r_g > 1e-5
    i0 = np.argmax(good) if good.any() else 0
    lr = np.log(np.maximum(r_g, 1e-12))
    w = -1 - np.gradient(lr, la_g) / 3
    w = savgol_filter(w, 9, 2)
    w[:i0 + 2] = w[i0 + 2]
    w = np.clip(w, -4, 2)
    aa = np.concatenate([[1e-7], np.exp(la_g)]); ww = np.concatenate([[w[0]], w])
    return aa, ww

def run_camb(h, wb, wc, ns, logA, tau, wtab=None):
    p = camb.CAMBparams()
    p.set_cosmology(H0=100 * h, ombh2=wb, omch2=wc, mnu=0.06, tau=tau)
    p.InitPower.set_params(As=1e-10 * np.exp(logA), ns=ns)
    if wtab is not None:
        de = camb.dark_energy.DarkEnergyPPF(); de.set_w_a_table(*wtab); p.DarkEnergy = de
    p.set_for_lmax(2600, lens_potential_accuracy=1)
    p.WantTransfer = False
    R = camb.get_results(p)
    out = []
    for raw in (True, False):
        P = R.get_cmb_power_spectra(p, CMB_unit='muK', raw_cl=raw, lmax=2600)
        L = P['total']; pp = P['lens_potential'][:, 0]
        ell = np.arange(L.shape[0])
        if raw:
            pp = pp * 2 * np.pi / np.maximum(ell * (ell + 1.0), 1) ** 2  # -> C_L^phiphi
        out.append({'ell': ell, 'tt': L[:, 0], 'ee': L[:, 1], 'bb': L[:, 2], 'te': L[:, 3], 'pp': pp})
    return R, out

def chi2_bao_sn(R):
    rd = R.get_derived_params()['rdrag']; C = cosmo.C; th = []
    for z, q in zip(cosmo.bao.z, cosmo.bao.q):
        DM = R.comoving_radial_distance(z); DH = C / R.hubble_parameter(z)
        th.append({'DM_over_rs': DM, 'DH_over_rs': DH, 'DV_over_rs': (z * DM**2 * DH)**(1 / 3)}[q] / rd)
    d = np.array(th) - cosmo.bao.v.values; cb = d @ cosmo.bao_icov @ d
    zs = np.linspace(0, 2.5, 2501); chi = R.comoving_radial_distance(zs)
    dl = (1 + cosmo.sn_zhel) * np.interp(cosmo.sn_z, zs, chi)
    d = cosmo.sn_mu - 5 * np.log10(dl) - 25; I = cosmo.sn_icov
    A = d @ I @ d; B = np.sum(I @ d); Cc = I.sum()
    return cb, A - B**2 / Cc

TAU_PRIOR = None  # SRoll2 low-l EE is in the likelihood directly
NPAR = {'lcdm': 0, 'pipe': 2, 'flag': 3}

def evaluate(kind, x, detail=False, s8prior=False):
    h, wb, wc, ns, logA, tau, Ap = x[:7]; mp = x[7:]
    if not (0.55 < h < 0.8 and 0.01 < tau < 0.15 and 0.9 < Ap < 1.1): return 1e10, None
    wtab = None; M = None
    if kind != 'lcdm':
        try: s = de_shape(kind, h, wb, wc, mp)
        except Exception: s = None
        if s is None: return 1e10, None
        M, z, r = s; wtab = w_table(z, r)
    try: R, cl = run_camb(h, wb, wc, ns, logA, tau, wtab)
    except Exception: return 1e10, None
    CUR['cl'] = cl; CUR['n'] = CUR.get('n', 0) + 1
    m = planck_model()
    ll = m.loglikes({'cid': float(CUR['n']), 'A_planck': Ap})[0]
    parts = dict(zip(LIKES, (-2 * np.asarray(ll)).tolist()))
    cb, cs = chi2_bao_sn(R)
    parts['bao'] = cb; parts['sn'] = cs
    parts['A_planck_prior'] = ((Ap - 1) / 0.0025)**2
    tot = sum(parts.values())
    if s8prior and M is not None:
        s8, _ = shadow_s8.S8_of(M, h); parts['S8_prior'] = ((s8 - 0.82) / 0.02)**2; tot += parts['S8_prior']
    if not np.isfinite(tot): return 1e10, None
    if detail:
        d = R.get_derived_params(); parts['sigma8'] = float(R.get_sigma8_0()) if False else None
        info = dict(parts=parts, rdrag=d['rdrag'], H0=100 * h)
        if M is not None:
            zz = np.linspace(0, 3, 301); de = np.interp(zz, M.zg, M.de) / M.de[0]; i = int(np.argmax(de))
            info.update(peak=float(de[i]), zpeak=float(zz[i]), de_z2=float(np.interp(2, zz, de)))
            if kind == 'flag': info['dm_change_pct'] = 100 * (M.Oc0 / M.Oce - 1); info['S8_bg'] = float(shadow_s8.S8_of(M, h)[0])
            # background consistency: CAMB H(z) vs model E(z)
            zc = np.array([0.3, 0.6, 1.0, 2.0]); Hc = np.array([R.hubble_parameter(q) for q in zc]) / (100 * h)
            info['H_mismatch_pct'] = (100 * (Hc / M.Ei(zc) - 1)).round(3).tolist()
        return tot, info
    return tot, parts
