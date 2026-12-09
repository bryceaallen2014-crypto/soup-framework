import json, numpy as np, warnings; warnings.filterwarnings('ignore')
import quick3
from lap7 import lap
lz_lcdm = json.load(open('laplace.json'))[0]['lnZ']
x = json.load(open('kprof_cand.json'))[0]['x']
z = lap(lambda p: 0.5 * quick3.chi('c', [p[0], p[1], np.log(p[1] / 0.0224), 2.81]), x, [0.12, 0.02], [2e-3, 3e-4])
out = dict(lnZ=z, lnB_vs_constant=z - lz_lcdm); json.dump(out, open('lap10.json', 'w')); print(json.dumps(out))
