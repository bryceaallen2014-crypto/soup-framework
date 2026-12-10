"""v205: thawing periodic quintessence twist; w0 and roll since recombination. See readingB_predeclared.md"""
import numpy as np, json, math
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
Om, Or = 0.31, 9e-5
alpha = 1/137.036
def run(fM, th0, L4):
    # units: H0 = 1, reduced Planck mass = 1; rho_crit0 = 3. fM = f / M_P,red. L4 = Lambda^4 in units of rho_crit0*... (solved)
    def rhs(N, y):
        th, dth = y  # dth = d theta / dN
        a = math.exp(N)
        V = L4 * (1 + math.cos(th))
        rho_m = 3 * (Om * a**-3 + Or * a**-4)
        # H^2 = (rho_m + V) / (3 - fM^2 dth^2 / 2)
        H2 = (rho_m + V) / (3 - 0.5 * fM**2 * dth**2)
        dV = -L4 * math.sin(th)
        # phi'' + (3 + Hdot/H^2) phi' + dV/dphi / H^2 = 0 ; with phi = fM th
        p_m = 3 * Or * a**-4 / 3
        rho_phi = 0.5 * fM**2 * dth**2 * H2 + V
        p_phi = 0.5 * fM**2 * dth**2 * H2 - V
        HdotH2 = -1.5 * (rho_m + Or*a**-4 + rho_phi + p_phi + p_m) / (3 * H2)
        ddth = -(3 + HdotH2) * dth - dV / (fM**2 * H2)
        return [dth, ddth]
    N0 = math.log(1/1100.0)
    sol = solve_ivp(rhs, [N0, 0.0], [th0, 0.0], rtol=1e-8, atol=1e-10, dense_output=True)
    th, dth = sol.y[:, -1]
    V = L4 * (1 + math.cos(th)); rho_m = 3 * (Om + Or)
    H2 = (rho_m + V) / (3 - 0.5 * fM**2 * dth**2)
    K = 0.5 * fM**2 * dth**2 * H2
    return (K - V) / (K + V), (K + V) / (3 * H2), abs(th - th0)
out = []
for fG in [1e16, 3e16, 1e17, 3e17, 1e18, 2.4e18]:
    fM = fG / 2.435e18
    for th0 in [0.05, 0.2, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0]:
        try:
            L4 = brentq(lambda L: run(fM, th0, L)[1] - (1 - Om - Or), 1e-3, 1e3)
        except Exception:
            continue
        w0, od, dth = run(fM, th0, L4)
        out.append(dict(f_GeV=fG, theta_i=th0, w0=w0, dtheta=dth, beta_deg=math.degrees(alpha * dth / (4 * math.pi))))
json.dump(out, open("code/readingB.json", "w"), indent=1)
ok = [o for o in out if -0.85 <= o["w0"] <= -0.65]
print("models with DESI-like w0:", len(ok))
for o in sorted(out, key=lambda o: -o["beta_deg"])[:6]: print(o)
print("max beta among DESI-like w0:", max([o["beta_deg"] for o in ok], default=None))
