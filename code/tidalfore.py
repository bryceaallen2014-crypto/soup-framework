"""v265 (see tidalfore_predeclared.md)."""
import numpy as np, json
dw=4*np.log(3)/(32*np.pi)                      # line spacing in 1/M (v218: 0.0437)
out={"spacing_M":dw}
B1={}
for P in (1.5e-4,2.0e-4,2.5e-4):               # Hawking power x M^2 (Page 1976, recalled; range)
    for e in (0.10,0.15):                       # mean quantum energy x M
        G=P/e; f=np.pi/2*G/dw; B1[f"P{P:g}_e{e}"]=dict(Gamma_M=G,f_abs=f)
fs=[v["f_abs"] for v in B1.values()]
out["B1"]=dict(cases=B1,f_abs_range=[min(fs),max(fs)],grade="PASS (testable)" if max(fs)<=0.2 else ("UNTESTABLE" if min(fs)>=0.5 else "UNCLEAR"))
fa=max(fs); need=(1-fa)/3
out["B2"]=dict(f_abs_used=fa,sigma_needed_3sigma=need)
F={"LVK O1-O3 population":10.0,"O5 (est., x3)":10.0/3,"3G one loud high-spin binary":0.01}
B3={k:dict(sigma=s,separation_sigma=(1-fa)/s,decides=bool((1-fa)/s>=3)) for k,s in F.items()}
for k,R in (("LISA EMRI (|R|^2 bound 1e-3)",1e-3),("LISA EMRI (|R|^2 bound 1e-4)",1e-4)):
    B3[k]=dict(sigma=R,separation_sigma=(1-fa)/R,decides=True)
out["B3"]=B3
for k,v in out.items(): print(k,v)
json.dump(out,open("tidalfore.json","w"),indent=1)
