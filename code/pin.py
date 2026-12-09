import numpy as np, json
from scipy.optimize import minimize
N=80; k=20.46; A=1.0; p=np.sqrt(2/3); rng=np.random.default_rng(0)
def E(x,l0): d=np.diff(x); return 0.5*k*np.sum((d-l0)**2)-A*np.sum(np.cos(2*np.pi*x))-A*np.sum(np.cos(2*np.pi*x/p))
def G(x,l0):
    d=np.diff(x); g=np.zeros(N); f=k*(d-l0); g[:-1]-=f; g[1:]+=f
    g+=A*2*np.pi*np.sin(2*np.pi*x)+A*2*np.pi/p*np.sin(2*np.pi*x/p); return g
out=[]
for l0 in np.linspace(0.70,1.15,41):
    best=None
    for s0 in np.linspace(0.70,1.15,12):
        for _ in range(2):
            x0=np.arange(N)*s0+rng.uniform(0,1)
            r=minimize(E,x0,args=(l0,),jac=G,method='L-BFGS-B',options=dict(maxiter=5000,gtol=1e-9))
            if best is None or r.fun<best.fun: best=r
    s=(best.x[-1]-best.x[0])/(N-1); out.append((float(l0),float(s),float(best.fun/N)))
    print('l0 %.4f -> settled spacing %.4f'%(l0,s))
L=np.array([o[0] for o in out]); S=np.array([o[1] for o in out])
f1=np.mean(abs(S-1.0)<=0.01); f2=np.mean(abs(S-p)<=0.01); f3=np.mean(abs(S-L)<=0.01)
P1=f1>=0.10; P2=f2>=0.10; P3=f3<=0.60
print('locked at 1.0: %.2f ; locked at sqrt(2/3): %.2f ; follows own length: %.2f'%(f1,f2,f3)); print('P1',P1,'P2',P2,'P3',P3,'PASS',P1 and P2 and P3)
json.dump(dict(out=out,f1=f1,f2=f2,f3=f3,P=[bool(P1),bool(P2),bool(P3)]),open('pin_results.json','w'))
