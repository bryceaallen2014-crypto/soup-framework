import numpy as np, json, sys
rng=np.random.default_rng(21)
re=np.array([1.0,-0.5,-0.5])
def sh(a,mu,s): return np.roll(a,-s,axis=mu)
planes=[(0,1),(0,2),(1,2)]
def setup(L,beta,gaps=()):
    X=np.indices((L,L,L)).sum(0)%2
    B={p:np.full((L,L,L),beta) for p in planes}
    for g in gaps:
        for (m,n) in planes:
            for dm in (0,1):
                for dn in (0,1):
                    base=[g[0],g[1],g[2]]; base[m]-=dm; base[n]-=dn
                    B[(m,n)][tuple(np.array(base)%L)]=0.0
    return X,B
def sweep(U,X,B):
    for mu in range(3):
        for par in (0,1):
            w=np.zeros((3,)+U[mu].shape)
            for nu in range(3):
                if nu==mu: continue
                bp=B[tuple(sorted((mu,nu)))]
                af=sh(U[nu],mu,1)-sh(U[mu],nu,1)-U[nu]
                ab=sh(U[nu],nu,-1)-sh(sh(U[nu],mu,1),nu,-1)-sh(U[mu],nu,-1)
                bf=bp; bb=sh(bp,nu,-1)
                for k in range(3): w[k]+=bf*re[(k+af)%3]+bb*re[(k+ab)%3]
            p=np.exp(w-w.max(0)); p/=p.sum(0); r=rng.random(U[mu].shape)
            new=(r>p[0]).astype(int)+(r>p[0]+p[1]).astype(int)
            U[mu]=np.where(X==par,new,U[mu])
def plaqmap(U):
    return {(m,n):re[(U[m]+sh(U[n],m,1)-sh(U[m],n,1)-U[n])%3] for (m,n) in planes}
def run(L,beta,gaps=(),start='hot',therm=300,meas=300):
    X,B=setup(L,beta,gaps)
    U=rng.integers(0,3,(3,L,L,L)) if start=='hot' else np.zeros((3,L,L,L),int)
    for _ in range(therm): sweep(U,X,B)
    acc={p:np.zeros((L,L,L)) for p in planes}
    for _ in range(meas):
        sweep(U,X,B); pm=plaqmap(U)
        for p in planes: acc[p]+=pm[p]
    acc={p:v/meas for p,v in acc.items()}
    return U,B,acc
def mean_plaq(acc,B):
    v=[];
    for p in planes: v.append(acc[p][B[p]>0])
    return float(np.concatenate(v).mean())
# Step 0: hysteresis
hyst={}
for b in np.round(np.arange(1.0,1.501,0.05),2):
    _,B,a=run(12,b,start='hot',therm=200,meas=100); ph=mean_plaq(a,B)
    _,B,a=run(12,b,start='cold',therm=200,meas=100); pc=mean_plaq(a,B)
    hyst[float(b)]=(ph,pc); print('hyst',b,round(ph,3),round(pc,3),file=sys.stderr)
bs=sorted(hyst); gapw=[b for b in bs if abs(hyst[b][1]-hyst[b][0])>0.05]
if gapw: bc=round((min(gapw)+max(gapw))/2,3)
else:
    avg=[(hyst[b][0]+hyst[b][1])/2 for b in bs]; j=int(np.argmax(np.diff(avg))); bc=round((bs[j]+bs[j+1])/2,3)
print('beta_c',bc,file=sys.stderr)
L=16
_,B,a=run(L,bc-0.05,start='hot'); P_lock=mean_plaq(a,B)
_,B,a=run(L,bc+0.05,start='cold'); P_free=mean_plaq(a,B)
m=(P_lock+P_free)/2
# sigma at bc-0.05
def creutz(beta):
    U,B,_=run(12,beta,start='hot',therm=300,meas=1)
    X,B=setup(12,beta); acc=np.zeros((4,4)); k=0
    for t in range(300):
        sweep(U,X,B)
        if t%3: continue
        for mu in range(3):
            for nu in range(3):
                if nu==mu: continue
                for R in range(1,4):
                    lr=sum(sh(U[mu],mu,i) for i in range(R))
                    for T in range(1,4):
                        lt=sum(sh(U[nu],nu,j) for j in range(T))
                        acc[R,T]+=re[(lr+sh(lt,mu,R)-sh(lr,nu,T)-lt)%3].mean()
        k+=6
    W=acc/k; v=W[2,2]*W[1,1]/(W[2,1]*W[1,2]); return float(-np.log(v)) if v>0 else None
sigma=creutz(bc-0.05)
c0=np.array([L//2,L//2,L//2])
def profile(acc,B,cent):
    idx=np.indices((L,L,L)).reshape(3,-1).T
    rs=[];vals=[]
    for (mm,nn) in planes:
        off=np.zeros(3); off[mm]=0.5; off[nn]=0.5
        d=((idx+off-cent+L/2)%L)-L/2; r=np.linalg.norm(d,axis=1)
        keep=B[(mm,nn)].reshape(-1)>0
        rs.append(r[keep]); vals.append(acc[(mm,nn)].reshape(-1)[keep])
    rs=np.concatenate(rs); vals=np.concatenate(vals)
    shells=np.arange(0,8.01,0.5); prof=[]
    for lo in shells:
        s=(rs>=lo)&(rs<lo+0.5)
        if s.sum(): prof.append((float(lo+0.25),float(vals[s].mean()),int(s.sum())))
    return prof
def radius(prof):
    below=[r for r,v,n in prof if v<m]; return max(below) if below else 0.0
cases={'none':[],'one':[tuple(c0)],'three':[tuple(c0),tuple(c0+[2,0,0]),tuple(c0+[1,2,0])]}
res={}
for name,g in cases.items():
    _,B,a=run(L,bc+0.05,gaps=g,start='cold',therm=300,meas=300)
    cent=np.mean(np.array(g),0) if g else c0.astype(float)
    pr=profile(a,B,cent); R=radius(pr) if g else 0.0
    res[name]=dict(profile=pr,R=R); print(name,R,[(round(r,2),round(v,3)) for r,v,n in pr[:8]],file=sys.stderr)
R3=res['three']['R']; R1=res['one']['R']
out=dict(hysteresis=hyst,beta_c=bc,P_lock=P_lock,P_free=P_free,midpoint=m,sigma=sigma,cases=res,
 T1='PASS' if R3>=2.0 else 'FAIL',T2='PASS' if R3>R1 else 'FAIL')
if R3>=2.0 and sigma: out['R_sqrt_sigma']=R3*sigma**0.5; out['T3']='PASS' if abs(R3*sigma**0.5/1.87-1)<=0.2 else 'FAIL'
else: out['T3']='NOT SCORED (T1 failed)'
print(json.dumps({k:v for k,v in out.items() if k not in('cases','hysteresis')},indent=1)); json.dump(out,open('bubble.json','w'),indent=1)
