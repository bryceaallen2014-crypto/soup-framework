"""Flat-ball RT prediction for two antipodal caps of area fraction f (S in units of N; sphere area 4 pi <-> N cells)."""
import numpy as np, math
from scipy.optimize import brentq
def flatI(f):
    th = math.acos(1 - 2 * f); a, h = math.sin(th), math.cos(th)
    def g(c):
        x = h / c
        return c * math.cosh(x) - a if x < 700 else 1e300
    cs = np.linspace(h / 50, a, 4000); vals = [g(c) for c in cs]
    roots = [brentq(g, cs[i], cs[i + 1]) for i in range(len(cs) - 1) if vals[i] * vals[i + 1] < 0]
    if not roots: return 0.0
    c = max(roots); A = math.pi * c * (2 * h + c * math.sinh(2 * h / c))
    return max(0.0, (2 * math.pi * a * a - A) / (4 * math.pi))
if __name__ == '__main__':
    for f in [0.1, 0.2, 0.25, 0.26, 0.27, 0.28, 0.3, 0.35, 0.4, 0.45]: print(f, round(flatI(f), 4), 'BH', round(max(0, 4 * f - 1), 3))
