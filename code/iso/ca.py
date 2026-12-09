import numpy as np
rng=np.random.default_rng(2)
me=5.48579909065e-4
m40=39.962590863-20*me+18510/931.49410242e6
A=np.array([42,44,46,48.]); N=A-20
R0=np.array([1.049961066498,1.099943105797,1.149958773895,1.199990087090]); dR=np.array([15,15,30,40])*1e-12
n570=np.array([539088421.24,1030447731.64,1481135946.74,1894297294.53]); d570=np.array([.12,.11,.14,.14])
n729=np.array([2771872430.217,5340887395.288,7768401432.916,9990382526.834]); d729=np.array([.027,.038,.063,.055])
def analyse(R,a,b,K570=0,K729=0):
    mu=(1-1/R)/m40          # 1/m40 - 1/mA  in 1/u
    a=a-K570*1e9*mu**2; b=b-K729*1e9*mu**2
    xa=a/mu; xb=b/mu
    M=np.vstack([xa,np.ones(4)]).T
    c=np.linalg.lstsq(M,xb,rcond=None)[0]; r=xb-M@c
    B=np.linalg.svd(M.T)[2][2:].T; P=B@B.T
    o=B.T@r; size=np.sqrt(np.mean((r*mu)**2))
    def ang(h):
        p=B.T@(h/mu); return np.degrees(np.arccos(min(1,abs(o@p)/np.linalg.norm(o)/np.linalg.norm(p))))
    out={'size_Hz':size}
    out['neutron count']=ang(N)
    for q in [-3,-1/3,1/3,2,3]:
        out['A^%.2g'%q]=ang(A**q-40.**q)
    out['2nd-order mass shift (mu^2)']=ang(mu**2)
    return c,out
def run(label,K570,K729,dK570,dK729,nsim=3000):
    c,b=analyse(R0,n570,n729,K570,K729)
    S=[analyse(R0+rng.normal(0,1,4)*dR,n570+rng.normal(0,1,4)*d570,n729+rng.normal(0,1,4)*d729,
               K570+rng.normal()*dK570,K729+rng.normal()*dK729)[1] for _ in range(nsim)]
    print('==',label,' slope',c[0])
    for k in b:
        v=np.array([s[k] for s in S]); print('  %-30s %10.3f  (+/- %.3f)'%(k,b[k],v.std()))
run('raw',0,0,0,0)
run('2nd-order mass shift removed',-1.0,0.59,0.1,0.59)

# extra candidates after SMS removal
r=np.array([3.5081,3.5179,3.4953,3.4771]); r40=3.4776
dr2=r**2-r40**2
def extra(K570,K729,R,a,b):
    mu=(1-1/R)/m40
    a=a-K570*1e9*mu**2; b=b-K729*1e9*mu**2
    xa=a/mu; xb=b/mu; M=np.vstack([xa,np.ones(4)]).T
    cc=np.linalg.lstsq(M,xb,rcond=None)[0]; rr=xb-M@cc
    B=np.linalg.svd(M.T)[2][2:].T; o=B.T@rr
    def ang(h):
        p=B.T@(h/mu); return np.degrees(np.arccos(min(1,abs(o@p)/np.linalg.norm(o)/np.linalg.norm(p))))
    d={'A^(5/3) nuclear polarizability-like':ang(A**(5/3)-40**(5/3)),'field shift squared (dr2^2)':ang(dr2**2)}
    qs=np.linspace(-3,6,901); angs=[ang(A**q-40.**q) if abs(q)>1e-6 else 999 for q in qs]
    d['best q']=qs[int(np.argmin(angs))]
    return d
print(extra(-1.0,0.59,R0,n570,n729))
S=[extra(-1.0+rng.normal()*0.1,0.59+rng.normal()*0.59,R0,n570,n729) for _ in range(1000)]
for k in S[0]: v=np.array([s[k] for s in S]); print(k, np.median(v), np.percentile(v,[16,84]))
