import numpy as np, json
P_={'I':np.eye(2),'X':np.array([[0,1],[1,0]]),'Z':np.diag([1,-1])}
def op(s):
    m=np.array([[1.0]])
    for ch in s: m=np.kron(m,P_[ch])
    return m
Pr=np.eye(32)
for s in ['XZZXI','IXZZX','XIXZZ','ZXIXZ']: Pr=Pr@(np.eye(32)+op(s))/2
z=np.zeros(32); z[0]=1; C0=Pr@z; C0/=np.linalg.norm(C0); C1=op('XXXXX')@C0; ZL=op('ZZZZZ')
V=np.stack([C0,C1],1)                                   # 32x2 isometry: bulk qubit -> 5 legs
T=V.T.reshape(2,2,2,2,2,2)                              # 6-leg tensor T[b,l1..l5]
M=(np.sqrt(2)*T.transpose(1,0,2,3,4,5)).reshape(4,16).T # child: (parent leg l1, bulk b) -> 4 legs; 16x4
print('child isometry error %.1e'%np.abs(M.conj().T@M-np.eye(4)).max(), ' root isometry error %.1e'%np.abs(V.conj().T@V-np.eye(2)).max())
rng=np.random.default_rng(0)
def haar(n): v=rng.normal(size=2**n)+1j*rng.normal(size=2**n); return v/np.linalg.norm(v)
r1=[];s1=[]
for _ in range(200):
    p=haar(5); a=V.conj().T@p; r1.append(np.vdot(a,a).real); s1.append(abs(a[0])**2)
r2=[];s2=[];zok=[]
Mt=M.conj().T.reshape(2,2,16)                           # (parent leg, bulk) <- 4 legs
for _ in range(40):
    p=haar(20).reshape([16]*5)                          # 5 children x 4 legs each
    x=p
    for i in range(5): x=np.tensordot(Mt,x,axes=([2],[i])) if False else x
    # contract each child block: index i (16) -> (parent leg_i, bulk_i)
    x=np.einsum('abp,pqrst->abqrst',Mt,p); x=np.einsum('cdq,abqrst->abcdrst',Mt,x)
    x=np.einsum('efr,abcdrst->abcdefst',Mt,x); x=np.einsum('ghs,abcdefst->abcdefght',Mt,x); x=np.einsum('ijt,abcdefght->abcdefghij',Mt,x)
    # legs: a,c,e,g,i = parent legs (root's 5 outputs); b,d,f,h,j = child bulk qubits
    x=x.transpose(0,2,4,6,8,1,3,5,7,9).reshape(32,32)   # (root legs) x (child bulks)
    y=V.conj().T@x                                       # (root bulk) x (child bulks)
    r2.append((abs(y)**2).sum()); s2.append((abs(y[0])**2).sum())
    if (abs(y[0])**2).sum()>0:
        st=np.outer(V[:,0],y[0]); zok.append(abs(np.real(np.trace(st.conj().T@ZL@st))/np.real(np.trace(st.conj().T@st))-1))
m1,ms1,m2,ms2=np.mean(r1),np.mean(s1),np.mean(r2),np.mean(s2)
T1=all(abs(m/t-1)<=0.10 for m,t in [(m1,1/16),(ms1,1/32),(m2,2**-14),(ms2,2**-15)]); T2=max(zok)<1e-9
print('depth1 fit %.4f (1/16=%.4f) seeded %.4f (1/32=%.4f)'%(m1,1/16,ms1,1/32))
print('depth2 fit %.3e (2^-14=%.3e) seeded %.3e (2^-15=%.3e)'%(m2,2**-14,ms2,2**-15)); print('max |Z_L - 1| in seeded fits %.1e'%max(zok))
cand={'C-a (25 links)':2.0**-24,'C-b (43 links)':2.0**-42,'C-c (kink 4.52)':2.0**-3.52,'C-d (area bits)':2.0**(-np.pi*25**2/np.log(2))}
tg={'knot-bias 4.4e-6':4.4e-6,'parent-spin 1.1e-9':1.1e-9}
for k,v in cand.items(): print(k,'fraction %.2e'%v,' | factor off: '+', '.join('%s %.1e'%(n,max(v/t,t/v)) for n,t in tg.items()))
F1=any(max(cand['C-a (25 links)']/t,t/cand['C-a (25 links)'])<=10 for t in tg.values())
print('T1',T1,'T2',T2,'F1',F1)
json.dump(dict(m1=m1,ms1=ms1,m2=m2,ms2=ms2,T1=bool(T1),T2=bool(T2),F1=bool(F1),cand=cand),open('fit_results.json','w'))
