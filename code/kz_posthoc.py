# NOT pre-registered. The registered count was dominated by thermal vortices (still near T_c). Fix used widely in KZ
# simulations: at the measurement point, cool instantly (T=0.05) for 30 sweeps to remove small thermal loops, then count.
exec(open('kz.py').read().split('res={}')[0])
import sys
res={}
for tq in (64,128,256,512,1024,2048):
    that=tq**(z*nu/(1+z*nu)); vals=[]
    for rep in range(3):
        th=rng.uniform(-np.pi,np.pi,(L,L,L)); T0=1.3*Tc
        for _ in range(200): sweep(th,T0)
        t_c=(T0-Tc)/(Tc/tq); t_meas=t_c+that; t=0
        while t<t_meas:
            sweep(th,max(T0-Tc*t/tq,0.05)); t+=1
        for _ in range(30): sweep(th,0.05)
        vals.append(density(th))
    res[tq]=float(np.mean(vals)); print(tq,res[tq],file=sys.stderr,flush=True)
x=np.log(list(res)); y=np.log(list(res.values())); m,c=np.polyfit(x,y,1)
r2=1-((y-(m*x+c))**2).sum()/((y-y.mean())**2).sum()
out=dict(density=res,kappa=float(-m),R2=float(r2)); print(out); json.dump(out,open('kz_posthoc.json','w'),indent=1)
