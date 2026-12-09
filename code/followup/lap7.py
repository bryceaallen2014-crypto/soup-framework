import json, numpy as np, warnings; warnings.filterwarnings('ignore')
import quick3
from scipy.optimize import minimize
q = json.load(open('q3_c.json'))['x']; lk, t = q[2], q[3]
def lap(f, x0, widths, st):
    r = minimize(f, x0, method='Nelder-Mead', options={'xatol': 1e-6, 'fatol': 1e-5, 'maxiter': 200}); x = r.x; k = len(x); f0 = f(x); H = np.zeros((k, k))
    for i in range(k):
        for j in range(i, k):
            ei = np.eye(k)[i] * st[i]; ej = np.eye(k)[j] * st[j]
            H[i, j] = H[j, i] = (f(x + ei + ej) - f(x + ei - ej) - f(x - ei + ej) + f(x - ei - ej)) / (4 * st[i] * st[j])
    return float(-f0 + 0.5 * k * np.log(2 * np.pi) - 0.5 * np.log(np.linalg.det(H)) - np.sum(np.log(widths)))
if __name__ == '__main__':
  lz_lcdm = json.load(open('laplace.json'))[0]['lnZ']
  # momentum predicted (fixed at best value), strength fitted
  z1 = lap(lambda p: 0.5 * quick3.chi('c', [p[0], p[1], p[2], t]), [0.683, 0.1227, lk], [0.12, 0.02, np.log(100)], [2e-3, 3e-4, 0.05])
  # both predicted
  z2 = lap(lambda p: 0.5 * quick3.chi('c', [p[0], p[1], lk, t]), [0.683, 0.1227], [0.12, 0.02], [2e-3, 3e-4])
  out = dict(lnB_momentum_predicted=z1 - lz_lcdm, lnB_both_predicted=z2 - lz_lcdm); json.dump(out, open('lap7.json', 'w')); print(json.dumps(out))
