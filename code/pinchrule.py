"""PR1: does a twisted soup strand bead up at the Rayleigh-Plateau spacing? (unit 3-vector, chain couplings)"""
import numpy as np, json, sys
K=20.46; U=1.0; a=1.5; Nx=Ny=32; Nz=128; dt=0.02; gam=0.05
x=np.arange(Nx)-Nx/2+0.5; X,Y=np.meshgrid(x,x,indexing='ij'); Rr=np.hypot(X,Y); PH=np.arctan2(Y,X)
z=np.arange(Nz)
def tube(d,twist=True,seed=1):
    R=d/2; turns=max(1,round(Nz/(2*np.pi*R))) if twist else 0; k=2*np.pi*turns/Nz
    T=np.where(Rr<R,np.pi*(1-Rr/R),0.0)[:,:,None]*np.ones(Nz)
    ang=PH[:,:,None]+k*z[None,None,:]
    n=np.stack([np.sin(T)*np.cos(ang),np.sin(T)*np.sin(ang),np.cos(T)],-1)
    n+=1e-3*np.random.default_rng(seed).standard_normal(n.shape); n/=np.linalg.norm(n,axis=-1,keepdims=True); return n
def nb(n): return sum(np.roll(n,s,ax) for ax in (0,1,2) for s in (1,-1))
def energy_slices(n,Us):
    e=np.zeros(n.shape[:3])
    for ax in (0,1,2): e+=K*(1-np.sum(n*np.roll(n,1,ax),-1))
    e+=Us*(1-n[...,2]); return e.sum((0,1))
def accel(n,v,Us):
    F=K*nb(n); F[...,2]+=Us
    F-=np.sum(F*n,-1,keepdims=True)*n
    return F-np.sum(v*v,-1,keepdims=True)*n
def step(n,v,Us,damp):
    acc=accel(n,v,Us)-damp*v
    vh=v+0.5*dt*acc
    n2=n+dt*vh; n2/=np.linalg.norm(n2,axis=-1,keepdims=True)
    vh-=np.sum(vh*n2,-1,keepdims=True)*n2
    acc2=accel(n2,vh,Us)-damp*vh
    v2=vh+0.5*dt*acc2; v2-=np.sum(v2*n2,-1,keepdims=True)*n2
    return n2,v2
def run(d,twist=True,T=200.0,damp=gam,ramp=2.51,quiet=False):
    n=tube(d,twist); v=np.zeros_like(n); E0=energy_slices(n,U*a*a).sum()
    for s_ in range(int(T/dt)):
        t=s_*dt; Us=U*a*a+(U-U*a*a)*min(1.0,t/ramp) if ramp>0 else U
        n,v=step(n,v,Us,damp)
    es=energy_slices(n,U); return n,es,E0
if __name__=="__main__":
    mode=sys.argv[1]
    if mode=="validate":
        # V1: energy drift without damping, no ramp (short); V2: untwisted tube shrinks
        n=tube(4); v=np.zeros_like(n); Es=[]
        for s_ in range(2000):
            n,v=step(n,v,U,0.0)
            if s_%500==0: Es.append(energy_slices(n,U).sum()+0.5*np.sum(v*v))
        print("V1 total energy every 500 steps (no damping):",[round(float(e),1) for e in Es])
        n2,es2,E02=run(4,twist=False,T=60.0)
        print("V2 untwisted tube: excess energy start %.1f, after t=60 %.1f"%(E02,es2.sum()))
    else:
        out={}
        for d in (3,4,5):
            n,es,E0=run(d); exc=es.sum(); f=np.abs(np.fft.rfft(es-es.mean())); f[:2]=0; m=int(np.argmax(f))
            beads=exc>0.05*E0
            out[d]=dict(E_start=float(E0),E_end=float(exc),beads=bool(beads),mode=m,spacing=float(Nz/m) if m>0 else None,
                        ratio=float(Nz/m/d) if m>0 else None,profile=[float(v) for v in es])
            print(d,'E0 %.1f end %.1f'%(E0,exc),'mode',m,'spacing/d',out[d]['ratio'],'beading' if beads else 'NO BEADING',flush=True)
        ok=all(out[d]['beads'] for d in out)
        if ok:
            inv=np.array([1/3,1/4,1/5]); r=np.array([out[d]['ratio'] for d in (3,4,5)]); p=np.polyfit(inv,r,1); ext=float(np.polyval(p,1.0))
        else: ext=None
        Q1=bool(ok and abs(ext/4.51-1)<=0.05)
        res=dict(runs={str(k):{kk:vv for kk,vv in v.items() if kk!='profile'} for k,v in out.items()},extrapolated=ext,Q1=Q1)
        print(json.dumps(res,indent=1)); json.dump(dict(res,profiles={str(k):v['profile'] for k,v in out.items()}),open('pinchrule.json','w'))
