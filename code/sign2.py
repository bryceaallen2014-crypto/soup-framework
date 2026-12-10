"""v232: convention-free sign chain for the 0.209 deg rotation. See sign2_predeclared.md"""
import numpy as np, json
out = {}
res = []
for s in (+1, -1):                                   # s = sign of g * theta_dot
    k = 1.0; X = 5.0
    w2 = {+1: k**2 - s*k*X, -1: k**2 + s*k*X}        # omega_pm^2 = k^2 -/+ (g theta_dot) k
    amplified = [h for h in (+1, -1) if w2[h] < 0][0]
    wsmall = {+1: k - s*0.005, -1: k + s*0.005}      # omega_pm = k -/+ (g/2) theta_dot, small rate
    slower = min(wsmall, key=wsmall.get)
    res.append(dict(sign_g_thetadot=s, amplified=amplified, slower=slower, same=amplified == slower))
out["L1"] = res; L1 = all(r["same"] for r in res)
t = np.linspace(0, 2*np.pi, 4001)
def field(dphi):   # observer at fixed z on the +z axis, facing the source (looking toward -z); positive helicity gets extra phase dphi
    return np.real(np.array([1, 1j])[:, None]*np.exp(1j*(dphi - t)) + np.array([1, -1j])[:, None]*np.exp(-1j*t))
p = np.real(np.array([1, 1j])[:, None]*np.exp(-1j*t[:2]))        # positive-helicity field at two instants
ccw = (p[0, 0]*p[1, 1] - p[1, 0]*p[0, 1]) > 0                       # counterclockwise in the xy plane seen from +z
def angle(dphi):
    E = field(dphi); i = np.argmax(E[0]**2 + E[1]**2)
    return ((np.degrees(np.arctan2(E[1, i], E[0, i])) + 90) % 180) - 90
a0, a1 = angle(0.0), angle(0.2)
out.update(L2_positive_helicity_ccw_from_observer=bool(ccw), L2_angle_no_lag_deg=a0, L2_angle_with_lag_deg=a1, L2_rotation_deg=a1 - a0)
L2 = bool(ccw) and (a1 - a0) < 0                                     # clockwise as seen by the observer
out.update(L1=bool(L1), L2=bool(L2))
print(json.dumps(out, indent=1)); json.dump(out, open("sign2.json", "w"), indent=1)
