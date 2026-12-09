import numpy as np, json, math
K=20.46; U=1.0; c=math.sqrt(K); w=0.9; Mg=1200; x=np.arange(Mg)*1.0; dt=0.02; Tend=300
q=math.sqrt(1-w*w)
def breather(xx,tt):   # continuum sine-Gordon breather in units: lengths in units of c (x/c), time units
    X=xx/c
    return 4*np.arctan((q/w)*np.sin(w*tt)/np.cosh(q*X))
edge=80; gam=np.zeros(Mg); gam[:edge]=np.linspace(0.3,0,edge); gam[-edge:]=np.linspace(0,0.3,edge)
def run(beta):
    g=1/math.sqrt(1-beta**2); v=beta*c; x0=300.0
    # boosted solution: theta(x,t) = B(g(x-x0-vt), g(t - v(x-x0)/c^2)); set t=0 and finite-difference time derivative
    def th_at(t):
        xp=g*(x-x0-v*t); tp=g*(t-v*(x-x0)/c**2); return breather(xp,tp)
    th=th_at(0.0); p=(th_at(1e-4)-th_at(-1e-4))/2e-4
    def force(th):
        lap=np.zeros(Mg); lap[1:-1]=th[2:]-2*th[1:-1]+th[:-2]; lap[0]=th[1]-th[0]; lap[-1]=th[-2]-th[-1]
        return K*lap-U*np.sin(th)
    f=force(th); ts=[]; cen=[]; sig=[]
    for s in range(int(Tend/dt)):
        p+=0.5*dt*f; p*=np.exp(-gam*dt*0.5); th+=dt*p; f=force(th); p+=0.5*dt*f; p*=np.exp(-gam*dt*0.5)
        if s%5==0:
            d=np.diff(th); e=p**2/2+U*(1-np.cos(th)); e[:-1]+=K/4*d**2; e[1:]+=K/4*d**2
            cx=(e*x).sum()/e.sum(); ts.append((s+1)*dt); cen.append(cx); sig.append(float(np.interp(cx,x,th)))
    ts=np.array(ts); cen=np.array(cen); sig=np.array(sig)
    m=ts>20; vfit=np.polyfit(ts[m],cen[m],1)[0]
    zc=[]
    for i in range(1,len(sig)):
        if ts[i]>20 and sig[i-1]<0<=sig[i]:
            zc.append(ts[i-1]+(ts[i]-ts[i-1])*(-sig[i-1])/(sig[i]-sig[i-1]))
    T=float(np.mean(np.diff(zc))) if len(zc)>2 else None
    return dict(beta=beta,v_meas_over_c=float(vfit/c),T=T,n_periods=len(zc)-1)
rest=run(0.0); T0=rest['T']
res={'rest':rest}
for b in (0.3,0.6):
    r=run(b); gm=1/math.sqrt(1-r['v_meas_over_c']**2); r['gamma_meas']=gm; r['T_ratio']=r['T']/T0; r['dev']=r['T_ratio']/gm-1; res[str(b)]=r
D1=abs(T0/(2*math.pi/w)-1)<=0.02
D2=all(abs(res[str(b)]['dev'])<=0.03 for b in (0.3,0.6))
out=dict(res=res,T_rest_expected=2*math.pi/w,D1='PASS' if D1 else 'FAIL',D2='PASS' if D2 else 'FAIL')
print(json.dumps(out,indent=1)); json.dump(out,open('debroglie.json','w'),indent=1)
