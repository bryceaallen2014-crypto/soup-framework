"""v176: knot pinches off from a skin boundary into the bulk; energy split between bulk and boundary absorbers."""
import numpy as np, json
from scipy.optimize import minimize
K=20.46; U=1.0; M=400; a=1.5; dt=0.02
def ener(th_in,site):
    th=np.concatenate([[0.0],th_in,[4*np.pi]]); return np.sum(K*(1-np.cos(np.diff(th))))+np.sum(site*(1-np.cos(th_in)))
def grad(th_in,site):
    th=np.concatenate([[0.0],th_in,[4*np.pi]]); gl=K*np.sin(np.diff(th)); return gl[:-1]-gl[1:]+site*np.sin(th_in)
x=np.arange(1,M+1); l=np.sqrt(K/U)/a
x0=4*np.arctan(np.exp((x-240+6)/l))+4*np.arctan(np.exp((x-240-6)/l))
skin=np.full(M,U*a**2); bulk=skin.copy(); bulk[200:]=U
r=minimize(lambda t:ener(t,skin),x0,jac=lambda t:grad(t,skin),method='L-BFGS-B',options=dict(maxiter=50000,gtol=1e-11))
th0=r.x
rb=minimize(lambda t:ener(t,np.full(M,U)),x0,jac=lambda t:grad(t,np.full(M,U)),method='L-BFGS-B',options=dict(maxiter=50000,gtol=1e-11))
def run(Tp):
    th=th0.copy(); v=np.zeros(M); dL=np.zeros(M); dR=np.zeros(M); dL[:30]=0.5; dR[-30:]=0.5
    eL=eR=0.0; maxd=0.0
    def site_at(t):
        s=1.0 if Tp==0 else min(1.0,t/Tp); return skin+(bulk-skin)*s
    f=-grad(th,site_at(0.0))
    for n in range(int(400/dt)):
        t=(n+1)*dt; v+=0.5*dt*f; th+=dt*v; f=-grad(th,site_at(t)); v+=0.5*dt*f
        eL+=dt*np.sum(dL*v*v); eR+=dt*np.sum(dR*v*v); v*=np.exp(-(dL+dR)*dt)
        if n%50==0:
            full=np.concatenate([[0.0],th,[4*np.pi]]); maxd=max(maxd,np.diff(full).max())
    full=np.concatenate([[0.0],th,[4*np.pi]]); centre=int(np.argmin(abs(full-2*np.pi)))
    return dict(T_p=Tp,bulk_absorbed=float(eR),boundary_absorbed=float(eL),f_bulk=float(eR/rb.fun),f_boundary=float(eL/rb.fun),
                max_twist=float(maxd),knot_centre=centre)
res=[run(0.32),run(0.0),run(5.0)]
main=res[0]; f=main['f_bulk']
main['verdict']='PASS' if f<=0.06 else ('FAIL' if f>0.10 else 'PARTIAL')
main['P2']=bool(main['max_twist']<np.pi and main['knot_centre']>200)
out=dict(E_bulk_knot=float(rb.fun),runs=res)
print(json.dumps(out,indent=1)); json.dump(out,open('pinchoff.json','w'),indent=1)
