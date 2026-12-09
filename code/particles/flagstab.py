import numpy as np, torch, json
torch.set_default_dtype(torch.float64)
n=torch.tensor(np.load('knot_f64_field.npy').astype(np.float64))   # (3,N,N,N) unit vectors
N=n.shape[1]; L=4.0; h=2*L/(N-1)
# embed: P1=(1+n.sigma)/2 in (1,2) block, P2=(1-n.sigma)/2, P3=e3e3
def embed(n):
    nx,ny,nz=n; P1=torch.zeros(N,N,N,3,3,dtype=torch.complex128)
    P1[...,0,0]=(1+nz)/2; P1[...,1,1]=(1-nz)/2; P1[...,0,1]=(nx-1j*ny)/2; P1[...,1,0]=(nx+1j*ny)/2
    P3=torch.zeros_like(P1); P3[...,2,2]=1
    I=torch.eye(3,dtype=torch.complex128).expand(N,N,N,3,3)
    return [P1,I-P1-P3,P3]
def fd(P,ax): return (torch.roll(P,-1,ax)-P)/h
def cd(P,ax): return (torch.roll(P,-1,ax)-torch.roll(P,1,ax))/(2*h)
tr2=lambda A,B: torch.real(torch.einsum('...ij,...ji->...',A,B))
def energy(P):
    E=0
    for p in P:
        for ax in range(3):
            q=fd(p,ax); E=E+0.5*tr2(q,q)
        D=[cd(p,ax) for ax in range(3)]
        for (i,j) in ((0,1),(1,2),(2,0)):
            F=torch.real(-1j*torch.einsum('...ii->...',p@(D[i]@D[j]-D[j]@D[i]))); E=E+F**2
    s=(slice(2,-2),)*3
    return (E[s].sum()*h**3).item()
P=embed(n); E0=energy(P)
rng=np.random.default_rng(0)
x=torch.linspace(-L,L,N); X,Y,Z=torch.meshgrid(x,x,x,indexing='ij'); env=torch.exp(-(X**2+Y**2+Z**2)/4)
res=[]
for trial in range(6):
    # random smooth anti-Hermitian generator mixing colour 3 with 1,2
    G=torch.zeros(N,N,N,3,3,dtype=torch.complex128)
    for (i,j) in ((0,2),(1,2)):
        c=torch.tensor(rng.normal(size=4)); w=env*(c[0]+c[1]*X+c[2]*Y+c[3]*Z)
        ph=float(rng.uniform(0,2*np.pi))
        G[...,i,j]=w*np.exp(1j*ph); G[...,j,i]=-w*np.exp(-1j*ph)
    dEs=[]
    for eps in (0.02,0.05,0.1):
        U=torch.linalg.matrix_exp(eps*G); Ud=torch.conj(U).transpose(-1,-2)
        dEs.append(energy([U@p@Ud for p in P])-E0)
    res.append(dict(trial=trial,dE=dEs)); print(trial,dEs,flush=True)
R=dict(E0_embedded=E0,trials=res,all_positive=all(all(d>0 for d in r['dE']) for r in res))
json.dump(R,open('flagstab.json','w'),indent=1); print('E0',E0,'stable' if R['all_positive'] else 'UNSTABLE')
