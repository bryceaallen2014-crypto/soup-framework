import numpy as np, json, math, sys
from scipy.optimize import minimize
from scipy.integrate import quad
M=200; x=np.arange(1,M+1); MP=1.22e19; gs=106.75
pos=np.arange(M+1)+0.5; D=np.abs(pos[:,None]-pos[None,:]); Dm=np.maximum(D,0.5)
def model(KU,grain):
    K=KU; U=1.0; l=math.sqrt(K)
    one=4*np.arctan(np.exp((x-M/2+12)/l))+4*np.arctan(np.exp((x-M/2-12)/l))
    def mk():
        a_link=np.ones(M+1); a_site=np.ones(M+2)
        full=lambda v: np.concatenate([[0.0],v,[4*np.pi]])
        def E(v):
            th=full(v); d=np.diff(th); return ((K/a_link)*(1-np.cos(d))).sum()+(U*a_site*(1-np.cos(th))).sum()
        def grad(v):
            th=full(v); d=np.diff(th); gl=(K/a_link)*np.sin(d); return gl[:-1]-gl[1:]+U*a_site[1:-1]*np.sin(v)
        def parts(v):
            th=full(v); d=np.diff(th); return (K/a_link)*(1-np.cos(d)),U*a_site*(1-np.cos(th)),d
        return a_link,a_site,E,grad,parts,full
    def relax(E,grad,full,x0,fix=None):
        if fix is None:
            r=minimize(E,x0,jac=grad,method='L-BFGS-B',options=dict(maxiter=30000,gtol=1e-10)); return r.x,r.fun
        j,phi=fix; Pk=1e5
        def Ep(v): th=full(v); return E(v)+Pk*(th[j+1]-th[j]-phi)**2
        def gp(v):
            th=full(v); g=grad(v).copy(); dv=2*Pk*(th[j+1]-th[j]-phi)
            if 1<=j+1<=M: g[j]+=dv
            if 1<=j<=M: g[j-1]-=dv
            return g
        r=minimize(Ep,x0,jac=gp,method='L-BFGS-B',options=dict(maxiter=30000,gtol=1e-10)); return r.x,E(r.x)
    a_link,a_site,E,grad,parts,full=mk(); E_nf=relax(E,grad,full,one)[1]
    def solve(gf,mask,need_barrier=True):
        a_link,a_site,E,grad,parts,full=mk(); xs=one.copy()
        for it in range(8):
            xs,E0=relax(E,grad,full,xs); el,es,d=parts(xs); e=el+0.5*(es[:-1]+es[1:])
            Phi=-gf*((e[None,:]/Dm)*mask).sum(1)
            a_link[:]=np.minimum(3.0,1-2*Phi); a_site[:]=np.concatenate([[a_link[0]],0.5*(a_link[:-1]+a_link[1:]),[a_link[-1]]])
        xs,E0=relax(E,grad,full,xs); _,_,d=parts(xs)
        alive=(E0>=0.5*E_nf) and (np.abs(d).max()<np.pi)
        if not need_barrier or not alive: return alive,None
        cand=np.arange(70,130)[np.argsort(-d[70:130])[:8]]; best=1e9
        for j in cand:
            xx=xs.copy(); Emax=-1e9
            for ph in np.linspace(d[j],np.pi,25):
                xx,Ej=relax(E,grad,full,xx,fix=(int(j),ph)); Emax=max(Emax,Ej)
            best=min(best,Emax-E0)
        return alive,best
    gper=0.1995/grain; cl=1.0/grain; full_mask=np.ones_like(D,bool)
    lo,hi=1e-4,1.0
    if not solve(gper*lo,full_mask,False)[0]: return dict(error='no survival at s=1e-4')
    if solve(gper*hi,full_mask,False)[0]: hi=1.0
    for _ in range(14):
        m=math.sqrt(lo*hi)
        if solve(gper*m,full_mask,False)[0]: lo=m
        else: hi=m
    s=lo; Tset=s*2.4e18
    ts=[0,4,8,12,16,24,32,48]; Bt=[]
    for t in ts:
        al,b=solve(gper*s,(D<=cl*t)); Bt.append(b if b is not None else 0.0)
    H=1.66*math.sqrt(gs)*Tset**2/MP; ratio=Tset/H; xi=max(ratio**(0.6717/(1+2*0.6717)),1.0)
    nK=xi**-3/(2*1.2020569/math.pi**2)
    return dict(KU=KU,grain=grain,s_set=s,T_set=Tset,B_t=Bt,ts=ts,nK=nK,H=H)
def eta(r,alpha=1/137.036,attempt=1.0,nK=None):
    Tset=r['T_set']; H=r['H']; t0=1/(2*H); tsP=np.array(r['ts'],float); B=np.array(r['B_t'])
    T=lambda t: Tset*math.sqrt(t0/(t0+t)); Bo=lambda t: float(np.interp(t*MP,tsP,B))
    G=lambda t: attempt*T(t)*math.exp(-Bo(t)*Tset/T(t))
    I=quad(G,0,tsP[-1]/MP,limit=600,points=[v/MP for v in tsP])[0]+quad(G,tsP[-1]/MP,4000*t0,limit=800)[0]
    bias=(alpha/2)/106.75
    return bias*(1-math.exp(-I))*(r['nK'] if nK is None else nK)
rows={}
base=model(20.46,2.0); rows['baseline']=eta(base,nK=2.466); print('base',base['s_set'],base['B_t'],rows['baseline'],flush=True)
for name,KU in (('K/U colour 16.53',16.53),('K/U SU(2) 14.80',14.80),('K/U hypercharge-GUT 7.37',7.37)):
    r=model(KU,2.0); rows[name]=eta(r) if 'error' not in r else None; print(name,r.get('s_set'),r.get('B_t'),rows[name],flush=True)
for name,g in (('grain 1 l_P',1.0),('grain 4 l_P',4.0)):
    r=model(20.46,g); rows[name]=eta(r) if 'error' not in r else None; print(name,r.get('s_set'),r.get('B_t'),rows[name],flush=True)
rows['alpha 1/105.19']=eta(base,alpha=1/105.19,nK=2.466); rows['alpha 1/56.85']=eta(base,alpha=1/56.85,nK=2.466)
rows['attempt x0.3']=eta(base,attempt=0.3,nK=2.466); rows['attempt x3']=eta(base,attempt=3,nK=2.466)
rows['knots/photon 4.105']=eta(base,nK=4.105)
vals=[v for v in rows.values() if v]; obs=6.1e-10
gm=math.exp(np.mean(np.log(vals)))
out=dict(rows={k:(v,(v/obs if v else None)) for k,v in rows.items()},min=min(vals),max=max(vals),geo_mean=gm,
 a='PASS' if min(vals)<=obs<=max(vals) else 'FAIL',b='PASS' if obs/10<=gm<=obs*10 else 'FAIL')
out['S3']='PASS' if out['a']=='PASS' and out['b']=='PASS' else 'FAIL'
print(json.dumps(out,indent=1)); json.dump(out,open('stage3.json','w'),indent=1)
