import numpy as np
from scipy.integrate import cumulative_trapezoid as ctz
rng=np.random.default_rng(46)
Om,h,Or=0.31,0.677,9.1e-5; OL=1-Om-Or
a=np.logspace(-4,0,4000); z=1/a-1
H=lambda a,ol:np.sqrt(Om/a**3+Or/a**4+ol)
t=ctz(1/(a*H(a,OL)),a,initial=0)+ (a[0]**2/(2*np.sqrt(Or)))   # LCDM clock (units 1/H0)
zs=np.logspace(np.log10(9),np.log10(1091),3000)-1   # for D_M integral, build on fine grid
def run(onset,N=20000):
    if onset: m=z<=8.6; t0=t[m][0]
    else: m=np.ones_like(z,bool); t0=0.0
    aa,tt=a[m],t[m]-t0; V=tt**4; dV=np.diff(V,prepend=0)
    S=np.cumsum(np.sqrt(np.maximum(dV,0))[None,:]*rng.standard_normal((N,len(V))),axis=1)
    rho=S/np.maximum(V,1e-300); rho[:,V<=0]=0
    rho*= OL/np.sqrt(np.mean(rho[:,-1]**2))          # RMS today = observed (in units of critical density today)
    keep=(rho[:,-1]>=0.65)&(rho[:,-1]<=0.73); rho=rho[keep]
    zz=1/aa-1; R=rho/rho[:,-1:]
    ok=np.ones(len(rho),bool)
    for zt,lo,hi in [(0.5,0.76,1.48),(1,0.68,1.36),(2,0.43,1.06)]:
        i=np.argmin(abs(zz-zt)); ok&=(R[:,i]>=lo)&(R[:,i]<=hi)
    # D_M to z*=1090: integrate dz/H over full range (rho_L=0 outside the onset window)
    full=np.zeros((len(rho),len(a))); full[:,m]=rho
    Hh=np.sqrt(Om/a**3+Or/a**4+full)
    DM=np.trapezoid(1/(a**2*Hh),a,axis=1)   # integral da/(a^2 H) from a* ~ 1e-3 .. 1 (approx: from 1e-4)
    DML=np.trapezoid(1/(a**2*H(a,OL)),a)
    okc=np.abs(DM/DML-1)<=0.01
    return keep.sum(),ok.sum(),(ok&okc).sum(),okc.sum()
for name,on in [('S46 onset z=8.6',True),('baseline (no onset)',False)]:
    n,o1,o2,oc=run(on); print(f'{name}: conditioned {n}; pass DESI band {o1} ({100*o1/n:.2f}%); pass CMB dist {oc} ({100*oc/n:.2f}%); pass both {o2} ({100*o2/n:.2f}%)')
# diagnostics
def diag(onset,N=20000):
    m=z<=8.6 if onset else np.ones_like(z,bool); t0=t[m][0] if onset else 0.0
    aa,tt=a[m],t[m]-t0; V=tt**4; dV=np.diff(V,prepend=0)
    S=np.cumsum(np.sqrt(np.maximum(dV,0))[None,:]*rng.standard_normal((N,len(V))),axis=1)
    rho=S/np.maximum(V,1e-300); rho*=OL/np.sqrt(np.mean(rho[:,-1]**2))
    keep=(rho[:,-1]>=0.65)&(rho[:,-1]<=0.73); R=rho[keep]/rho[keep][:,-1:]; zz=1/aa-1
    for zt in (0.5,1,2):
        i=np.argmin(abs(zz-zt)); q=np.percentile(R[:,i],[16,50,84]); print(f'  z={zt}: R 16/50/84% = {q.round(2)}')
for on in (True,False): print('onset' if on else 'baseline'); diag(on)
