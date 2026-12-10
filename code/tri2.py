"""v240 re-run with corrected integration (disclosed bug fix): w is parametrized in the rest frame of u (relative rapidity chi,
angle theta to u's boost direction), so jointly boosted triangles are resolved. Same weights, fields, criteria as tri_predeclared.md."""
import numpy as np, json, time, sys
eps=0.1
def W0(xi): return np.exp(-xi)
def WBD(xi): return np.exp(-xi)*(1-9*xi+8*xi**2-4/3*xi**3)
def grids(nt=20,nc=32,nchi=60):
    gt,wt=np.polynomial.legendre.leggauss(nt); tmax=(24*45/(np.pi*eps))**0.25
    gc,wc=np.polynomial.legendre.leggauss(nc)
    gx,wx=np.polynomial.legendre.leggauss(nchi)
    return (gt+1)/2*tmax, wt*tmax/2, gc, wc, gx, wx
def run(delta,Wf,na=110,nt=20,nc=32,nchi=60,chimax=7.0):
    TAU,WT,gc,wc,gx,wx=grids(nt,nc,nchi)
    chi=(gx+1)/2*chimax; wchi=wx*chimax/2
    amax=np.log(80/(delta*0.05)); a=np.linspace(0,amax,na); wa=np.full(na,a[1]-a[0]); wa[0]/=2; wa[-1]/=2
    A=a[:,None,None]; C=chi[None,:,None]; ct=gc[None,None,:]; st=np.sqrt(1-ct**2)
    SE=SB=0.0
    for i,tu in enumerate(TAU):
        for j,tw in enumerate(TAU):
            # u = tu (cosh a, sinh a, 0, 0) along x; w' in u-rest frame: tw (cosh chi, sinh chi (cos th, sin th, 0))
            w0p=tw*np.cosh(C); wxp=tw*np.sinh(C)*ct; wyp=tw*np.sinh(C)*st
            w0=np.cosh(A)*w0p+np.sinh(A)*wxp; wx_=np.sinh(A)*w0p+np.cosh(A)*wxp; wy=wyp
            u0=tu*np.cosh(A); ux=tu*np.sinh(A)
            udotw=tu*tw*np.cosh(C)
            s2=tu*tu+tw*tw+2*udotw; xi=eps*np.pi/24*s2**2
            pu2=ux**2; pw2=wx_**2+wy**2; pq=ux*wx_
            mE=(u0**2*pw2+w0**2*pu2-2*u0*w0*pq)/3; mB=(pu2*pw2-pq**2)/3
            meas=(tu**3*np.sinh(A)**2)*(tw**3*np.sinh(C)**2)
            base=Wf(xi)*np.exp(-delta*(u0+w0))*meas
            wgt=WT[i]*WT[j]*wa[:,None,None]*wchi[None,:,None]*wc[None,None,:]
            SE+=(base*mE*wgt).sum(); SB+=(base*mB*wgt).sum()
    k=4*np.pi*2*np.pi/8
    return SE*k,SB*k
if __name__=="__main__":
    out={}
    for name,Wf in (("W0",W0),("WBD",WBD)):
        out[name]={}
        for d in (0.04,0.02,0.01):
            t0=time.time(); se,sb=run(d,Wf); out[name][str(d)]=dict(SE=se,SB=sb,ratio=se/sb)
            print(name,d,"%.5e %.5e ratio %.5f"%(se,sb,se/sb),f"{time.time()-t0:.0f}s",flush=True)
    json.dump(out,open("tri2.json","w"),indent=1)
