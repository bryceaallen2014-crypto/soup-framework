"""v348 (see unify_predeclared.md): two-loop SM gauge running to Gyre's grain scale."""
import json, math, numpy as np
from scipy.integrate import solve_ivp
MZ = 91.1876; aem_inv = 127.951; s2 = 0.23122; as_ = 0.1180; yt0 = 0.97
a1 = (5 / 3) / aem_inv / (1 - s2); a2 = 1 / aem_inv / s2; a3 = as_
b = np.array([41 / 10, -19 / 6, -7.0])
B = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12.0], [11 / 10, 9 / 2, -26.0]])
c = np.array([17 / 10, 3 / 2, 2.0])
def rhs(t, y):
    ainv = y[:3]; yt = y[3]; al = 1 / ainv
    d = -b / (2 * math.pi) - (B @ al) / (8 * math.pi**2) + c * yt**2 / (32 * math.pi**3)
    g2 = 4 * math.pi * al
    dyt = yt / (16 * math.pi**2) * (4.5 * yt**2 - 0.85 * g2[0] - 2.25 * g2[1] - 8 * g2[2])
    return list(d) + [dyt]
y0 = [1 / a1, 1 / a2, 1 / a3, yt0]
mu_g = 1.220890e19 / 2.096; mu_P = 1.220890e19
T = math.log(mu_P / MZ) + 0.5
sol = solve_ivp(rhs, [0, T], y0, dense_output=True, rtol=1e-10, atol=1e-12)
def at(mu): return sol.sol(math.log(mu / MZ))[:3]
ag = at(mu_g); aP = at(mu_P)
spread = float((ag.max() - ag.min()) / ag.min())
ts = np.linspace(0, T, 20001); Y = sol.sol(ts)[:3]
def cross(i, j):
    d = Y[i] - Y[j]; k = np.where(np.sign(d[:-1]) != np.sign(d[1:]))[0]
    return float(MZ * math.exp(ts[k[0]])) if len(k) else None
cr = {'1-2': cross(0, 1), '1-3': cross(0, 2), '2-3': cross(1, 2)}
# extra uniform running for alpha_1 needed to meet the mean of alpha_2, alpha_3 at mu_g (one-loop delta b over ln(mu_g/MZ))
target = 0.5 * (ag[1] + ag[2]); L = math.log(mu_g / MZ); db1 = float((ag[0] - target) * 2 * math.pi / L)
aG = 1 / ag.mean(); mp = 0.938272; GeV_inv_s = 6.582e-25; yr = 3.156e7
tau = (mu_g**4 / (aG**2 * mp**5)) * GeV_inv_s / yr
U1 = spread <= 0.03; U2 = abs(ag[1] - ag[2]) <= 2
res = dict(inputs=dict(a1_inv=1 / a1, a2_inv=1 / a2, a3_inv=1 / a3), mu_g=mu_g, at_mu_g=ag.tolist(), at_planck=aP.tolist(),
           spread=spread, U1=bool(U1), U2=bool(U2), crossings_GeV=cr, delta_b1_needed=db1,
           proton_lifetime_yr_if_unified_at_mu_g=tau, superK_bound_yr=2.4e34, verdict='PASS' if U1 else 'FAIL')
json.dump(res, open('unify.json', 'w'), indent=1); print(json.dumps(res, indent=1))
