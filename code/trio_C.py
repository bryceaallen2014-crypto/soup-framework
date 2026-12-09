import numpy as np, json, sys
rng=np.random.default_rng(5); L=12
re=np.array([1.0,-0.5,-0.5])
def sh(a,mu,s): return np.roll(a,-s,axis=mu)   # value at x+s*mu
X=np.indices((L,L,L)).sum(0)%2
def sweep(U,beta):
    for mu in range(3):
        for par in (0,1):
            m=(X==par)
            A=[]
            for nu in range(3):
                if nu==mu: continue
                af=sh(U[nu],mu,1)-sh(U[mu],nu,1)-U[nu]
                ab=sh(U[nu],nu,-1)-sh(sh(U[nu],mu,1),nu,-1)-sh(U[mu],nu,-1)
                A+= [af,ab]
            w=np.zeros((3,)+U[mu].shape)
            for k in range(3):
                for a in A: w[k]+=re[(k+a)%3]
            p=np.exp(beta*(w-w.max(0)))
            p/=p.sum(0); r=rng.random(U[mu].shape)
            new=(r>p[0]).astype(int)+(r>p[0]+p[1]).astype(int)
            U[mu]=np.where(m,new,U[mu])
def wilson(U,Rm=4,Tm=4):
    W=np.zeros((Rm+1,Tm+1)); n=0
    for mu in range(3):
        for nu in range(3):
            if nu==mu: continue
            # line sums
            for R in range(1,Rm+1):
                lr=sum(sh(U[mu],mu,i) for i in range(R))
                for T in range(1,Tm+1):
                    lt=sum(sh(U[nu],nu,j) for j in range(T))
                    e=lr+sh(lt,mu,R)-sh(lr,nu,T)-lt
                    W[R,T]+=re[e%3].mean()
            n+=1
    return W/n
out={}
for beta in (0.3,0.5,0.7,1.0,1.5):
    U=rng.integers(0,3,(3,L,L,L))
    for _ in range(300): sweep(U,beta)
    acc=np.zeros((5,5)); k=0
    for t in range(300):
        sweep(U,beta)
        if t%3==0: acc+=wilson(U); k+=1
    W=acc/k
    def chi(R,T):
        v=W[R,T]*W[R-1,T-1]/(W[R,T-1]*W[R-1,T])
        return float(-np.log(v)) if v>0 else None
    out[beta]=dict(W=W[1:,1:].tolist(),chi22=chi(2,2),chi33=chi(3,3),plaq=float(W[1,1]))
    print(beta,out[beta]['plaq'],out[beta]['chi22'],out[beta]['chi33'],file=sys.stderr)
c33=[v['chi33'] for v in out.values() if v['chi33'] is not None]
res=dict(scan=out,C1='PASS' if any(c>=0.05 for c in c33) else 'FAIL',C2='PASS' if any(c<=0.01 for c in c33) else 'FAIL')
print(json.dumps({k:v for k,v in res.items() if k!='scan'})); json.dump(res,open('trio_C.json','w'),indent=1)
