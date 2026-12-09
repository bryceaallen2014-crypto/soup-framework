import numpy as np, json
from qwalk2 import levels
N=80; th=0.15; wb=0.02; m=0.3112
E,vec,X,Y=levels(N,th,wb,m,k=14); sel=np.where(E>2*th-0.5*wb)[0]
psi=(vec[:,sel[0]]/np.linalg.norm(vec[:,sel[0]])+vec[:,sel[2]]/np.linalg.norm(vec[:,sel[2]])).reshape(N,N,2); psi/=np.sqrt((np.abs(psi)**2).sum())
C=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]]); H=np.array([[1,1],[1,-1]])/np.sqrt(2)
V=0.5*m*wb**2*(X**2+Y**2); Ph=np.exp(-1j*V)
rng=np.random.default_rng(7); K=20000
def rho(p): return (np.abs(p)**2).sum(2)
def sample(r,n): i=rng.choice(N*N,size=n,p=(r/r.sum()).ravel()); return np.stack([i//N,i%N],1)
def coarse(a): return a.reshape(10,8,10,8).sum((1,3))
def tv(kn,r):
    h=np.zeros((N,N)); np.add.at(h,(kn[:,0],kn[:,1]),1); return 0.5*np.abs(coarse(h)/len(kn)-coarse(r)/r.sum()).sum()
def hop(kn,p,axis):
    r=rho(p)[kn[:,0],kn[:,1]]; pp=np.abs(p[kn[:,0],kn[:,1],0])**2/np.maximum(r,1e-300)
    d=np.where(rng.random(len(kn))<pp,1,-1); kn=kn.copy(); kn[:,axis]=(kn[:,axis]+d)%N; return kn
def step(p,kns):
    p=p@C.T; kns=[hop(k,p,0) for k in kns]
    p=np.stack([np.roll(p[:,:,0],1,0),np.roll(p[:,:,1],-1,0)],2)
    p=p@C.T; p=p@H.T; kns=[hop(k,p,1) for k in kns]
    p=np.stack([np.roll(p[:,:,0],1,1),np.roll(p[:,:,1],-1,1)],2); p=p@H.T
    return p*Ph[:,:,None],kns
c=N//2
A=sample(rho(psi),K)
B=np.stack([rng.integers(c+5,c+15,K),rng.integers(c+5,c+15,K)],1)
tvA=[];tvB=[];p=psi; kns=[A,B]
for n in range(4001):
    if n%50==0: tvA.append(tv(kns[0],rho(p))); tvB.append(tv(kns[1],rho(p)))
    if n<4000: p,kns=step(p,kns)
r=rho(p); xx=X; yy=Y
r2_layer=float((r*(xx**2+yy**2)).sum()/r.sum()); kb=kns[1]; r2_knots=float((((kb[:,0]-c+0.5)**2+(kb[:,1]-c+0.5)**2)).mean())
R1=max(tvA)<=0.05; R2=tvB[-1]<=0.05 and abs(r2_knots/r2_layer-1)<=0.05; R3=tvB[0]>=0.5
print('norm drift',abs((np.abs(p)**2).sum()-1))
print('TV equilibrium start (max over time):',round(max(tvA),4))
print('TV wrong start: step0 %.3f, step200 %.3f, step500 %.3f, step1000 %.4f'%(tvB[0],tvB[4],tvB[10],tvB[-1]))
print('<r^2> layer %.1f knots %.1f'%(r2_layer,r2_knots)); print('R1',R1,'R2',R2,'R3',R3,'PASS',R1 and R2 and R3)
json.dump(dict(tvA=tvA,tvB=tvB,r2_layer=r2_layer,r2_knots=r2_knots,R=[bool(R1),bool(R2),bool(R3)]),open('readout_b_long.json','w'))
ka=kns[0]; print('equilibrium-start knots <r^2> %.1f'%float((((ka[:,0]-c+0.5)**2+(ka[:,1]-c+0.5)**2)).mean()))
for name,kk in [('wrong-start',kns[1]),('eq-start',kns[0])]:
    cls=[np.mean((kk[:,0]%2==a)&(kk[:,1]%2==b)) for a in (0,1) for b in (0,1)]; print(name,'knots by parity class',np.round(cls,3))
w=[r[a::2,b::2].sum()/r.sum() for a in (0,1) for b in (0,1)]; print('layer weight by parity class',np.round(w,3))
