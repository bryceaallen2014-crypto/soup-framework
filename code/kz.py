import numpy as np, json, sys, math
rng=np.random.default_rng(41); L=32; Tc=2.2016; nu=0.6717; z=2.0
X=np.indices((L,L,L)).sum(0)%2
def sweep(th,T):
    for par in (0,1):
        nbr=[np.roll(th,s,a) for a in range(3) for s in (1,-1)]
        new=th+rng.uniform(-np.pi,np.pi,th.shape)
        dE=-sum(np.cos(new-n)-np.cos(th-n) for n in nbr)
        acc=(X==par)&(np.log(1-rng.random(th.shape))<-dE/T)
        th[:]=np.where(acc,new,th)
def wrap(x): return (x+np.pi)%(2*np.pi)-np.pi
def density(th):
    cnt=0
    for a,b in ((0,1),(0,2),(1,2)):
        d1=wrap(np.roll(th,-1,a)-th); d2=wrap(np.roll(np.roll(th,-1,a),-1,b)-np.roll(th,-1,a))
        d3=wrap(np.roll(th,-1,b)-np.roll(np.roll(th,-1,a),-1,b)); d4=wrap(th-np.roll(th,-1,b))
        w=np.rint((d1+d2+d3+d4)/(2*np.pi)); cnt+=np.abs(w).sum()
    return cnt/(3*L**3)
res={}
for tq in (64,128,256,512,1024,2048):
    that=tq**(z*nu/(1+z*nu)); vals=[]
    for rep in range(3):
        th=rng.uniform(-np.pi,np.pi,(L,L,L)); T0=1.3*Tc
        for _ in range(200): sweep(th,T0)
        t_c=(T0-Tc)/(Tc/tq); t_meas=t_c+that; t=0
        while t<t_meas:
            T=max(T0-Tc*t/tq,0.05); sweep(th,T); t+=1
        vals.append(density(th))
    res[tq]=dict(t_hat=that,density=float(np.mean(vals)),runs=[float(v) for v in vals])
    print(tq,round(that,1),res[tq]['density'],file=sys.stderr,flush=True)
x=np.log(list(res)); y=np.log([r['density'] for r in res.values()])
m,c=np.polyfit(x,y,1); r2=1-((y-(m*x+c))**2).sum()/((y-y.mean())**2).sum(); kappa=-m
K1='PASS' if 0.43<=kappa<=0.72 and r2>=0.9 else 'FAIL'
# Part 2
Tcu=2.4e18; MP=1.22e19; gs=106.75; H=1.66*math.sqrt(gs)*Tcu**2/MP
ratio=Tcu/H; xi_hat_T=max(ratio**(nu/(1+z*nu)),1.0)
ngam=2*1.2020569/math.pi**2; nK=xi_hat_T**-3/ngam
eps=6.1e-10/nK
out=dict(sim=res,kappa=float(kappa),R2=float(r2),KZ_kappa=2*nu/(1+z*nu),K1=K1,
 universe=dict(tauQ_over_tau0=ratio,xi_hat_T=xi_hat_T,knots_per_photon=nK,bias_needed=eps,
  K2='OVERPRODUCES' if nK>=1e-3 else 'not over'))
print(json.dumps({k:v for k,v in out.items() if k!='sim'},indent=1)); json.dump(out,open('kz.json','w'),indent=1)
