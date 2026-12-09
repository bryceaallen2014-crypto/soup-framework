"""Step 6b: Bayesian evidence on the fast proxy likelihood (compressed CMB + DESI BAO + Pantheon+ + growth).
Priors: h U[0.62,0.74], wc U[0.110,0.130]; clumping rule adds ln k U[ln 0.5, ln 50], tau U[0.5, 10] Gyr."""
import sys, json, numpy as np, warnings, time; warnings.filterwarnings('ignore')
import quick3, dynesty
kind = sys.argv[1]
lo = [0.62, 0.110] + ([np.log(0.5), 0.5] if kind == 'c' else []); hi = [0.74, 0.130] + ([np.log(50), 10.0] if kind == 'c' else [])
lo, hi = np.array(lo), np.array(hi)
def pt(u): return lo + u * (hi - lo)
n = [0]; t0 = time.time()
def ll(p):
    n[0] += 1
    if n[0] % 200 == 0: open(f'ev_{kind}.prog', 'w').write(f'{n[0]} {time.time()-t0:.0f}\n')
    return -0.5 * quick3.chi(kind, p)
s = dynesty.NestedSampler(ll, pt, len(lo), nlive=int(sys.argv[2]), rstate=np.random.default_rng(5))
s.run_nested(dlogz=0.2, print_progress=False)
r = s.results
out = dict(kind=kind, logZ=float(r.logz[-1]), logZerr=float(r.logzerr[-1]), maxlogl=float(r.logl.max()), neval=int(sum(r.ncall)))
json.dump(out, open(f'ev_{kind}.json', 'w'), indent=1); print(json.dumps(out), flush=True)
