"""v195: future acceleration under DESI-preferred dark energy (CPL extrapolation). See acceleration_predeclared.md"""
import numpy as np, json
from scipy.integrate import quad
Om = 0.31
def rho_de(a, w0, wa):
    return a**(-3 * (1 + w0 + wa)) * np.exp(-3 * wa * (1 - a))
def H(a, w0, wa):
    return np.sqrt(Om * a**-3 + (1 - Om) * rho_de(a, w0, wa) / rho_de(1, w0, wa))
def w(a, w0, wa): return w0 + wa * (1 - a)
def q(a, w0, wa):
    om = Om * a**-3 / H(a, w0, wa)**2
    return 0.5 * (om + (1 - om) * (1 + 3 * w(a, w0, wa)))
def run(name, w0, wa, wfun=None):
    A = np.logspace(0, 4, 4001)
    qs = np.array([q(x, w0, wa) for x in A])
    end = A[np.argmax(qs > 0)] if np.any(qs > 0) else None
    hor = quad(lambda x: 1 / (x**2 * H(x, w0, wa)), 1, 1e4, limit=500)[0]  # comoving, units c/H0
    tail = 1 / (1e4**2 * H(1e4, w0, wa))
    return dict(model=name, w0=w0, wa=wa, accel_ends_at_a=None if end is None else float(end),
                comoving_horizon_to_1e4=hor, integrand_at_1e4=tail)
out = [run("Lambda", -1.0, 0.0), run("DESI CPL (DR2+CMB+DESY5)", -0.75, -0.86), run("constant w0 = -0.75", -0.75, 0.0)]
for o in out: print(o)
json.dump(out, open("code/acceleration.json", "w"), indent=1)
