import numpy as np, json, sys, itertools
rng=np.random.default_rng(31); L=8; D=4
shape=(L,)*D
def sh(a,mu,s): return np.roll(a,-s,axis=mu)
X=np.indices(shape).sum(0)%2
planes=list(itertools.combinations(range(D),2))
def betamap(beta,gaps):
    B={p:np.full(shape,beta) for p in planes}
    for g in gaps:
        for (m,n) in planes:
            for dm in (0,1):
                for dn in (0,1):
                    b=list(g); b[m]-=dm; b[n]-=dn; B[(m,n)][tuple(np.array(b)%L)]=0.0
    return B
# ---------- quaternion helpers (axis -1)
def qm(a,b):
    w1,x1,y1,z1=np.moveaxis(a,-1,0); w2,x2,y2,z2=np.moveaxis(b,-1,0)
    return np.stack([w1*w2-x1*x2-y1*y2-z1*z2, w1*x2+x1*w2+y1*z2-z1*y2, w1*y2-x1*z2+y1*w2+z1*x2, w1*z2+x1*y2-y1*x2+z1*w2],-1)
def qc(a): return a*np.array([1,-1,-1,-1])
def shq(a,mu,s): return np.roll(a,-s,axis=mu)
def haar(n):
    v=rng.normal(size=n+(4,)); return v/np.linalg.norm(v,axis=-1,keepdims=True)
def su2_sweep(U,B):
    for mu in range(D):
        for par in (0,1):
            A=np.zeros(shape+(4,))
            for nu in range(D):
                if nu==mu: continue
                bp=B[tuple(sorted((mu,nu)))]
                fw=qm(qm(shq(U[nu],mu,1),qc(shq(U[mu],nu,1))),qc(U[nu]))
                bw=qm(qm(qc(shq(shq(U[nu],mu,1),nu,-1)),qc(shq(U[mu],nu,-1))),shq(U[nu],nu,-1))
                A+=bp[...,None]*fw+shq(bp,nu,-1)[...,None]*bw
            k=np.linalg.norm(A,axis=-1); W=A/np.maximum(k,1e-12)[...,None]
            a=k  # beta already inside A via plaquette weights; weight exp((beta)*w) with beta folded in
            x0=np.empty(shape); todo=np.ones(shape,bool); small=a<0.05
            while todo.any():
                n=todo.sum(); aa=np.maximum(a[todo],0.05)
                r1,r2,r3,r4=(1-rng.random(n) for _ in range(4))
                lam2=-(np.log(r1)+np.cos(2*np.pi*r2)**2*np.log(r3))/(2*aa)
                ok=r4**2<=1-lam2
                idx=np.argwhere(todo)[ok]; x0[tuple(idx.T)]=1-2*lam2[ok]; todo[tuple(idx.T)]=False
            v=rng.normal(size=shape+(3,)); v/=np.linalg.norm(v,axis=-1,keepdims=True)
            Xq=np.concatenate([x0[...,None],np.sqrt(np.maximum(1-x0**2,0))[...,None]*v],-1)
            Xq[small]=haar((int(small.sum()),))
            new=qm(Xq,qc(W))
            U[mu]=np.where((X==par)[...,None],new,U[mu])
def u1_sweep(T,B,hits=3,delta=1.2):
    for mu in range(D):
        for par in (0,1):
            for _ in range(hits):
                A=[]
                for nu in range(D):
                    if nu==mu: continue
                    bp=B[tuple(sorted((mu,nu)))]
                    af=sh(T[nu],mu,1)-sh(T[mu],nu,1)-T[nu]
                    ab=sh(T[nu],nu,-1)-sh(sh(T[nu],mu,1),nu,-1)-sh(T[mu],nu,-1)
                    A.append((bp,af)); A.append((sh(bp,nu,-1),ab))
                old=T[mu]; new=old+rng.uniform(-delta,delta,shape)
                dS=sum(b*(np.cos(new+a)-np.cos(old+a)) for b,a in A)   # minus action change
                acc=(np.log(1-rng.random(shape))<dS)&(X==par)
                T[mu]=np.where(acc,new,old)
def loops_su2(U):
    W=np.zeros((3,3)); n=0
    for mu in range(D):
        for nu in range(D):
            if nu==mu: continue
            line={}
            for R in (1,2):
                l=U[mu]
                for i in range(1,R): l=qm(l,shq(U[mu],mu,i))
                line[(mu,R)]=l
                l=U[nu]
                for i in range(1,R): l=qm(l,shq(U[nu],nu,i))
                line[(nu,R)]=l
            for R in (1,2):
                for T in (1,2):
                    a=line[(mu,R)]; b=shq(line[(nu,T)],mu,R); c=shq(line[(mu,R)],nu,T); d=line[(nu,T)]
                    W[R,T]+=qm(qm(a,b),qc(qm(d,c)))[...,0].mean()
            n+=1
    return W/n
def loops_u1(T):
    W=np.zeros((3,3)); n=0
    for mu in range(D):
        for nu in range(D):
            if nu==mu: continue
            for R in (1,2):
                lr=sum(sh(T[mu],mu,i) for i in range(R))
                for Tt in (1,2):
                    lt=sum(sh(T[nu],nu,j) for j in range(Tt))
                    W[R,Tt]+=np.cos(lr+sh(lt,mu,R)-sh(lr,nu,Tt)-lt).mean()
            n+=1
    return W/n
def chi(W):
    v=W[2,2]*W[1,1]/(W[2,1]*W[1,2]); return float(-np.log(v)) if v>0 else None
def run(kind,beta,gaps,therm=150,meas=150):
    B=betamap(beta,gaps)
    if kind=='su2':
        U=haar((D,)+shape); step=lambda:su2_sweep(U,B); meas_f=lambda:loops_su2(U)
    else:
        T=rng.uniform(-np.pi,np.pi,(D,)+shape); step=lambda:u1_sweep(T,B); meas_f=lambda:loops_u1(T)
    for _ in range(therm): step()
    acc=np.zeros((3,3)); k=0
    for t in range(meas):
        step()
        if t%3==0: acc+=meas_f(); k+=1
    W=acc/k; return chi(W),float(W[1,1])
res={}
for f in (0,0.02,0.05,0.10):
    g=np.random.default_rng(77).random(shape)<f; gaps=[tuple(x) for x in np.argwhere(g)]
    cs,ps=run('su2',2.3,gaps); cu,pu=run('u1',1.1,gaps)
    res[f]=dict(n_gaps=len(gaps),su2_chi=cs,su2_plaq=ps,u1_chi=cu,u1_plaq=pu); print(f,res[f],file=sys.stderr)
ok=lambda v:v is not None
N1=ok(res[0]['su2_chi']) and res[0]['su2_chi']>=0.05 and ok(res[0]['u1_chi']) and res[0]['u1_chi']<=0.01
N2=ok(res[0.02]['u1_chi']) and res[0.02]['u1_chi']<=0.01
N3=all(ok(r['su2_chi']) and r['su2_chi']>=0.05 for r in res.values())
win=[f for f,r in res.items() if ok(r['su2_chi']) and r['su2_chi']>=0.05 and ok(r['u1_chi']) and r['u1_chi']<=0.01]
out=dict(scan=res,N1='PASS' if N1 else 'FAIL',N2='PASS' if N2 else 'FAIL',N3='PASS' if N3 else 'FAIL',window=win)
print(json.dumps(out,indent=1)); json.dump(out,open('kind.json','w'),indent=1)
