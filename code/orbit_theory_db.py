"""Steady orbits for FIX (k=2pi) and DB (k = alpha*u, alpha=2pi/0.14: de Broglie, lambda=1 at u=0.14) wake models."""
import numpy as np
from scipy.special import j1
drag=-np.log(0.8); ALPHA=2*np.pi/0.14
def forces(R,u,Me,C,k,ds=0.02):
    s=np.arange(ds/2,8*Me,ds); w=u/R; d=2*R*np.abs(np.sin(w*s/2)); g=C*k*j1(k*d)*np.exp(-s/Me)*ds
    return (g*np.sin(w*s/2)).sum(),(g*np.cos(w*s/2)).sum()
def kof(model,u): return 2*np.pi if model=='FIX' else ALPHA*u
def theory(model,Me,C,Rs):
    rows=[]; us=np.linspace(0.02,0.4,120)
    for R in Rs:
        h=np.array([forces(R,u,Me,C,kof(model,u))[1]-drag*u for u in us])
        for i in range(len(us)-1):
            if h[i]>0 and h[i+1]<=0:
                u=us[i]+(us[i+1]-us[i])*h[i]/(h[i]-h[i+1]); Fr,_=forces(R,u,Me,C,kof(model,u)); rows.append((R,u,(Fr+u*u/R)/R)); break
    return np.array(rows)
def bands(t):
    R,u,k=t.T; ok=(np.gradient(k,R)<0)&(k>0); out=[];i=0
    while i<len(R):
        if ok[i]:
            j=i
            while j<len(R) and ok[j]: j+=1
            out.append(t[i:j]); i=j
        else: i+=1
    return out
if __name__=="__main__":
    Rs=np.arange(0.15,3.0,0.01)
    for model in ['FIX','DB']:
        for C in [0.003,0.008]:
            t=theory(model,10,C,Rs); np.save(f'th_{model}_{C}.npy',t)
            print(model,C,'speed~',t[-1,1].round(3))
            for b in bands(t): print('   R %.2f-%.2f  u %.3f-%.3f  uR %.3f-%.3f'%(b[0,0],b[-1,0],b[0,1],b[-1,1],b[0,0]*b[0,1],b[-1,0]*b[-1,1]))
