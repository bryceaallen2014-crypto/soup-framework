import numpy as np, json, sys
from qwalk2 import levels
NSTEP=int(sys.argv[1]) if len(sys.argv)>1 else 1000
N=80; B=40; th=0.15; wb=0.02; m=0.3112
E,vec,X,Y=levels(N,th,wb,m,k=14); sel=np.where(E>2*th-0.5*wb)[0]
psi=(vec[:,sel[0]]/np.linalg.norm(vec[:,sel[0]])+vec[:,sel[2]]/np.linalg.norm(vec[:,sel[2]])).reshape(N,N,2); psi/=np.sqrt((np.abs(psi)**2).sum())
C=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]]); H=np.array([[1,1],[1,-1]])/np.sqrt(2)
Ph=np.exp(-1j*0.5*m*wb**2*(X**2+Y**2)); rng=np.random.default_rng(7); K=20000
def brho(p): return (np.abs(p)**2).sum(2).reshape(B,2,B,2).sum((1,3))
def flows(p,axis):
    """block flows for a shift along axis: returns F[move] arrays (B,B) for move in (-1,0,+1)."""
    a0=np.abs(p[:,:,0])**2; a1=np.abs(p[:,:,1])**2; idx=np.arange(N); par=idx%2   # parity along axis
    F={-1:np.zeros((B,B)),0:np.zeros((B,B)),1:np.zeros((B,B))}
    if axis==0: pe=par[:,None]*np.ones((1,N))
    else: pe=np.ones((N,1))*par[None,:]
    # comp0 moves +1: crosses block if site parity==1; comp1 moves -1: crosses if parity==0
    up=np.where(pe==1,a0,0); st=np.where(pe==0,a0,0)+np.where(pe==1,a1,0); dn=np.where(pe==0,a1,0)
    blk=lambda f: f.reshape(B,2,B,2).sum((1,3))
    F[1]=blk(up); F[0]=blk(st); F[-1]=blk(dn); return F
def hop(kn,p,axis):
    F=flows(p,axis); tot=F[-1]+F[0]+F[1]; i,j=kn[:,0],kn[:,1]; t=np.maximum(tot[i,j],1e-300)
    pu=F[1][i,j]/t; pd=F[-1][i,j]/t; u=rng.random(len(kn)); d=np.where(u<pu,1,np.where(u<pu+pd,-1,0))
    kn=kn.copy(); kn[:,axis]=(kn[:,axis]+d)%B; return kn
def step(p,kns):
    p=p@C.T; kns=[hop(k,p,0) for k in kns]; p=np.stack([np.roll(p[:,:,0],1,0),np.roll(p[:,:,1],-1,0)],2)
    p=p@C.T; p=p@H.T; kns=[hop(k,p,1) for k in kns]; p=np.stack([np.roll(p[:,:,0],1,1),np.roll(p[:,:,1],-1,1)],2); p=p@H.T
    return p*Ph[:,:,None],kns
def coarse(a): return a.reshape(10,4,10,4).sum((1,3))
def tv(kn,r):
    h=np.zeros((B,B)); np.add.at(h,(kn[:,0],kn[:,1]),1); return 0.5*np.abs(coarse(h)/len(kn)-coarse(r)/r.sum()).sum()
bc=np.arange(B)*2+0.5-N/2+0.5   # block centre coordinate
def r2k(kn): return float((bc[kn[:,0]]**2+bc[kn[:,1]]**2).mean())
def r2l(r): BX,BY=np.meshgrid(bc,bc,indexing='ij'); return float((r*(BX**2+BY**2)).sum()/r.sum())
r0=brho(psi); i=rng.choice(B*B,size=K,p=(r0/r0.sum()).ravel()); A=np.stack([i//B,i%B],1)
cb=B//2; Bk=np.stack([rng.integers(cb+3,cb+8,K),rng.integers(cb+3,cb+8,K)],1)
tvA=[];tvB=[];p=psi;kns=[A,Bk]
for n in range(NSTEP+1):
    if n%50==0: r=brho(p); tvA.append(tv(kns[0],r)); tvB.append(tv(kns[1],r))
    if n<NSTEP: p,kns=step(p,kns)
r=brho(p); L=r2l(r); kA=r2k(kns[0]); kB=r2k(kns[1])
R1=max(tvA)<=0.05; R2=tvB[-1]<=0.05 and abs(kB/L-1)<=0.05; R3=tvB[0]>=0.5
print('steps',NSTEP,'TV eq max %.4f | wrong-start TV: 0:%.3f 200:%.3f 500:%.3f end:%.4f'%(max(tvA),tvB[0],tvB[4],tvB[min(10,len(tvB)-1)],tvB[-1]))
print('<r^2> layer %.1f  eq-knots %.1f  wrong-start knots %.1f'%(L,kA,kB)); print('R1',R1,'R2',R2,'R3',R3,'PASS',R1 and R2 and R3)
json.dump(dict(tvA=tvA,tvB=tvB,L=L,kA=kA,kB=kB,R=[bool(R1),bool(R2),bool(R3)]),open(f'block_results_{NSTEP}.json','w'))
