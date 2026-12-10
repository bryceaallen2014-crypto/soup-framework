"""v262 (see induced_predeclared.md): induced coupling, 1/alpha(Lambda) = 0, one-loop SM running."""
import numpy as np, json
MZ=91.1876; ia=127.95; s2=0.2312; hbarc=1.97327e-16; grain=3.39e-35
out={}
for name,target,b in (("V1_hypercharge",ia*(1-s2),41/6),("V2_em",ia,11/3)):
    L=2*np.pi*target/b; Lam=MZ*np.exp(L); lk=hbarc/Lam
    out[name]=dict(target_inv_alpha_MZ=target,b=b,ln_Lambda_over_MZ=L,Lambda_GeV=Lam,l_k_m=lk,l_k_over_grain=lk/grain,
                   pass_=bool(1e-31<=lk<=1e-19 and lk>grain))
    print(name,out[name])
R1={}
for lk in (1e-31,1e-19):
    L=np.log(hbarc/lk/MZ); btot=2*np.pi*ia*(1-s2)/L; R1[f"{lk:g}"]=dict(ln=L,b_needed=btot,delta_b=btot-41/6)
    print("R1",lk,R1[f"{lk:g}"])
out["R1"]=R1
out["grade"]="PASS" if any(v["pass_"] for k,v in out.items() if k.startswith("V")) else "FAIL"
json.dump(out,open("induced.json","w"),indent=1); print(out["grade"])
