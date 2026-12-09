"""Steady circular orbits of the wake model (continuous-time, wake3.py), Oza-Rosales-Bush style.
Knot at angle 0 moving +y. Past point lag s: separation d=2R sin(ws/2); unit vector (sin(ws/2), cos(ws/2)) in (radial, tangential).
F = C k int_0^inf J1(k d) u_hat exp(-s/Me) ds.  Tangential: F_t = drag*u.  Radial: -u^2/R = F_r - kappa R."""
import numpy as np
from scipy.special import j1
K=2*np.pi; C=0.005; drag=-np.log(0.8)
def forces(R,u,Me,ds=0.02):
    s=np.arange(ds/2,8*Me,ds); w=u/R; d=2*R*np.abs(np.sin(w*s/2))
    g=C*K*j1(K*d)*np.exp(-s/Me)*ds
    return (g*np.sin(w*s/2)).sum(), (g*np.cos(w*s/2)).sum()
def solutions(R,Me):
    us=np.linspace(0.01,0.4,140); h=np.array([forces(R,u,Me)[1]-drag*u for u in us]); out=[]
    for i in range(len(us)-1):
        if h[i]>0 and h[i+1]<=0:   # stable speed root
            u=us[i]+(us[i+1]-us[i])*h[i]/(h[i]-h[i+1]); Fr,_=forces(R,u,Me); out.append((u,(Fr+u*u/R)/R))
    return out
def theory(Me,Rs):
    rows=[]
    for R in Rs:
        for u,kap in solutions(R,Me): rows.append((R,u,kap))
    return np.array(rows)
if __name__=="__main__":
    import json
    Rs=np.arange(0.2,2.6,0.01); res={}
    for Me in [10,15]:
        t=theory(Me,Rs); res[Me]=t.tolist(); np.save(f'orbit_theory_Me{Me}.npy',t)
        print("Me",Me,"rows",len(t))
