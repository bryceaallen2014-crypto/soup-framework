"""Posterior for the clumping rule on the fast proxy likelihood; priors as in evid.py."""
import json, numpy as np, warnings, time; warnings.filterwarnings('ignore')
import emcee, quick3
from multiprocessing import Pool
lo = np.array([0.62, 0.110, np.log(0.5), 0.5]); hi = np.array([0.74, 0.130, np.log(50), 10.0])
def lp(p):
    if np.any(p < lo) or np.any(p > hi): return -np.inf
    c = quick3.chi('c', p); return -0.5 * c if c < 1e8 else -np.inf
if __name__ == '__main__':
    x0 = np.array(json.load(open('q3_c.json'))['x']); nw, ns = 24, 700
    rng = np.random.default_rng(3); p0 = x0 + rng.normal(0, [0.003, 0.0006, 0.15, 0.4], (nw, 4)); p0 = np.clip(p0, lo + 1e-6, hi - 1e-6)
    be = emcee.backends.HDFBackend('chain.h5') if False else None
    with Pool(2) as pool:
        S = emcee.EnsembleSampler(nw, 4, lp, pool=pool); t = time.time()
        for i, _ in enumerate(S.sample(p0, iterations=ns)):
            if i % 20 == 0:
                np.save('chain.npy', S.get_chain()); np.save('chainlp.npy', S.get_log_prob())
                open('mcmc.prog', 'w').write(f'{i} {ns} {time.time()-t:.0f} acc {np.mean(S.acceptance_fraction):.2f}\n')
    np.save('chain.npy', S.get_chain()); np.save('chainlp.npy', S.get_log_prob()); open('mcmc.prog', 'w').write(f'{ns} {ns} done\n')
