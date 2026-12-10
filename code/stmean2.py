"""v238c (see stmean2_predeclared.md): reuses stmean.py's integrals."""
import numpy as np, json, importlib.util, sys
src=open("stmean.py").read().split("out = {")[0]; exec(src)
from scipy.special import kv
def closed_q2(q2):
    # rest frame with complex frequency w: q^2 = w^2, s = -i w with Re s > 0
    w = np.sqrt(q2+0j); s = -1j*w
    if s.real < 0: s = -s
    I = sum(wt[i]*taus[i]*K(taus[i])*taus[i]*kv(1, s*taus[i])/s for i in range(len(taus)))
    return pref*(-1 + eps*4*np.pi*I)
prev = json.load(open("stmean.json"))
R = {eta: {d: complex(*prev["boosted"][str(eta)][d]) for d in prev["boosted"][str(eta)]} for eta in (0,1,2,3)}
for eta in (0,1,2,3):
    z = response(eta, 0.00125); R[eta]["0.00125"] = z; print("eta", eta, z, flush=True)
lim = {eta: 2*R[eta]["0.00125"] - R[eta]["0.0025"] for eta in R}
lim_old = {eta: 2*R[eta]["0.0025"] - R[eta]["0.005"] for eta in R}
C1 = {eta: dict(limit=[lim[eta].real, lim[eta].imag], rel_to_rest=float(abs(lim[eta]-lim[0])/abs(lim[0])),
               stability=float(abs(lim[eta]-lim_old[eta])/abs(lim[eta]))) for eta in R}
C2 = {}
for eta in (1,2,3):
    for d in ("0.005","0.0025","0.00125"):
        q2 = (m*np.cosh(eta) - 1j*float(d))**2 - (m*np.sinh(eta))**2
        c = closed_q2(q2); C2[f"{eta}_{d}"] = float(abs(R[eta][d]-c)/abs(c))
out = dict(C1=C1, C2=C2, C1_pass=bool(all(C1[e]["rel_to_rest"] < 0.01 for e in (1,2,3)) and all(C1[e]["stability"] < 0.01 for e in R)),
           C2_pass=bool(max(C2.values()) < 0.005))
json.dump(out, open("stmean2.json","w"), indent=1); print(json.dumps(out, indent=1))
