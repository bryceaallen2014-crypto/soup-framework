import numpy as np, json
from scipy.optimize import least_squares, minimize
d21,d31=7.49e-5*1e6,2.513e-3*1e6; m1=2.28
nu=(m1,np.sqrt(m1**2+d21),np.sqrt(m1**2+d31))
L={'nu':np.log([nu[1]/nu[0],nu[2]/nu[1]]),'lep':np.log([206.8,16.82]),'up':np.log([588,136]),'down':np.log([20.0,53.9])}
F=list(L)
def lr(p,f):
    k,D=p[0],p[1]; s=p[2+F.index(f)]; c=np.cos([s,s+D,s+2*D]); return k*np.array([c[0]-c[1],c[1]-c[2]])
def res(p): return np.concatenate([lr(p,f)/L[f]-1 for f in F])
best=None
for k0 in [5,40,500,5000,50000]:
  for D0 in [0.003,0.02,0.2,0.7]:
    for s0 in [0.1,0.5,1.0]:
      r=least_squares(res,[k0,D0]+[s0]*4,bounds=([0,1e-4,0,0,0,0],[1e6,np.pi,np.pi,np.pi,np.pi,np.pi]))
      if best is None or r.cost<best.cost: best=r
p=best.x; e=res(p); out=dict(kappa=p[0],Delta_deg=np.degrees(p[1]),starts_deg={f:np.degrees(p[2+i]) for i,f in enumerate(F)},
  frac_err={f:e[2*i:2*i+2].tolist() for i,f in enumerate(F)},mass_pass=bool(np.all(np.abs(e)<0.10)))
def axes(f,phi):
    s=p[2+F.index(f)]; D=p[1]; th=[s,s+D,s+2*D]
    v=[np.array([np.sin(t)*np.cos(phi),np.sin(t)*np.sin(phi),np.cos(t)]) for t in th]
    e1=v[0]; e2=v[1]-e1*(e1@v[1]); e2/=np.linalg.norm(e2); e3=np.cross(e1,e2); return np.array([e1,e2,e3])
def angles(V):
    V=np.abs(V); s13=V[0,2]; c13=np.sqrt(1-s13**2); return np.degrees([np.arcsin(min(V[0,1]/c13,1)),np.arcsin(min(V[1,2]/c13,1)),np.arcsin(s13)])
meas={'quark':(('up','down'),[13.04,2.38,0.201]),'lepton':(('lep','nu'),[33.6,48.5,8.53])}
mix={}
for sec,((a,b),m) in meas.items():
    g=lambda dp: np.sum((angles(axes(a,0)@axes(b,dp[0]).T)/np.array(m)-1)**2)
    r=min((minimize(g,[x],method='Nelder-Mead') for x in np.linspace(0,np.pi,13)),key=lambda r:r.fun)
    ang=angles(axes(a,0)@axes(b,r.x[0]).T); mix[sec]=dict(dphi_deg=float(np.degrees(r.x[0])),pred=ang.tolist(),meas=m,frac_err=(ang/np.array(m)-1).tolist(),
        passed=bool(np.all(np.abs(ang/np.array(m)-1)<0.25)))
out['mixing']=mix
print(json.dumps(out,indent=1,default=float)); json.dump(out,open('similarity.json','w'),indent=1,default=float)
