"""v241 cold test (see tri3_predeclared.md)."""
import numpy as np, json, tri2
def Pstar(xi): return np.exp(-xi)*(1-9/5*xi+7/10*xi**2-xi**3/15)
out={"R0":{}}
for k in range(4):
    Wk=lambda xi,k=k: np.exp(-xi)*xi**k
    a=sum(tri2.run(0.01,Wk)); b=sum(tri2.run(0.005,Wk))
    lead=(b-a)/(0.005**-4-0.01**-4); out["R0"][k]=lead; print("R0",k,lead,flush=True)
r0=[out["R0"][k]/out["R0"][0] for k in range(4)]; out["R0_ratios"]=r0
for eps in (0.1,0.05):
    tri2.eps=eps; res={}
    for d in (0.02,0.01,0.005):
        se,sb=tri2.run(d,Pstar); res[str(d)]=dict(SE=se,SB=sb,ratio=se/sb); print(eps,d,se,sb,se/sb,flush=True)
    out[f"eps{eps}"]=res
tri2.eps=0.1
def grade(r):
    a,b=r["0.01"],r["0.005"]
    return dict(R1=bool(abs(b["SE"]/a["SE"]-1)<0.02 and abs(b["SB"]/a["SB"]-1)<0.02), R2=bool(abs(b["ratio"]+1)<0.02))
out["grades"]=dict(R0=bool(all(abs(x/y-1)<0.05 for x,y in zip(r0,[1,2,6,24]))),eps01=grade(out["eps0.1"]),eps005=grade(out["eps0.05"]))
json.dump(out,open("tri3.json","w"),indent=1); print(json.dumps(out["grades"]),r0)
