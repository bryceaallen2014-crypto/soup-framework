import torch, math, json, sys, numpy as np
torch.set_default_dtype(torch.float64); torch.manual_seed(3)
R=5.0; Np=45; dphi=2*math.pi/Np; sig=0.7; eps=1.0; zc=0.7; pitch=1.6
kb=200.0; kbend=1.0; sig_ss=0.6
def post(zmin,zmax):
    rings=np.arange(zmin,zmax+zc,zc); pts=[]
    for j,z in enumerate(rings):
        off=0.5*dphi*(j%2)
        for i in range(Np): pts.append((R*math.cos(i*dphi+off),R*math.sin(i*dphi+off),z))
    return torch.tensor(pts)
def build(theta,b,rs=R+0.65,tail=6):
    n_arc=int(round(rs*theta/b)); phis=np.linspace(0,theta,n_arc+1)
    hel=lambda p: np.array([rs*math.cos(p),rs*math.sin(p),pitch*p/(2*math.pi)])
    T=lambda p: (lambda v: v/np.linalg.norm(v))(np.array([-rs*math.sin(p),rs*math.cos(p),pitch/(2*math.pi)]))
    pts=[hel(p) for p in phis]
    start=[hel(0)-T(0)*b*k for k in range(tail,0,-1)]; end=[hel(theta)+T(theta)*b*k for k in range(1,tail+1)]
    X=np.array(start+pts+end); u0=-T(0); u1=T(theta)
    return torch.tensor(X),torch.tensor(u0),torch.tensor(u1),tail+n_arc//2
def rep(d,s): return eps*((s/d).clamp(max=3.0))**12
def energy(X,P,b,u0,u1,Th,Tl):
    d=X[1:]-X[:-1]; L=d.norm(dim=1); E=kb*((L-b)**2).sum()
    c=(d[1:]*d[:-1]).sum(1)/(L[1:]*L[:-1]); E=E+kbend*(1-c).sum()
    D=torch.cdist(X,P); E=E+rep(D[D<2.5*sig],sig).sum()
    S=torch.cdist(X,X); n=len(X); m=torch.triu(torch.ones(n,n,dtype=torch.bool),3)
    Ss=S[m]; E=E+rep(Ss[Ss<2.5*sig_ss],sig_ss).sum()
    return E-Th*(X[0]@u0)-Tl*(X[-1]@u1)
def minimize(X,P,b,u0,u1,Th,Tl,iters=300):
    X=X.clone().requires_grad_(True)
    opt=torch.optim.LBFGS([X],lr=1,max_iter=iters,line_search_fn='strong_wolfe',tolerance_grad=1e-9,tolerance_change=1e-12)
    def cl():
        opt.zero_grad(); E=energy(X,P,b,u0,u1,Th,Tl); E.backward(); return E
    opt.step(cl); return X.detach()
def ang(x): return math.atan2(float(x[1]),float(x[0]))
def slip_ratio(theta,b,Th,kmax=3e4,step=1.04):
    X,u0,u1,mid=build(theta,b); P=post(-3,pitch*theta/(2*math.pi)+3)
    X=minimize(X,P,b,u0,u1,Th,Th,iters=1000); a0=ang(X[mid]); k=1.0; last=1.0
    rs=float(torch.sqrt(X[mid,0]**2+X[mid,1]**2))
    while k<kmax:
        k*=step; X=minimize(X,P,b,u0,u1,Th,Th*k)
        da=(ang(X[mid])-a0+math.pi)%(2*math.pi)-math.pi
        if abs(da)>dphi or not torch.isfinite(X).all(): return last,rs
        last=k
    return kmax,rs
# commensurate spacing from a relaxed wrap at T_hold=1
X,u0,u1,mid=build(math.pi,0.79); P=post(-3,4); X=minimize(X,P,0.79,u0,u1,1.0,1.0,iters=2000)
rs=float(torch.sqrt(X[mid,0]**2+X[mid,1]**2)); b_c=rs*dphi; b_i=1.309*b_c
print('strand radius',rs,'b_comm',b_c,file=sys.stderr)
thetas=[0.5*math.pi,math.pi,2*math.pi,3*math.pi,4*math.pi]
out={'rs':rs,'b_comm':b_c,'b_incomm':b_i,'runs':{}}
for name,b in (('comm',b_c),('incomm',b_i)):
    for Th in ((1.0,4.0) if name=='comm' else (1.0,)):
        rows=[]
        for th in thetas:
            r,rsl=slip_ratio(th,b,Th); rows.append(dict(theta=th,ratio=r,rs=rsl)); print(name,Th,round(th,3),r,file=sys.stderr)
        out['runs'][f'{name}_T{Th:g}']=rows
def fit(rows):
    x=np.array([r['theta'] for r in rows]); y=np.log([r['ratio'] for r in rows])
    A=np.vstack([x,np.ones_like(x)]).T; (m,c),*_=np.linalg.lstsq(A,y,rcond=None)
    r2=1-((y-(m*x+c))**2).sum()/max(((y-y.mean())**2).sum(),1e-30); return float(m),float(c),float(r2)
c1=out['runs']['comm_T1']; c4=out['runs']['comm_T4']; i1=out['runs']['incomm_T1']
mu_c,_,r2=fit(c1); mu_i,_,r2i=fit(i1)
r_pi=[r['ratio'] for r in c1 if abs(r['theta']-math.pi)<1e-9][0]
q3=[abs(a['ratio']/b['ratio']-1) for a,b in zip(c4,c1) if a['theta']>=math.pi-1e-9]
out.update(mu_comm=mu_c,R2_comm=r2,mu_incomm=mu_i,R2_incomm=r2i,ratio_at_pi=r_pi,Q3_rel_diffs=q3,
  Q1='PASS' if r_pi>=1.2 else 'FAIL',Q2='PASS' if r2>=0.95 and mu_c>0 else 'FAIL',
  Q3='PASS' if max(q3)<=0.2 else 'FAIL',Q4='PASS' if mu_i<0.5*mu_c else 'FAIL',
  wraps_for_e150=(150/(2*math.pi*mu_c) if mu_c>0 else None))
out['Q5']='PASS' if out['wraps_for_e150'] is not None and out['wraps_for_e150']<=3 else 'FAIL'
print(json.dumps({k:v for k,v in out.items() if k!='runs'},indent=1)); json.dump(out,open('grip.json','w'),indent=1)
