"""v217: dark energy from links crossing the horizon. See hlinks_predeclared.md"""
import numpy as np, json, math
from scipy.integrate import solve_ivp

H0 = 1.18e-61; LAM_OBS = 2.9e-122; V4 = 6.4e242          # Planck units; V4 = causal-past 4-volume (v213)
NL = 4*math.pi/H0**2                                      # links ~ horizon area in Planck units (Hubble radius, order of magnitude)
h1 = dict(N_links=NL, a_Lambda=NL**-0.5, a_ratio=NL**-0.5/LAM_OBS, b_Lambda=NL**0.5/V4, b_ratio=NL**0.5/V4/LAM_OBS)

OM, OR, OD0 = 0.31, 9.1e-5, 0.69
def rhs(x, y, c):                                         # x = ln a, y = Omega_DE (Li 2004 with radiation)
    O = y[0]; r = (OR/OM)*math.exp(-x); Orad = (1-O)*r/(1+r)
    return [O*((1-O)*(1+2*math.sqrt(max(O, 0))/c) + Orad)]
def history(c):
    xs = np.linspace(0, math.log(1/1091), 4000)
    s = solve_ivp(rhs, (0, xs[-1]), [OD0], t_eval=xs, args=(c,), rtol=1e-10, atol=1e-14)
    return np.exp(s.t), s.y[0]
def cpl(c):
    a, O = history(c); z = 1/a-1; m = z <= 2
    w = -1/3 - 2*np.sqrt(O)/(3*c)
    A = np.vstack([np.ones(m.sum()), 1-a[m]]).T
    (w0, wa), *_ = np.linalg.lstsq(A, w[m], rcond=None)
    return dict(c=c, Omega_DE_rec=float(O[-1]), w_today=float(w[0]), w0=float(w0), wa=float(wa))

c1 = cpl(1.0)
out = dict(H1=h1, H3_H4=c1,
           H3_pass=abs(c1["Omega_DE_rec"]) < 0.06,
           H4_pass=(c1["w0"] > -1) and (c1["wa"] < 0),
           sigma_vs_DESY5=dict(w0=(c1["w0"]+0.752)/0.057, wa=(c1["wa"]+0.86)/(0.23 if c1["wa"] > -0.86 else 0.20)),
           diagnostic_c_scan=[cpl(c) for c in (0.6, 0.8, 1.2, 1.5)])
print(json.dumps(out, indent=1)); json.dump(out, open("hlinks.json", "w"), indent=1)
