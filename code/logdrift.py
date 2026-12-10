"""v210: matter-sourced twist drift; redshift shape of light rotation. See logdrift_predeclared.md"""
import numpy as np, math, json
from scipy.integrate import solve_ivp
Om, Or = 0.31, 9e-5; OL = 1 - Om - Or
def E2(N): a = math.exp(N); return Om*a**-3 + Or*a**-4 + OL
def dlnH(N):
    a = math.exp(N); return 0.5*(-3*Om*a**-3 - 4*Or*a**-4)/E2(N)
def Omm(N): return Om*math.exp(-3*N)/E2(N)
def rhs(N, y, b):
    p, dp = y
    return [dp, -(3 + dlnH(N))*dp + 3*b*Omm(N)]
b = 1.0  # results scale linearly with beta
N0 = math.log(1e-8)
sol = solve_ivp(rhs, [N0, 0.0], [0.0, 0.0], args=(b,), dense_output=True, rtol=1e-9, atol=1e-12)
phi = lambda z: sol.sol(-math.log(1+z))[0]
d = lambda z: phi(0) - phi(z)
R = d(8)/d(1100)
out = {"dphi_1100_per_beta": d(1100), "dphi_8_per_beta": d(8), "R_reion_over_cmb": R,
       "ln_ratio_check": math.log(9)/math.log(1100), "slope_at_z10": sol.sol(-math.log(11))[1]}
alpha = 1/137.036; beta_rad = math.radians(0.277)
dtheta = beta_rad*4*math.pi/alpha
for bc in (3.4e-3, 1e-3, 1e-4):
    out[f"f_over_MP_at_beta_{bc}"] = bc*d(1100)/dtheta
    out[f"f_GeV_at_beta_{bc}"] = bc*d(1100)/dtheta*2.435e18
for z in (0.5, 1, 2, 8, 20, 100, 1100):
    out[f"rot_deg_z{z}"] = 0.277*d(z)/d(1100)
print(json.dumps(out, indent=1)); json.dump(out, open("code/logdrift.json","w"), indent=1)
