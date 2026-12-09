import json, numpy as np, warnings; warnings.filterwarnings('ignore')
import step3, joint as J, fullcmb as F
J.set_catalogue('pantheon+')
_gt = J.growth_terms
N = [1]
def gt(*a, **k):
    G = _gt(*a, **k); G['lens_Q'] = 1 - N[0] * (1 - G['lens_Q']); return G
J.growth_terms = gt
pts = {'clumping best (DM -10%)': ('drv_c', json.load(open('det3_drv_c.json'))['x'])}
fb = json.load(open('det_pantheon+.json'))['flag']['x']; pts['flagship best (DM -8%)'] = ('flag', fb)
pts['flagship high-drain valley (DM -16%)'] = ('flag', json.load(open('results_step1.json'))['flagB']['x'])
for name, (kind, x) in pts.items():
    row = []
    for n in [1, 3, 5]:
        N[0] = n; c, info = J.evaluate(kind, x, detail=True); row.append((n, round(c, 2), round(info['parts']['planck_2018_lensing.native'], 2), round(info['growth']['lens_Q'], 4)))
    print(name, row, flush=True)
