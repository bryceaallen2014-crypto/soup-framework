"""v240 (see tri_predeclared.md): exact Poisson average of a causal-triangle holonomy action for constant E or B."""
import numpy as np, json, time
eps=0.1
def W0(xi): return np.exp(-xi)
def WBD(xi): return np.exp(-xi)*(1-9*xi+8*xi**2-4/3*xi**3)
gt,wt=np.polynomial.legendre.leggauss(20); tmax=(24*45/(np.pi*eps))**0.25
TAU=(gt+1)/2*tmax; WT=wt*tmax/2
gc,wc=np.polynomial.legendre.leggauss(32)
def run(delta,Wf,na=110):
    amax=np.log(80/(delta*0.05))           # rapidity range: damping kills beyond
    a=np.linspace(0,amax,na); da=a[1]-a[0]; wa=np.full(na,da); wa[0]=wa[-1]=da/2
    ch,sh=np.cosh(a),np.sinh(a)
    SE=SB=0.0
    for i,tu in enumerate(TAU):
        for j,tw in enumerate(TAU):
            u0=tu*ch[:,None,None]; pu=tu*sh[:,None,None]
            w0=tw*ch[None,:,None]; pw=tw*sh[None,:,None]; c=gc[None,None,:]
            udotw=u0*w0-pu*pw*c                       # Minkowski u.w
            s2=tu*tu+tw*tw+2*udotw                    # (u+w)^2
            xi=eps*np.pi/24*s2**2
            base=Wf(xi)*np.exp(-delta*(u0+w0))*(tu**3*sh[:,None,None]**2)*(tw**3*sh[None,:,None]**2)
            pq=pu*pw*c
            mE=(u0**2*pw**2+w0**2*pu**2-2*u0*w0*pq)/3      # rotation average of (u0 w_z - w0 u_z)^2
            mB=(pu**2*pw**2-pq**2)/3                          # rotation average of (u x w)_z^2
            wgt=WT[i]*WT[j]*wa[:,None,None]*wa[None,:,None]*wc[None,None,:]
            SE+=(base*mE*wgt).sum(); SB+=(base*mB*wgt).sum()
    k=8*np.pi**2/8          # 4pi*2pi angular factor, (1/2)(1/2)^2 for Phi^2/2 with unit field
    return SE*k,SB*k
out={}
for name,Wf in (("W0",W0),("WBD",WBD)):
    out[name]={}
    for d in (0.04,0.02,0.01):
        t0=time.time(); se,sb=run(d,Wf); out[name][str(d)]=dict(SE=se,SB=sb,ratio=se/sb)
        print(name,d,se,sb,se/sb,f"{time.time()-t0:.0f}s",flush=True)
json.dump(out,open("tri.json","w"),indent=1)
