import numpy as np, json
K=20.46; U=1.0; l=np.sqrt(K/U)
def width90(lump):
    cs=np.cumsum(lump); tot=cs[-1]; best=10**9
    for i in range(len(lump)):
        j=np.searchsorted(cs,cs[i]-lump[i]+0.9*tot)
        if j<len(lump): best=min(best,j-i+1)
    return best
# ---------- E1: 3D radial
def e1(R0):
    dr=0.5; R=200; r=np.arange(dr/2,R,dr); n=len(r)
    gam=np.where(r>150,0.5*(r-150)/50,0.0)
    th=4*np.exp(-r**2/R0**2); p=np.zeros(n)
    def force(th):
        g=np.zeros(n+1); g[1:-1]=(th[1:]-th[:-1])/dr   # gradient at half points, g[0]=0 (centre), g[-1]=0
        rh=np.concatenate([[0],(r[1:]+r[:-1])/2,[R]])
        div=(rh[1:]**2*g[1:]-rh[:-1]**2*g[:-1])/(r**2*dr)
        return K*div-U*np.sin(th)
    def ed(th,p):
        g=np.gradient(th,dr); return (p**2/2+K*g**2/2+U*(1-np.cos(th)))*4*np.pi*r**2*dr
    E0=ed(th,p)[r<150].sum(); dt=0.02; T=3000; f=force(th); acc=0; nacc=0
    for s in range(int(T/dt)):
        p+=0.5*dt*f; p*=np.exp(-gam*dt*0.5); th+=dt*p; f=force(th); p+=0.5*dt*f; p*=np.exp(-gam*dt*0.5)
        if s*dt>=T-800 and s%25==0: acc=acc+ed(th,p); nacc+=1
    e=acc/nacc; e=e[r<150]; cs=np.cumsum(e); R90=r[np.searchsorted(cs,0.9*cs[-1])]
    return dict(R0=float(R0),kept=float(e.sum()/E0),diameter90_grains=float(2*R90),centre_amp=None)
# ---------- 1D chain helpers
M=400; x=np.arange(M); c=M/2; edge=60
gam1=np.zeros(M); gam1[:edge]=np.linspace(0.5,0,edge); gam1[-edge:]=np.linspace(0,0.5,edge)
def run1d(th,T=6000,H=0.0,amax=None):
    p=np.zeros(M); dt=0.05; t=0; a=1.0
    def force(th,a):
        lap=np.zeros(M); lap[1:-1]=th[2:]-2*th[1:-1]+th[:-2]; lap[0]=th[1]-th[0]; lap[-1]=th[-2]-th[-1]
        return (K/a**2)*lap-U*np.sin(th)
    def ed(th,p,a):
        d=np.diff(th); e=p**2/2+U*(1-np.cos(th)); e[:-1]+=K/(4*a**2)*d**2; e[1:]+=K/(4*a**2)*d**2; return e
    E0=ed(th,p,a)[int(c)-60:int(c)+60].sum(); f=force(th,a); acc=0; nacc=0
    Tend=T if amax is None else np.log(amax)/H
    steps=int(Tend/dt)
    for s in range(steps):
        t=s*dt; a=np.exp(H*t)
        p+=0.5*dt*f; p*=np.exp(-(gam1+H)*dt*0.5); th+=dt*p; f=force(th,np.exp(H*(t+dt))); p+=0.5*dt*f; p*=np.exp(-(gam1+H)*dt*0.5)
        if t>=Tend-min(1500,0.25*Tend) and s%10==0: acc=acc+ed(th,p,np.exp(H*t)); nacc+=1
    e=acc/nacc; lump=e[int(c)-60:int(c)+60]
    return dict(kept=float(lump.sum()/E0),width90=int(width90(lump)))
kink=lambda x0: 4*np.arctan(np.exp((x-x0)/l))
res={'E1':{},'E2':{},'E3':{}}
for m in (2,3,4):
    res['E1'][m]=e1(m*l); print('E1',m,res['E1'][m],flush=True)
for gap in (2,4):
    s=l; a=c-(s+gap*l)/2-s/2; b=a+s+gap*l
    th=kink(a)+kink(a+s)-kink(b)-kink(b+s)
    res['E2'][gap]=run1d(th); print('E2',gap,res['E2'][gap],flush=True)
for H in (0.05,0.2):
    d0=2*l; th=kink(c-d0/2)-kink(c+d0/2)
    res['E3'][H]=run1d(th,H=H,amax=4.0); print('E3',H,res['E3'][H],flush=True)
ok=lambda v: 34<=v<=46
out=dict(runs=res,
 E1='PASS' if all(ok(v['diameter90_grains']) for v in res['E1'].values()) else 'FAIL',
 E2='PASS' if all(ok(v['width90']) for v in res['E2'].values()) else 'FAIL',
 E3='PASS' if all(ok(v['width90']) for v in res['E3'].values()) else 'FAIL')
print(json.dumps({k:v for k,v in out.items() if k!='runs'})); json.dump(out,open('widen.json','w'),indent=1)
