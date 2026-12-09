import numpy as np
rng=np.random.default_rng(1)
me=5.48579909065e-4
A=np.array([168,170,172,174,176.])
eta0=np.array([0.976715921749,0.988355799258,1.0,1.011649212140,1.023305557965])
deta=np.array([4e-12,4e-12,0,4e-12,4e-12])
m174a=173.938867541
pairs=[(0,1),(1,2),(2,3),(3,4)]
na0=np.array([2179098868.0,2044851281.0,1583064149.3,1509053195.8]); dna=np.array([5.3,4.9,4.8,4.7])
ng0=np.array([-4438159671.1,-4149190501.1,-3132320458.1,-2976392045.3]); dng=np.full(4,15.7)
def setup(eta,na,ng):
    mion172=(m174a-42*me)/eta[3]
    mn=eta*mion172-28*me
    mu=np.array([1/mn[i]-1/mn[j] for i,j in pairs])
    xa=na/mu; xg=ng/mu
    M=np.vstack([xa,np.ones(4)]).T
    c=np.linalg.lstsq(M,xg,rcond=None)[0]
    r=xg-M@c
    Q,_=np.linalg.qr(M); P=np.eye(4)-Q@Q.T
    w,v=np.linalg.eigh(P); B=v[:,w>0.5]
    B=B*np.sign(B[0,0])
    return mu,c,r,P,B
def angle(B,P,mu,vec,ref):
    p=B.T@(P@(vec/mu)) if vec is not None else ref
    return np.degrees(np.arctan2(p[1],p[0]))
mu,c,r,P,B=setup(eta0,na0,ng0)
print('F',c[0]); print('residual Hz',r*mu,' rms',np.sqrt(np.mean((r*mu)**2)))
def dirs(mu,r,P,B):
    out={}
    o=B.T@r; out['observed']=np.degrees(np.arctan2(o[1],o[0]))
    def d(h):
        p=B.T@(P@(h/mu)); return np.degrees(np.arctan2(p[1],p[0]))
    out['neutron number (boson-like)']=d(np.full(4,2.))
    for q in [-3,-2,-1/3,1/3,2,3]:
        g=A**q; out['A^%g'%q]=d(np.array([g[i]-g[j] for i,j in pairs]))
    g=A**(-1/3); g=np.exp(-g*30); out['exp-layer']=d(np.array([g[i]-g[j] for i,j in pairs]))
    return out
base=dirs(mu,r,P,B)
sims=[]
for k in range(3000):
    eta=eta0+rng.normal(0,1,5)*deta
    m=setup(eta,na0+rng.normal(0,1,4)*dna,ng0+rng.normal(0,1,4)*dng)
    sims.append(dirs(m[0],m[2],m[3],m[4]))
for key in base:
    vals=np.array([s[key] for s in sims])
    # mod 180 (sign of coupling free)
    def wrap(x): return (x+90)%180-90
    print('%-30s %8.3f deg  sd %.3f   diff from obs %.2f'%(key,base[key],vals.std(),wrap(base[key]-base['observed'])))

print('--- relative angles, per simulation ---')
def rel(mu,r,P,B):
    o=B.T@r; o/=np.linalg.norm(o)
    out={}
    def d(h):
        p=B.T@(P@(h/mu)); p/=np.linalg.norm(p)
        a=np.degrees(np.arccos(np.clip(abs(o@p),0,1)))
        return a
    out['neutron number (boson-like)']=d(np.full(4,2.))
    for q in [-3,-2,-1/3,1/3,2,3,8]:
        g=A**q; out['A^%g'%q]=d(np.array([g[i]-g[j] for i,j in pairs]))
    return out
b=rel(mu,r,P,B)
S=[]
for k in range(3000):
    eta=eta0+rng.normal(0,1,5)*deta
    m=setup(eta,na0+rng.normal(0,1,4)*dna,ng0+rng.normal(0,1,4)*dng)
    S.append(rel(m[0],m[2],m[3],m[4]))
for key in b:
    v=np.array([s[key] for s in S]); print('%-30s angle %.2f deg  +/- %.3f  nan %d'%(key,b[key],np.nanstd(v),np.isnan(v).sum()))
