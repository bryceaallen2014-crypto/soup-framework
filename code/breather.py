import numpy as np, json
K=20.46; U=1.0; l=np.sqrt(K/U); M=400; c=M/2; x=np.arange(M); edge=60
gam=np.zeros(M); gam[:edge]=np.linspace(0.5,0,edge); gam[-edge:]=np.linspace(0,0.5,edge)
def force(th):
    lap=np.zeros(M); lap[1:-1]=th[2:]-2*th[1:-1]+th[:-2]; lap[0]=th[1]-th[0]; lap[-1]=th[-2]-th[-1]
    return K*lap-U*np.sin(th)
def edens(th,p):
    d=np.diff(th); e=p**2/2+U*(1-np.cos(th)); e[:-1]+=K/4*d**2; e[1:]+=K/4*d**2; return e
res={}
for mult in (1,2,4):
    d0=mult*l; x1=c-d0/2; x2=c+d0/2
    th=4*np.arctan(np.exp((x-x1)/l))-4*np.arctan(np.exp((x-x2)/l)); p=np.zeros(M)
    E0=edens(th,p)[int(c)-60:int(c)+60].sum()
    dt=0.05; T=6000; steps=int(T/dt); acc=np.zeros(M); nacc=0; tr=[]
    f=force(th)
    for s in range(steps):
        p+=0.5*dt*f; p*=np.exp(-gam*dt*0.5); th+=dt*p; f=force(th); p+=0.5*dt*f; p*=np.exp(-gam*dt*0.5)
        if s*dt>=T-1500 and s%10==0:
            e=edens(th,p); acc+=e; nacc+=1; tr.append(float(th[int(c)]))
    eav=acc/nacc; lump=eav[int(c)-60:int(c)+60]; Elump=lump.sum()
    cs=np.cumsum(lump); tot=cs[-1]; best=999
    for i in range(len(lump)):
        j=np.searchsorted(cs,cs[i]-lump[i]+0.9*tot)
        if j<len(lump): best=min(best,j-i+1)
    osc=float(np.ptp(tr))
    res[mult]=dict(d0=float(d0),E0=float(E0),E_end=float(Elump),kept=float(Elump/E0),width90=int(best),centre_swing=osc)
    print(mult,res[mult],flush=True)
B1=all(r['kept']>=0.2 and r['centre_swing']>0.1 for r in res.values())
B2=all(34<=r['width90']<=46 for r in res.values())
out=dict(runs=res,kink_length=float(l),B1='PASS' if B1 else 'FAIL',B2='PASS' if B2 else 'FAIL')
print(json.dumps({k:v for k,v in out.items() if k!='runs'})); json.dump(out,open('breather.json','w'),indent=1)
