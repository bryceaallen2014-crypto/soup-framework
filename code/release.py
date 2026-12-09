import numpy as np, json
exec(open('onemodel.py').read().split("res={}")[0])
a0=np.sqrt(1.5)
def static(a):
    al,as_,E,grad=make(0); al[:]=a; as_[:]=a; xs,_=relax(E,grad,x0.copy()); xs,E0=relax(E,grad,xs); return xs,E0
xs_str,_=static(a0); xs_eq,Eeq=static(1.0)
al1,as1,E1,grad1=make(0)                        # a = 1 energy/gradient
dE=E1(xs_str)-Eeq
def width(th_in):
    th=np.concatenate([[0.0],th_in,[4*np.pi]]); return int((np.diff(th)>0.05).sum())
W=width(xs_eq); c=np.sqrt(K/U); tlim=2*W/c
print('predicted release energy dE = %.3f ; relaxed width W = %d links ; stretched width %d ; t_form limit %.1f'%(dE,W,width(xs_str),tlim))
damp=np.zeros(M); damp[:30]=0.5; damp[-30:]=0.5
th=xs_str.copy(); v=np.zeros(M); dt=0.02; f=-grad1(th); lost=0.0; tform=None; maxd=0.0
Etot0=E1(th)
for n in range(int(300/dt)):
    v+=0.5*dt*f; th+=dt*v; f=-grad1(th); v+=0.5*dt*f
    lost+=dt*np.sum(damp*v*v); v*=np.exp(-damp*dt)
    full=np.concatenate([[0.0],th,[4*np.pi]]); maxd=max(maxd,np.diff(full).max())
    if tform is None and abs(width(th)-W)<=0.1*W: tform=n*dt
Efinal=E1(th)+0.5*np.sum(v*v)
print('energy lost to sponge %.3f (pred %.3f, ratio %.3f) ; energy check: start %.3f end %.3f + lost %.3f'%(lost,dE,lost/dE,Etot0,Efinal,lost))
print('t_form = %s (limit %.1f) ; max link twist %.3f (pi = 3.142) ; final width %d'%(tform,tlim,maxd,width(th)))
R1=abs(lost/dE-1)<=0.15; R2=tform is not None and tform<=tlim; R3=maxd<np.pi
print('R1',R1,'R2',R2,'R3',R3,'PASS',R1 and R2 and R3)
json.dump(dict(dE=dE,W=W,lost=lost,tform=tform,tlim=tlim,maxd=maxd,R=[bool(R1),bool(R2),bool(R3)]),open('release_results.json','w'))
