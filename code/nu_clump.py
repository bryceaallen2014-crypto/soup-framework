import numpy as np
from scipy.integrate import solve_ivp
h = 0.68; Om = 0.31; OL = 0.69 - 0.0014; Onu = 0.0614/(93.14*h**2)
TNU0 = 1.676e-4; m_dom = 0.050          # heaviest neutrino dominates the neutrino density (eV)
cH0 = 2997.9/h                          # Mpc (Hubble length) in Mpc
def E(a): return np.sqrt(Om/a**3 + Onu/a**3 + OL)
def run(b, k_hMpc, z0=10.0):
    k = k_hMpc*h * cH0                   # k in units of H0/c (k_hMpc in h/Mpc -> 1/Mpc * c/H0)
    def rhs(x, y):
        dm, dmp, dn, dnp = y; a = np.exp(x); e = E(a); hh = 1e-5
        dlnE = (np.log(E(a*np.exp(hh))) - np.log(E(a*np.exp(-hh))))/(2*hh)
        v = 3.6*TNU0/a/m_dom; cs2 = v*v/3        # neutrino velocity dispersion -> effective sound speed^2 (units c^2)
        rm, rn = Om/a**3, Onu/a**3
        jeans = cs2*k*k/(a*a*e*e)
        ddm = -(2 + dlnE)*dmp + 1.5*(rm*dm + rn*dn)/e**2
        ddn = -(2 + dlnE)*dnp + 1.5*(rm*dm + rn*(1 + 2*b*b)*dn)/e**2 - jeans*dn
        return [dmp, ddm, dnp, ddn]
    a0 = 1/(1+z0)
    def blow(x, y): return abs(y[2]) - 1e8   # stop if growth exceeds 1e8 relative (deeply nonlinear)
    blow.terminal = True
    s = solve_ivp(rhs, [np.log(a0), 0.0], [a0, a0, 0.1*a0, 0.1*a0], rtol=1e-8, atol=1e-14, events=blow, dense_output=True)
    x_end = s.t[-1]; dn = s.y[2]; dm = s.y[0]
    # first time neutrino contrast exceeds 100x the matter contrast (lumps far beyond ordinary structure)
    idx = np.where(np.abs(dn) > 100*np.abs(dm))[0]
    z_lump = 1/np.exp(s.t[idx[0]]) - 1 if len(idx) else None
    return float(dn[-1]/dm[-1]), (None if x_end >= -1e-9 else 1/np.exp(x_end) - 1), z_lump
print('neutrino/matter contrast today | z where growth exceeded 1e8 | z where nu contrast > 100x matter')
for b in [0, 20, 200, 3300]:
    for kk in [0.01, 0.1, 1.0, 10.0]:
        r = run(b, kk)
        print(f'b={b:5d} k={kk:5.2f} h/Mpc -> ratio {r[0]:.3g}, blowup z {r[1]}, lump z {r[2]}')
