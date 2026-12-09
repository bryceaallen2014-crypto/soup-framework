import numpy as np, networkx as nx, json
I=np.eye(2); X=np.array([[0,1],[1,0]]); Z=np.diag([1,-1]); P={'I':I,'X':X,'Z':Z}
def op(s):
    m=np.array([[1.0]])
    for ch in s: m=np.kron(m,P[ch])
    return m
Pr=np.eye(32)
for s in ['XZZXI','IXZZX','XIXZZ','ZXIXZ']: Pr=Pr@(np.eye(32)+op(s))/2
z=np.zeros(32); z[0]=1; L0=Pr@z; L0/=np.linalg.norm(L0); L1=op('XXXXX')@L0
T=(np.kron([1,0],L0)+np.kron([0,1],L1))/np.sqrt(2); T=T.reshape([2]*6)   # 6-qubit AME
# check AME: every 3|3 split maximally entangled
import itertools
for A in itertools.combinations(range(6),3):
    m=np.transpose(T,list(A)+[i for i in range(6) if i not in A]).reshape(8,8); sv=np.linalg.svd(m,compute_uv=False)
    assert np.allclose(sv,1/np.sqrt(8)), A
# contract: centre legs 0,2,4 -> child leg 0
st=np.einsum('abcdef,aghijk,clmnop,eqrstu->ghijkblmnopdqrstuf',T,T,T,T)
order_labels=['C0_1','C0_2','C0_3','C0_4','C0_5','T_1','C2_1','C2_2','C2_3','C2_4','C2_5','T_3','C4_1','C4_2','C4_3','C4_4','C4_5','T_5']
psi=st.reshape(-1); psi/=np.linalg.norm(psi); n=18
G=nx.Graph()
for k in ('C0','C2','C4'): G.add_edge('T',k,capacity=1)
for lab in order_labels:
    owner='T' if lab.startswith('T_') else lab.split('_')[0]; G.add_edge(owner,lab,capacity=1)
def entropy(region):
    t=psi.reshape([2]*n); rest=[i for i in range(n) if i not in region]
    m=np.transpose(t,list(region)+rest).reshape(2**len(region),-1)
    if m.shape[0]>m.shape[1]: m=m.T
    sv=np.linalg.svd(m,compute_uv=False); p=sv**2; p=p[p>1e-14]; return float(-(p*np.log2(p)).sum())
def mincut(region):
    H=G.copy()
    for i in range(n):
        if i in region: H.add_edge('SRC',order_labels[i],capacity=1e9)
        else: H.add_edge(order_labels[i],'SNK',capacity=1e9)
    return nx.minimum_cut_value(H,'SRC','SNK')
rows=[]
for length in range(1,n):
    for start in range(n):
        reg=sorted([(start+j)%n for j in range(length)])
        if length>9: continue_flag=False
        rows.append((length,start,entropy(reg),mincut(reg)))
viol=[r for r in rows if r[2]>r[3]+1e-6]; eq=[r for r in rows if abs(r[2]-r[3])<1e-6]
diff=[r for r in rows if abs(r[2]-r[3])>=1e-6]
out=dict(n_arcs=len(rows),T2a_violations=len(viol),equal_fraction=len(eq)/len(rows),
 differing=[dict(length=r[0],start=r[1],S=r[2],cut=r[3]) for r in diff][:40],
 T2a='PASS' if not viol else 'FAIL',T2b='PASS' if len(eq)/len(rows)>=0.9 else 'FAIL')
print(json.dumps(out,indent=1)); json.dump(out,open('t2.json','w'),indent=1)
