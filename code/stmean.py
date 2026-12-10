"""v238b: exact Poisson-mean response of the smeared Benincasa-Dowker operator to boosted plane waves (see stmean_predeclared.md)."""
import numpy as np, json
from scipy.special import kv
eps, m = 0.05, 0.2
pref = 4/np.sqrt(6)*np.sqrt(eps)
def K(tau):
    xi = eps*np.pi*tau**4/24
    return np.exp(-xi)*(1 - 9*xi + 8*xi**2 - 4/3*xi**3)
xg, wg = np.polynomial.legendre.leggauss(160)
tau_max = 9.5
taus = (xg+1)/2*tau_max; wt = wg*tau_max/2
def inner(tau, eta, delta, T=None):
    """int_tau^inf dt r e^{(i m cosh eta - delta) t} j0(m sinh eta r), r = sqrt(t^2 - tau^2)."""
    tmax = T if T is not None else tau + 45/delta
    # near the cone tip t = tau + w^2 (sqrt behaviour), then uniform steps
    w = np.linspace(0, 1, 4001); t1 = tau + w**2; dt1 = 2*w
    n2 = int((tmax - tau - 1)/0.02) + 1; n2 += (n2 % 2 == 0)
    t2 = np.linspace(tau + 1, tmax, max(n2, 3)); 
    def f(t):
        r = np.sqrt(np.maximum(t*t - tau*tau, 0)); a = m*np.sinh(eta)*r
        j0 = np.where(a > 1e-12, np.sin(a)/np.where(a > 1e-12, a, 1), 1.0)
        return r*np.exp((1j*m*np.cosh(eta) - delta)*t)*j0
    def simpson(y, x):
        h = (x[-1]-x[0])/(len(x)-1); return h/3*(y[0] + y[-1] + 4*y[1:-1:2].sum() + 2*y[2:-1:2].sum())
    if T is not None and T <= tau + 1:
        w = np.linspace(0, np.sqrt(max(T-tau, 0)), 4001); t1 = tau + w**2
        return simpson(f(t1)*2*w, w)
    return simpson(f(t1)*dt1, w) + simpson(f(t2), t2)
def response(eta, delta, T=None):
    I = sum(wt[i]*taus[i]*K(taus[i])*inner(taus[i], eta, delta, T) for i in range(len(taus)) if T is None or taus[i] < T)
    return pref*(-1 + eps*4*np.pi*I)
def closed(delta):
    s = delta - 1j*m
    I = sum(wt[i]*taus[i]*K(taus[i])*taus[i]*kv(1, s*taus[i])/s for i in range(len(taus)))
    return pref*(-1 + eps*4*np.pi*I)
out = {"m2": m*m}
deltas = [0.02, 0.01, 0.005, 0.0025]
E0 = {}; R = {}
for d in deltas:
    num, cf = response(0, d), closed(d)
    E0[str(d)] = dict(numeric=[num.real, num.imag], closed=[cf.real, cf.imag], relerr=float(abs(num-cf)/abs(cf)))
    print("delta", d, "rest numeric", num, "closed", cf, flush=True)
out["E0"] = E0
for eta in (0, 1, 2, 3):
    R[eta] = {}
    for d in deltas[-2:]:
        z = response(eta, d); R[eta][str(d)] = [z.real, z.imag]; print("eta", eta, "delta", d, z, flush=True)
out["boosted"] = R
sharp = {}
for T in (8.0, 10.0):
    z0, z3 = response(0, 0.0, T), response(3, 0.0, T)
    sharp[str(T)] = dict(eta0=[z0.real, z0.imag], eta3=[z3.real, z3.imag], reldiff=float(abs(z3-z0)/abs(z0)))
    print("sharp T", T, z0, z3, flush=True)
out["sharp"] = sharp
json.dump(out, open("stmean.json", "w"), indent=1)
