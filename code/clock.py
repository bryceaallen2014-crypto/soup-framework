import numpy as np, json
exec(open('onemodel.py').read().split("res={}")[0])
def hessian(th_in,a):
    th=np.concatenate([[0.0],th_in,[4*np.pi]]); d=np.diff(th); kl=(K/a)*np.cos(d)   # second derivative of link terms
    H=np.zeros((M,M))
    for i in range(M):
        H[i,i]=kl[i]+kl[i+1]+U*a*np.cos(th_in[i])
        if i+1<M: H[i,i+1]=H[i+1,i]=-kl[i+1]
    return H
out={}
for a in [1.0,1.1,1.2,1.3,1.4,1.5]:
    al,as_,E,grad=make(0); al[:]=a; as_[:]=a
    xs,_=relax(E,grad,x0.copy()); xs,_=relax(E,grad,xs)
    w2,V=np.linalg.eigh(hessian(xs,a)); wg=np.sqrt(U*a)
    pr=1/(np.sum(V**4,axis=0)*M)              # participation ratio (1 = spread over all grains)
    modes=[(np.sqrt(max(x,0)),p) for x,p in zip(w2,pr)]
    clock=[w for w,p in modes if 0.05*wg<w<wg and p<0.3]
    trans=[w for w,p in modes if w<0.05*wg]
    out[a]=dict(gap=wg,clock=clock[0] if clock else None,n_internal=len(clock),n_trans=len(trans))
    print('a %.1f  gap %.4f  clock %s  (clock/gap %s)  internal modes %d  near-zero %d'%(a,wg,'%.4f'%clock[0] if clock else 'none','%.3f'%(clock[0]/wg) if clock else '-',len(clock),len(trans)))
M1=all(v['clock'] is not None for v in out.values())
cs=[v['clock'] for v in out.values() if v['clock']]; M2=M1 and (max(cs)/min(cs)-1)>0.10
print('M1',M1,'M2',M2); json.dump(dict(out={str(k):v for k,v in out.items()},M=[bool(M1),bool(M2)]),open('clock_results.json','w'))
