import json, numpy as np, warnings; warnings.filterwarnings('ignore')
import quick3
from scipy.optimize import minimize
def lap(kind, x0, lo, hi):
    f = lambda p: 0.5 * quick3.chi(kind, p)
    r = minimize(f, x0, method='Nelder-Mead', options={'xatol': 1e-6, 'fatol': 1e-5, 'maxiter': 250}); x = r.x; k = len(x)
    st = np.array([2e-3, 3e-4, 0.05, 0.1][:k]); H = np.zeros((k, k)); f0 = f(x)
    for i in range(k):
        for j in range(i, k):
            ei = np.eye(k)[i] * st[i]; ej = np.eye(k)[j] * st[j]
            H[i, j] = H[j, i] = (f(x + ei + ej) - f(x + ei - ej) - f(x - ei + ej) + f(x - ei - ej)) / (4 * st[i] * st[j])
    lnZ = -f0 + 0.5 * k * np.log(2 * np.pi) - 0.5 * np.log(np.linalg.det(H)) - np.sum(np.log(np.array(hi) - np.array(lo)))
    return dict(kind=kind, lnZ=float(lnZ), lnLmax=float(-f0), x=x.tolist(), eig=np.linalg.eigvalsh(H).tolist())
q = json.load(open('q3_c.json'))['x']
out = [lap('lcdm', [0.685, 0.1196], [0.62, 0.110], [0.74, 0.130]),
       lap('c', q, [0.62, 0.110, np.log(0.5), 0.5], [0.74, 0.130, np.log(50), 10.0])]
json.dump(out, open('laplace.json', 'w'), indent=1); print(json.dumps(out))
