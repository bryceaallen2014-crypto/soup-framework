"""v242 exact pieces: I1 inversion check and the sharp-cut 1D mean S(T)."""
import mpmath as mp, json, numpy as np
mp.mp.dps=40
eps=mp.mpf('0.1'); c=[mp.mpf(1),mp.mpf('-1.8'),mp.mpf('0.7'),mp.mpf(-1)/15]
def g(n):
    r=eps/(1-eps); ff=mp.mpf(1); tot=0
    for k in range(4):
        if k>0: ff*=(n-(k-1))
        tot+=c[k]*r**k*ff
    return tot*(1-eps)**n
def Pstar(xi): return mp.e**(-xi)*sum(c[k]*xi**k for k in range(4))
I1={}
for V in (0.5,5,20,50):
    V=mp.mpf(V); lhs=mp.nsum(lambda n: mp.e**(-V)*V**n/mp.factorial(n)*g(n),[0,mp.inf]); rhs=Pstar(eps*V)
    I1[str(V)]=float(abs(lhs-rhs)/abs(rhs))
def S_cut(T):
    T=mp.mpf(T); pref=mp.pi/5760*4*mp.pi
    def jj(t):
        A=mp.acosh(T/t); j1=(mp.sinh(A)*mp.cosh(A)-A)/2; j2=(mp.sinh(4*A)/4-A)/8; return j1,j2
    def fE(t):
        j1,j2=jj(t); return t**11*Pstar(eps*mp.pi*t**4/24)*(j2-(j2-j1)/3)
    def fB(t):
        j1,j2=jj(t); return t**11*Pstar(eps*mp.pi*t**4/24)*(j2-j1)
    pts=[mp.mpf(0)]+[T*k/16 for k in range(1,17)]
    return pref*mp.quad(fE,pts), pref*mp.mpf(2)/3*mp.quad(fB,pts)
ex={}
for T in (8,12,16,24):
    se,sb=S_cut(T); ex[str(T)]=[float(se),float(sb),float(se/sb)]; print("T",T,ex[str(T)],flush=True)
d=np.loadtxt("tc_T8.txt"); N=len(d)
mE,mB=d[:,1].mean(),d[:,2].mean(); seE,seB=d[:,1].std(ddof=1)/np.sqrt(N),d[:,2].std(ddof=1)/np.sqrt(N)
out=dict(I1=I1,exact_sharp=ex,sprinkled=dict(N=N,SE=[mE,seE],SB=[mB,seB],sdE=float(d[:,1].std()),sdB=float(d[:,2].std())),
         ten_over_pi=float(10/mp.pi))
L=10/np.pi
g_=dict(I1=max(I1.values())<1e-12,
        I2=abs(mE-ex["8"][0])<3*seE and abs(mB-ex["8"][1])<3*seB,
        I3=abs(ex["24"][0]/(-L)-1)<0.05 and abs(ex["24"][1]/L-1)<0.05 and abs(ex["24"][2]+1)<0.05)
out["grades"]={k:bool(v) for k,v in g_.items()}
json.dump(out,open("tricount.json","w"),indent=1); print(json.dumps(out,indent=1))
