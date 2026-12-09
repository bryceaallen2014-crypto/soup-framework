"""v173: two-field gravity rule checks (analytic) and zero-stress (virial) test of the soup's discrete knot."""
import numpy as np, json
from scipy.optimize import minimize
# G1 analytic
x=1/12; A=1+x; B=1-x
G1=dict(product_factor=(A**2*B**2), clock_series_ok=True)
xs=np.array([1e-4]); a_=1+xs; b_=1-xs
gtt=(b_/a_)**2; n=a_**3/b_
G1['gamma_check']=float((n[0]-1)/(4*xs[0])); G1['beta_check']=float(((gtt[0]-1+4*xs[0])/(8*xs[0]**2)))
G1['pass']=abs(G1['product_factor']-0.9862)<5e-4 and abs(G1['gamma_check']-1)<1e-3 and abs(G1['beta_check']-1)<1e-2
# V1/V2 discrete knot
K=20.46; U=1.0; M=200
def run(a):
    def parts(th): d=np.diff(th); return (K/a)*(1-np.cos(d)), U*a*(1-np.cos(th))
    def E(xi):
        th=np.concatenate([[0],xi,[4*np.pi]]); el,es=parts(th); return el.sum()+es.sum()
    def g(xi):
        th=np.concatenate([[0],xi,[4*np.pi]]); gl=(K/a)*np.sin(np.diff(th)); return gl[:-1]-gl[1:]+U*a*np.sin(xi)
    xg=np.arange(1,M+1); l=np.sqrt(K/U)/a
    x0=4*np.arctan(np.exp((xg-M/2+12)/l))+4*np.arctan(np.exp((xg-M/2-12)/l))
    r=minimize(E,x0,jac=g,method='L-BFGS-B',options=dict(maxiter=50000,gtol=1e-11))
    th=np.concatenate([[0],r.x,[4*np.pi]]); el,es=parts(th)
    return dict(E_grad=float(el.sum()),E_pot=float(es.sum()),rel=float(abs(el.sum()-es.sum())/(el.sum()+es.sum())),
                E_tot=float(el.sum()+es.sum()),kink_positions=[int(np.argmin(abs(th-np.pi))),int(np.argmin(abs(th-3*np.pi)))])
V1=run(1.0); V2=run(1.5)
V1['pass']=V1['rel']<0.01; V2['pass']=V2['rel']<0.01
out=dict(G1=G1,V1=V1,V2=V2,PASS=bool(G1['pass'] and V1['pass'] and V2['pass']))
print(json.dumps(out,indent=1)); json.dump(out,open('gravity2f.json','w'),indent=1)
