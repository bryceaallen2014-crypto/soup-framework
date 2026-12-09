"""v173 post-hoc (unscored): does the virial mismatch scale as (grain/knot width)^2? Vary K/U at a = 1, and chain length."""
import numpy as np, json
from scipy.optimize import minimize
def run(KU,M,a=1.0,U=1.0):
    K=KU*U
    def parts(th): d=np.diff(th); return (K/a)*(1-np.cos(d)), U*a*(1-np.cos(th))
    def E(xi):
        th=np.concatenate([[0],xi,[4*np.pi]]); el,es=parts(th); return el.sum()+es.sum()
    def g(xi):
        th=np.concatenate([[0],xi,[4*np.pi]]); gl=(K/a)*np.sin(np.diff(th)); return gl[:-1]-gl[1:]+U*a*np.sin(xi)
    xg=np.arange(1,M+1); l=np.sqrt(K/U)/a
    x0=4*np.arctan(np.exp((xg-M/2+3*l)/l))+4*np.arctan(np.exp((xg-M/2-3*l)/l))
    r=minimize(E,x0,jac=g,method='L-BFGS-B',options=dict(maxiter=200000,gtol=1e-12))
    th=np.concatenate([[0],r.x,[4*np.pi]]); el,es=parts(th)
    return float((el.sum()-es.sum())/(el.sum()+es.sum()))
out={}
for KU,M in [(20.46,200),(20.46,400),(81.84,400),(327.4,800)]:
    w=np.sqrt(KU); rel=run(KU,M); out[f"KU{KU}_M{M}"]=dict(width_grains=float(w),rel=rel,rel_times_w2=rel*w**2)
    print(KU,M,'width %.1f'%w,'mismatch %.5f'%rel,'x w^2 = %.3f'%(rel*w**2),flush=True)
json.dump(out,open('gravity2f_posthoc.json','w'),indent=1)
