"""v302 (see qcurv_predeclared.md): is Q (rescaled) a generalized causal-set d'Alembertian, hence Box - R/2?"""
import mpmath as mp, json
mp.mp.dps = 40
BD = [mp.mpf(1), mp.mpf(-9), mp.mpf(8), mp.mpf(-4) / 3]
Q = [mp.mpf(1), mp.mpf(-27), mp.mpf('77.5'), mp.mpf(-377) / 6, mp.mpf(19), mp.mpf(-34) / 15, mp.mpf(4) / 45]
rhs = -mp.mpf(4) / 3 * mp.sqrt(mp.pi / 6)
def cond_i(c): return [sum(ck * mp.gamma(n + mp.mpf(k + 1) / 2) for n, ck in enumerate(c)) for k in range(3)]
def G(c): return sum(ck * mp.gamma(n + mp.mpf(3) / 2) * mp.digamma(n + mp.mpf(3) / 2) for n, ck in enumerate(c))
def a_of(c, lam): return -3 * sum(lam * ck * mp.factorial(n) * mp.digamma(n + 1) for n, ck in enumerate(c))
out = {}
for name, c in (('BD', BD), ('Q', Q)):
    lam = rhs / G(c)
    out[name] = dict(cond_i=[float(v) for v in cond_i(c)], G=float(G(c)), lam=float(lam), a=float(a_of(c, lam)))
out['C0_BD_lambda_is_4_over_sqrt6'] = bool(abs(out['BD']['lam'] - 4 / mp.sqrt(6)) < 1e-12)
out['C1'] = all(abs(v) < 1e-30 for v in out['Q']['cond_i'])
out['C2'] = out['Q']['lam'] > 0
out['verdict'] = 'Q is a GCD member -> Box - R/2 (Einstein-Hilbert with BD sign)' if out['C1'] and out['C2'] else 'not a GCD member'
print(json.dumps(out, indent=1)); json.dump(out, open('qcurv.json', 'w'), indent=1)
