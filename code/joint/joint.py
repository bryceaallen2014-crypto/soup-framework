"""Step 2: joint growth fit. Full CMB (step 1) + DESI DR2 BAO + SN (any of four catalogues) + growth:
SDSS DR16 f sigma8 (z = 0.38, 0.51, 0.698, 1.48; marginal block of the full covariances) and DES Y6 3x2pt
S8 = 0.789 +/- 0.012. Growth uses the model's TRUE matter content: for the flagship the dark-matter loss weakens
clustering. sigma8 today comes from CAMB (exact while models match LCDM early), then is scaled by
D_true/D_eff. Planck lensing C_L^phiphi is rescaled by the kernel-weighted (phi_true/phi_eff)^2."""
import sys, numpy as np
sys.path.insert(0, '/home/claude/work')
import fullcmb as F, cosmo, shadow, camb
from scipy.integrate import solve_ivp

B = '/tmp/bao_data/'
def _fs8():
    zs, v, cv = [], [], []
    for f, idx in [('sdss_DR16_BAOplus_LRG_FSBAO_DMDHfs8', [2, 5, 8]), ('sdss_DR16_BAOplus_QSO_FSBAO_DMDHfs8', [2])]:
        d = np.loadtxt(B + f + '.dat', usecols=(0, 1)); c = np.loadtxt(B + f + '_covtot.txt')
        zs += list(d[idx, 0]); v += list(d[idx, 1]); cv.append(c[np.ix_(idx, idx)])
    C = np.zeros((4, 4)); C[:3, :3] = cv[0]; C[3, 3] = cv[1][0, 0]
    return np.array(zs), np.array(v), np.linalg.inv(C)
FS_Z, FS_V, FS_IC = _fs8()
S8_DES, S8_SIG = 0.789, 0.012

def run_camb2(h, wb, wc, ns, logA, tau, wtab=None):
    p = camb.CAMBparams()
    p.set_cosmology(H0=100 * h, ombh2=wb, omch2=wc, mnu=cosmo.WNU * 93.14, tau=tau)
    p.InitPower.set_params(As=1e-10 * np.exp(logA), ns=ns)
    if wtab is not None:
        de = camb.dark_energy.DarkEnergyPPF(); de.set_w_a_table(*wtab); p.DarkEnergy = de
    p.set_for_lmax(2600, lens_potential_accuracy=1)
    p.WantTransfer = True; p.set_matter_power(redshifts=[0.0], kmax=2.0)
    R = camb.get_results(p)
    out = []
    for raw in (True, False):
        P = R.get_cmb_power_spectra(p, CMB_unit='muK', raw_cl=raw, lmax=2600)
        L = P['total']; pp = P['lens_potential'][:, 0]; ell = np.arange(L.shape[0])
        if raw: pp = pp * 2 * np.pi / np.maximum(ell * (ell + 1.0), 1) ** 2
        out.append({'ell': ell, 'tt': L[:, 0], 'ee': L[:, 1], 'bb': L[:, 2], 'te': L[:, 3], 'pp': pp})
    return R, out, float(R.get_sigma8_0())

def bg_funcs(kind, M, h, wb, wc):
    Ob = (wb + cosmo.WNU) / h**2; Oce = wc / h**2
    if kind == 'flag':
        def f(a):
            Y = M.s.sol(np.log(a)); u = Y[3]
            E = np.sqrt(M.Or / a**4 + (Ob + u) / a**3 + max(Y[1], 0))
            return E, u / a**3, Oce / a**3, Ob / a**3
    else:
        def f(a):
            E = float(M.Ei(1 / a - 1)); return E, Oce / a**3, Oce / a**3, Ob / a**3
    return f

def growth(kind, M, h, wb, wc, R):
    bg = bg_funcs(kind, M, h, wb, wc); xs = np.linspace(np.log(1e-3), 0, 300); out = {}
    for which, j in (('true', 1), ('eff', 2)):
        def rhs(x, s):
            d, y = s; a = np.exp(x); b = bg(a); E = b[0]
            return [-y / E, (-2 * E * y - 1.5 * (b[j] + b[3]) * d) / E]
        a0 = 1e-3; s = solve_ivp(rhs, [xs[0], 0], [a0, -bg(a0)[0] * a0], t_eval=xs, rtol=1e-7, atol=1e-12)
        d = s.y[0]; E = np.array([bg(np.exp(x))[0] for x in xs]); fgr = (-s.y[1] / E) / d
        rho = np.array([bg(np.exp(x))[j] + bg(np.exp(x))[3] for x in xs])
        out[which] = (d, fgr, rho)
    return xs, out

def growth_terms(kind, M, h, wb, wc, R, s8eff):
    xs, g = growth(kind, M, h, wb, wc, R)
    dT, fT, rT = g['true']; dE, fE, rE = g['eff']
    s8z = s8eff * dT / dE[-1]
    zz = 1 / np.exp(xs) - 1
    fs8 = np.interp(FS_Z, zz[::-1], (s8z * fT)[::-1])
    Om0 = rT[-1]; s8_0 = s8z[-1]; S8 = s8_0 * np.sqrt(Om0 / 0.3)
    # lensing potential ratio, weighted with the CMB lensing kernel
    ratio = (rT * dT) / (rE * dE)
    chis = R.comoving_radial_distance(1089.0)
    zk = np.linspace(0.01, 10, 400); chi = R.comoving_radial_distance(zk)
    Ez = np.array([R.hubble_parameter(z) for z in zk])
    dEk = np.interp(zk, zz[::-1], dE[::-1]); rk = np.interp(zk, zz[::-1], ratio[::-1])
    w = (1 - chi / chis)**2 / Ez * (dEk * (1 + zk))**2
    Q = float(np.sum(w * rk**2) / np.sum(w))
    return dict(fs8=fs8, S8=float(S8), sigma8=float(s8_0), Om_true=float(Om0), lens_Q=Q)

def evaluate(kind, x, detail=False):
    h, wb, wc, ns, logA, tau, Ap = x[:7]; mp = x[7:]
    if not (0.55 < h < 0.8 and 0.01 < tau < 0.15 and 0.9 < Ap < 1.1): return 1e10, None
    wtab = None; M = None
    try:
        if kind == 'lcdm': M = cosmo.Model('lcdm', [h, wb, wc])
        else:
            s = F.de_shape(kind, h, wb, wc, mp)
            if s is None: return 1e10, None
            M, z, r = s; wtab = F.w_table(z, r)
        R, cl, s8eff = run_camb2(h, wb, wc, ns, logA, tau, wtab)
        G = growth_terms(kind, M, h, wb, wc, R, s8eff)
    except Exception as e:
        return 1e10, None
    for c in cl: c['pp'] = c['pp'] * G['lens_Q']
    F.CUR['cl'] = cl; F.CUR['n'] = F.CUR.get('n', 0) + 1
    ll = F.planck_model().loglikes({'cid': float(F.CUR['n']), 'A_planck': Ap})[0]
    parts = dict(zip(F.LIKES, (-2 * np.asarray(ll)).tolist()))
    parts['bao'], parts['sn'] = F.chi2_bao_sn(R)
    parts['A_planck_prior'] = ((Ap - 1) / 0.0025)**2
    d = G['fs8'] - FS_V; parts['fs8'] = float(d @ FS_IC @ d)
    parts['S8_DES'] = ((G['S8'] - S8_DES) / S8_SIG)**2
    tot = float(sum(parts.values()))
    if not np.isfinite(tot): return 1e10, None
    if detail:
        info = dict(parts=parts, H0=100 * h, growth={k: (v.tolist() if hasattr(v, 'tolist') else v) for k, v in G.items()})
        if kind != 'lcdm':
            zz = np.linspace(0, 3, 301); de = np.interp(zz, M.zg, M.de) / M.de[0]; i = int(np.argmax(de))
            info.update(peak=float(de[i]), zpeak=float(zz[i]), de_z2=float(np.interp(2, zz, de)))
            if kind == 'flag': info['dm_change_pct'] = float(100 * (M.Oc0 / M.Oce - 1))
        return tot, info
    return tot, parts

def set_catalogue(cat):
    if cat != 'pantheon+':
        cosmo.set_sn(cat)
    F.cosmo = cosmo
