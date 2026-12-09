import numpy as np
me=5.48579909065e-4; mH=1.00782503223; mn_=1.00866491595; uMeV=931.49410242
Bref=8.7945  # MeV per nucleon, Ni-62: the most tightly bound nucleus ("fully processed")
def binding(Z,A,matom):
    return (Z*mH+(A-Z)*mn_-matom)*uMeV   # MeV (electron binding cancels to good approx)
def fp(mu,xa,xb,hs):
    M=np.vstack([xa,np.ones(len(xa))]).T
    c=np.linalg.lstsq(M,xb,rcond=None)[0]; r=xb-M@c
    B=np.linalg.svd(M.T)[2][2:].T; o=B.T@r
    out={}
    for k,h in hs.items():
        p=B.T@(h/mu); out[k]=np.degrees(np.arccos(min(1,abs(o@p)/np.linalg.norm(o)/np.linalg.norm(p))))
    return out
def candidates(A,Btot,pairs):
    BA=Btot/A
    U=A*Bref-Btot          # total unresolved energy: how far each nucleus is from full processing
    d=lambda f: np.array([f[i]-f[j] for i,j in pairs])
    return {'U total unresolved (A*Bref - B)':d(U),
            'deficit per nucleon (Bref - B/A)':d(Bref-BA),
            'surface nucleons A^(2/3)':d(A**(2/3))}, BA
# ---- Yb
eta=np.array([0.976715921749,0.988355799258,1.0,1.011649212140,1.023305557965])
mion172=(173.938867541-42*me)/eta[3]; mnuc=eta*mion172-28*me; matom=mnuc+70*me
A=np.array([168,170,172,174,176.]); Bt=binding(70,A,matom)
pairs=[(0,1),(1,2),(2,3),(3,4)]
mu=np.array([1/mnuc[i]-1/mnuc[j] for i,j in pairs])
na=np.array([2179098868.0,2044851281.0,1583064149.3,1509053195.8]); ng=np.array([-4438159671.1,-4149190501.1,-3132320458.1,-2976392045.3])
h,BA=candidates(A,Bt,pairs); print('Yb B/A',np.round(BA,4))
print('Yb', {k:round(v,2) for k,v in fp(mu,na/mu,ng/mu,h).items()})
# ---- Ca (second-order mass shift removed)
m40n=39.962590863-20*me+18510e-6/uMeV
R=np.array([1,1.049961066498,1.099943105797,1.149958773895,1.199990087090])
mnc=R*m40n; mac=mnc+20*me-18510e-6/uMeV
Ac=np.array([40,42,44,46,48.]); Btc=binding(20,Ac,mac)
pc=[(0,1),(0,2),(0,3),(0,4)]
muc=np.array([1/mnc[i]-1/mnc[j] for i,j in pc])
a=np.array([539088421.24,1030447731.64,1481135946.74,1894297294.53]); b=np.array([2771872430.217,5340887395.288,7768401432.916,9990382526.834])
def ca(K570,K729):
    aa=a-K570*1e9*muc**2; bb=b-K729*1e9*muc**2
    hc,_=candidates(Ac,Btc,pc); return fp(muc,aa/muc,bb/muc,hc)
_,BAc=candidates(Ac,Btc,pc); print('Ca B/A',np.round(BAc,4))
print('Ca', {k:round(v,2) for k,v in ca(-1.0,0.59).items()})
rng=np.random.default_rng(3)
S=[ca(-1+0.1*rng.normal(),0.59*(1+rng.normal())) for _ in range(2000)]
for k in S[0]:
    v=np.array([s[k] for s in S]); print('  Ca spread',k,np.round(np.percentile(v,[16,50,84]),2))
