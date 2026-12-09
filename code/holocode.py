import numpy as np, itertools, json
I=np.eye(2); X=np.array([[0,1],[1,0]]); Z=np.diag([1,-1]); P={'I':I,'X':X,'Z':Z}
def op(s): 
    m=np.array([[1.0]])
    for ch in s: m=np.kron(m,P[ch])
    return m
stabs=['XZZXI','IXZZX','XIXZZ','ZXIXZ']
Pr=np.eye(32)
for s in stabs: Pr=Pr@(np.eye(32)+op(s))/2
z=np.zeros(32); z[0]=1; L0=Pr@z; L0/=np.linalg.norm(L0)
XL=op('XXXXX'); ZL=op('ZZZZZ'); L1=XL@L0
assert abs(L0@ZL@L0-1)<1e-9 and abs(L1@ZL@L1+1)<1e-9
bell=(np.kron(L0,L0)+np.kron(L1,L1))/np.sqrt(2)
A=lambda t: np.cos(t)*ZL+np.sin(t)*XL
E=lambda a,b: float(bell@np.kron(A(a),A(b))@bell)
a,a2,b,b2=0,np.pi/2,np.pi/4,-np.pi/4
Es={(i,j):E(x,y) for i,x in enumerate((a,a2)) for j,y in enumerate((b,b2))}
S=max(abs(s1*Es[(0,0)]+s2*Es[(0,1)]+s3*Es[(1,0)]+s4*Es[(1,1)]) for s1,s2,s3,s4 in ((1,1,1,-1),(1,1,-1,1),(1,-1,1,1),(-1,1,1,1)))
psi=bell.reshape(32,32); rhoA=psi@psi.conj().T; ev=np.linalg.eigvalsh(rhoA); ev=ev[ev>1e-12]; SA=float(-(ev*np.log2(ev)).sum())
def rho_sub(state,keep):
    t=state.reshape([2]*5); others=[i for i in range(5) if i not in keep]
    t=np.transpose(t,keep+others).reshape(2**len(keep),-1); return t@t.conj().T
plus=(L0+L1)/np.sqrt(2)
ok2=[]; 
for E2 in itertools.combinations(range(5),2):
    r=[rho_sub(s,list(E2)) for s in (L0,L1,plus)]
    ok2.append(bool(max(np.abs(r[0]-r[1]).max(),np.abs(r[0]-r[2]).max())<1e-9))
bad3=[]
for E3 in itertools.combinations(range(5),3):
    r=[rho_sub(s,list(E3)) for s in (L0,L1,plus)]
    bad3.append(bool(max(np.abs(r[0]-r[1]).max(),np.abs(r[0]-r[2]).max())>1e-6))
out=dict(E={str(k):v for k,v in Es.items()},S=S,S_patchA_bits=SA,erase2_recoverable=ok2,erase3_leaks=bad3,
 H1='PASS' if S>=2.8 else 'FAIL',H2='PASS' if abs(SA-1)<=0.01 else 'FAIL',H3='PASS' if all(ok2) and any(bad3) else 'FAIL')
print(json.dumps(out,indent=1)); json.dump(out,open('holocode.json','w'),indent=1)
