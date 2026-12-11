"""v293 (see honeycell_predeclared.md): expected bubble collisions for a near-packed honeycomb of bubbles."""
import numpy as np, json
N = lambda lam, r, ok: (4 * np.pi * lam / 3) * r**2 * np.sqrt(ok)
out = {}
out['K1'] = dict(N_conservative=N(0.01, 1, 0.0018), excluded=bool(N(0.01, 1, 0.0018) > 4.0))
out['K2'] = {}
for lam in (0.24, 0.01):
    for ok in (0.0018, 0.0005):
        rmax = np.sqrt(4.0 / ((4 * np.pi * lam / 3) * np.sqrt(ok)))
        out['K2'][f'lam{lam}_ok{ok}'] = dict(HF_over_HI_max=float(rmax), N_at_ratio1=float(N(lam, 1, ok)), N_at_ratio3=float(N(lam, 3, ok)))
out['K3'] = 'literal tiling = percolation; needs extra inside inflation -> curvature and collisions unobservable'
out['verdict'] = 'allowed (not excluded); testable only with collision discs + open curvature; H_F/H_I free -> no sharp prediction'
print(json.dumps(out, indent=1)); json.dump(out, open('honeycell.json', 'w'), indent=1)
