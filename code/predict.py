import json, numpy as np
from cosmo import *
from scipy.integrate import solve_ivp
f = json.load(open('fits.json'))['bao+cmb+sn']
Ms = {k: Model(k, f[k]['x']) for k in ['lcdm', 'cpl', 'pipe']}
def de_of_a(M, a):
    z = 1/a - 1
    if M.kind == 'pipe':
        return M.R_inf * np.clip(M.sol.sol(np.log(a))[1], 0, None)
    if M.kind == 'cpl':
        w0, wa = f['cpl']['x'][3:5]; return M.ODE * a**(-3*(1+w0+wa)) * np.exp(-3*wa*(1-a))
    return M.ODE * np.ones_like(a)
def E(M, a): return np.sqrt(M.Or/a**4 + M.Om/a**3 + de_of_a(M, a))
def growth(M):
    # delta'' + (2 + dlnE/dlna) delta' = 1.5 Om(a) delta, in x = ln a; smooth DE
    def rhs(x, y):
        a = np.exp(x); h = 1e-4
        dlnE = (np.log(E(M, np.exp(x+h))) - np.log(E(M, np.exp(x-h)))) / (2*h)
        Oma = M.Om / a**3 / E(M, a)**2
        return [y[1], -(2 + dlnE)*y[1] + 1.5*Oma*y[0]]
    a0 = 1e-3
    s = solve_ivp(rhs, [np.log(a0), 0], [a0, a0], rtol=1e-9, atol=1e-12, dense_output=True)
    return s
# normalize: same primordial amplitude scaled so LCDM-like early growth; sigma8 ref 0.811 for lcdm model
G = {k: growth(M) for k, M in Ms.items()}
s8_0 = {k: 0.811 * G[k].sol(0.0)[0] / G['lcdm'].sol(0.0)[0] for k in Ms}
zs = np.array([0.1, 0.3, 0.5, 0.7, 1.0, 1.3, 1.6, 2.0, 2.5, 3.0, 3.5])
rows = []
for z in zs:
    a = 1/(1+z); r = {}
    for k, M in Ms.items():
        DH = C/(100*M.h*M.Ei(z)) / M.rd(); DM = M.chi(z) / M.rd()
        y = G[k].sol(np.log(a)); D0 = G[k].sol(0.0)[0]
        fs8 = s8_0[k] * y[1] / D0
        r[k] = (DH, DM, fs8)
    rows.append((z, r))
print('z | DH/rd pipe-vs-cpl % | DM/rd pipe-vs-cpl % | fs8 pipe-vs-cpl % | DH pipe-vs-lcdm % | fs8 pipe vs lcdm %')
for z, r in rows:
    d = lambda i, a, b: 100*(r[a][i]/r[b][i]-1)
    print(f"{z:.1f} | {d(0,'pipe','cpl'):+.2f} | {d(1,'pipe','cpl'):+.2f} | {d(2,'pipe','cpl'):+.2f} | {d(0,'pipe','lcdm'):+.2f} | {d(2,'pipe','lcdm'):+.2f}")
print('sigma8 today', s8_0)
# current DESI DR2 fractional errors
err = np.sqrt(np.diag(np.linalg.inv(bao_icov))) / bao.v.values * 100
print(list(zip(bao.z, bao.q, np.round(err, 2))))
# future
for k in Ms:
    print(k, 'rho_DE(a)/today at a=1.5,2,3:', [round(float(de_of_a(Ms[k], np.array(a)))/float(de_of_a(Ms[k], np.array(1.0))), 3) for a in [1.5, 2, 3]])
w0, wa = f['cpl']['x'][3:5]; print('cpl w at a=1.5,2,3:', [round(w0+wa*(1-a), 2) for a in [1.5, 2, 3]])
