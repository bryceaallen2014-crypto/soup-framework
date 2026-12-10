"""v238 analysis (see stlight_predeclared.md)."""
import numpy as np, json, sys
m=0.2; out={}
def summ(fn,n):
    d=np.loadtxt(fn)[:n]; N=len(d)
    mean=d.mean(0); se=d.std(0,ddof=1)/np.sqrt(N)
    names=["M","Bt2","Bx2","rest_re","rest_im","null_re","null_im","eta1_re","eta1_im","eta2_re","eta2_im","eta3_re","eta3_im"]
    return {k:(float(a),float(b)) for k,a,b in zip(names,mean,se)}, N
for T in ("8","10"):
    for n in (400,4000):
        r,N=summ(f"st_T{T}.txt",n); out[f"T{T}_n{N}"]=r
# lattice teeth (analytic): hypercubic spacing 1, symbol 4[sin^2(E/2)-sin^2(p/2)] vs m^2
lat={}
for eta in range(4):
    E,p=m*np.cosh(eta),m*np.sinh(eta); lat[eta]=float(4*(np.sin(E/2)**2-np.sin(p/2)**2))
out["lattice_symbol"]=lat; out["lattice_eta3_vs_rest"]=lat[3]/lat[0]
json.dump(out,open("stlight.json","w"),indent=1)
for k,v in out.items():
    if k.startswith("T"):
        print(k,{kk:f"{a:+.4f}±{b:.4f}" for kk,(a,b) in v.items() if kk!="M"})
print("lattice",lat,"eta3/rest",lat[3]/lat[0])
