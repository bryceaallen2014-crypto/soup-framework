import json, numpy as np, warnings; warnings.filterwarnings('ignore')
import quick3
from scipy.optimize import minimize
from lap7 import lap
lz_lcdm = json.load(open('laplace.json'))[0]['lnZ']
x = json.load(open('fixtau_2.81.json'))[0]['x']
z = lap(lambda p: 0.5 * quick3.chi('c', [p[0], p[1], p[2], 2.81]), x, [0.12, 0.02, np.log(100)], [2e-3, 3e-4, 0.05])
out = dict(lnZ=z, lnB_vs_constant=z - lz_lcdm); json.dump(out, open('lap9.json', 'w')); print(json.dumps(out))
