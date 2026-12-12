"""v330 (see growthtb_predeclared.md): growth tie-break (f sigma8 + DES S8) for the drift mechanisms."""
import sys, json, numpy as np, warnings; warnings.filterwarnings('ignore')
sys.path.insert(0, 'step3')
from scipy.integrate import solve_ivp
from scipy.optimize import minimize
import cosmo
from cosmo import Model
B = '/tmp/bao_data/'
def _fs8():
    zs, v, cv = [], [], []
    for f, idx in [('sdss_DR16_BAOplus_LRG_FSBAO_DMDHfs8', [2, 5, 8]), ('sdss_DR16_BAOplus_QSO_FSBAO_DMDHfs8', [2])]:
        d = np.loadtxt(B + f + '.dat', usecols=(0, 1)); c = np.loadtxt(B + f + '_covtot.txt')
        zs += list(d[idx, 0]); v += list(d[idx, 1]); cv.append(c[np.ix_(idx, idx)])
    C = np.zeros((4, 4)); C[:3, :3] = cv[0]; C[3, 3] = cv[1][0, 0]
    return np.array(zs), np.array(v), np.linalg.inv(C)
FZ, FV, FIC = _fs8(); S8D, S8S = 0.789, 0.012
def growth(Efun, Ocl):
    """Efun(a), Ocl(a) = clustering matter density / critical today (so Omega_cl(a) = Ocl(a)/E^2)."""
    a_i = 1e-3; x0 = np.log(a_i)
    def rhs(x, s):
        a = np.exp(x); E = Efun(a); h = 1e-4
        dlnE = (np.log(Efun(a * np.exp(h))) - np.log(Efun(a * np.exp(-h)))) / (2 * h)
        d, dp = s; return [dp, -(2 + dlnE) * dp + 1.5 * Ocl(a) / E**2 * d]
    xs = np.linspace(x0, 0, 400)
    s = solve_ivp(rhs, [x0, 0], [a_i, a_i], t_eval=xs, rtol=1e-8, atol=1e-12)
    D = s.y[0]; f = s.y[1] / D; return 1 / np.exp(xs) - 1, D, f
def stats(M, Ocl):
    Efun = lambda a: float(np.interp(1 / a - 1, M.zg, M.E)) if 1 / a - 1 <= M.zg[-1] else float(np.sqrt(M.Om / a**3 + M.Or / a**4))
    z, D, f = growth(Efun, Ocl); return z, D, f
# amplitude from Planck LCDM
MP = Model('lcdm', [0.6736, 0.02237, 0.1200]); OcP = lambda a, M=MP: (M.Om) / a**3
zP, DP, fP = stats(MP, OcP); A = 0.811 / DP[-1]
def gchi2(M, Ocl, Om0):
    z, D, f = stats(M, Ocl); s8z = A * D; fs8 = np.interp(FZ, z[::-1], (f * s8z)[::-1])
    d = fs8 - FV; S8 = s8z[-1] * np.sqrt(Om0 / 0.3)
    return float(d @ FIC @ d + ((S8 - S8D) / S8S)**2), float(S8), float(s8z[-1])
base = json.load(open('zas_baselines.json')); L = base['lcdm']['chi2']; x0 = base['lcdm']['x']
out = {}
# LCDM
M = Model('lcdm', x0); out['LCDM'] = dict(bg_dchi2=0.0, **dict(zip(('growth_chi2', 'S8', 'sigma8'), gchi2(M, lambda a: M.Om / a**3, M.Om))))
print('LCDM', out['LCDM'], flush=True)
# QCD
import qcdde2_lib as Q
q = json.load(open('qcdde2.json'))['QCD']; M = Q.make(q['x'], 'QCD')
out['QCD'] = dict(bg_dchi2=q['delta_chi2'], **dict(zip(('growth_chi2', 'S8', 'sigma8'), gchi2(M, lambda a: M.Om / a**3, M.Om)))); print('QCD', out['QCD'], flush=True)
# particle-making rate
ns = {}; exec(open('ratede.py').read().split("base = json.load")[0], ns)
rr = json.load(open('ratede.json'))['R2']; lt = np.log(rr['tau']); f0 = rr['f0']
r = minimize(lambda p: ns['chi2'](list(p) + [lt, f0], 'R2'), x0, method='Nelder-Mead', options=dict(maxiter=1500, xatol=1e-6, fatol=1e-5))
M = ns['make'](list(r.x) + [lt, f0], 'R2')
out['particle_rate'] = dict(bg_dchi2=float(r.fun - L), **dict(zip(('growth_chi2', 'S8', 'sigma8'), gchi2(M, lambda a: M.Om / a**3, M.Om)))); print('rate', out['particle_rate'], flush=True)
# 4 Dec model
import drivers
hd = json.load(open('h2h.json'))['models']['D_dec4_clumping_drain']; x = hd['x']
M = drivers.Drv('c', [x[0], 0.0224, x[1], np.exp(x[2]), x[3]])
def Ocl4(a, M=M):
    Y = M.s.sol(np.log(max(a, 1e-7))); return (M.Ob_ + Y[3]) / a**3
out['dec4_drain'] = dict(bg_dchi2=hd['delta_chi2'], **dict(zip(('growth_chi2', 'S8', 'sigma8'), gchi2(M, Ocl4, M.Ob_ + M.Oc0)))); print('dec4', out['dec4_drain'], flush=True)
# overshoot
ns2 = {}; exec(open('overshoot.py').read().split("base = json.load")[0], ns2)
ov = json.load(open('overshoot.json')); ex = [ov['z_th'], ov['T_gyr'], ov['zeta']]
r = minimize(lambda p: ns2['chi2'](list(p) + ex), x0, method='Nelder-Mead', options=dict(maxiter=800, xatol=1e-6, fatol=1e-5))
M = ns2['make'](list(r.x) + ex)
out['overshoot'] = dict(bg_dchi2=float(r.fun - L), **dict(zip(('growth_chi2', 'S8', 'sigma8'), gchi2(M, lambda a: M.Om / a**3, M.Om)))); print('over', out['overshoot'], flush=True)
g0 = out['LCDM']['growth_chi2']
for k, v in out.items(): v['growth_dchi2'] = v['growth_chi2'] - g0; v['total_dchi2'] = v['bg_dchi2'] + v['growth_dchi2']
mech = ['QCD', 'particle_rate', 'dec4_drain', 'overshoot']
gs = {k: out[k]['growth_chi2'] for k in mech}
res = dict(models=out, growth_winner=min(gs, key=gs.get), spread=float(max(gs.values()) - min(gs.values())))
res['G1_decisive'] = bool(res['spread'] >= 4)
json.dump(res, open('growthtb.json', 'w'), indent=1); print(json.dumps(res, indent=1))
