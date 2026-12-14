"""SEA-T9 lens (pre-registered in sea/lens_predeclared.md)."""
import numpy as np
rng=np.random.default_rng(5); N=20000
def draw(c,lo,hi):
    z=rng.standard_normal(N); return np.clip(np.where(z<0,c+z*lo,c+z*hi),1e-6,None)
S1=dict(u=(2.16,.26,.49),d=(4.70,.17,.48),s=(93.5,.8,.8),c=(1273,4.6,4.6),b=(4183,7,7),t=(172570,290,290))
S2c=dict(u=1.27,d=2.90,s=55,c=619,b=2860,t=171700)
S2={k:(S2c[k],S1[k][1]/S1[k][0]*S2c[k],S1[k][2]/S1[k][0]*S2c[k]) for k in S1}
def Q(r): return (r**2).sum(0)/(r.sum(0))**2
def true_amp(m,law,k,mtop):
    s=np.sqrt(m)
    if law=="P": g=m**k
    elif law=="L+": g=1+k*m/mtop
    else: g=1+k*1.0/m
    return s/g
def solve(m,law,mtop,lo,hi,G=600):
    # grid scan for every sign change of Q_true - 2/3, refine by bisection; return the root with the smallest |k| (weakest lens)
    ks=np.linspace(lo,hi,G) if law=="P" else np.concatenate([[0],np.logspace(-4,np.log10(hi),G-1)])
    F=np.stack([Q(true_amp(m,law,k,mtop))-2/3 for k in ks])          # G x N
    out=np.full(m.shape[1],np.nan); best=np.full(m.shape[1],np.inf); nroots=np.zeros(m.shape[1],int)
    for i in range(G-1):
        sc=F[i]*F[i+1]<0
        if not sc.any(): continue
        nroots+=sc
        a=np.full(m.shape[1],ks[i]); b=np.full(m.shape[1],ks[i+1]); fa=F[i].copy()
        for _ in range(50):
            c=(a+b)/2; fc=Q(true_amp(m,law,c[None,:],mtop))-2/3
            left=fa*fc<=0; b=np.where(left,c,b); a=np.where(left,a,c); fa=np.where(left,fa,fc)
        r=(a+b)/2; take=sc&(np.abs(r)<best); out=np.where(take,r,out); best=np.where(take,np.abs(r),best)
    return out,nroots
ranges={"P":(-1.0,1.0),"L+":(0.0,1e4),"L-":(0.0,1e4)}
for name,S in (("S1 quoted",S1),("S2 at 91 GeV",S2)):
    m={k:draw(*v) for k,v in S.items()}
    up=np.stack([m['u'],m['c'],m['t']]); dn=np.stack([m['d'],m['s'],m['b']]); mtop=m['t'][None,:]
    print("==",name)
    for law,(lo,hi) in ranges.items():
        (ku,nu),(kd,nd)=solve(up,law,mtop,lo,hi),solve(dn,law,mtop,lo,hi)
        fu,fd=np.isnan(ku).mean(),np.isnan(kd).mean()
        if fu>0.5 or fd>0.5:
            print(f"  {law}: no solution (up {100*fu:.0f}% / down {100*fd:.0f}% of draws have none) -> FAIL"); continue
        D=ku-kd; D=D[~np.isnan(D)]
        lo95,hi95=np.percentile(D,[2.5,97.5]); med_u,med_d=np.nanmedian(ku),np.nanmedian(kd)
        verdict="PASS" if lo95<=0<=hi95 else "FAIL"
        width=(hi95-lo95)/max(abs(med_u),1e-12)
        print(f"  {law}: k_up {med_u:.4g}, k_down {med_d:.4g}; D 95% [{lo95:.4g}, {hi95:.4g}] -> {verdict}  (roots per draw: up {np.median(nu):.0f}, down {np.median(nd):.0f}; interval width / k_up = {width:.2f})")
