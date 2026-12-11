"""v272 (see edge_predeclared.md)."""
import numpy as np, json
r2=np.sqrt(2); d=np.linspace(0,2*np.pi/3,2_000_001)[:-1]
F=np.abs(1+r2*np.cos(d[:,None]+2*np.pi*np.arange(3)/3)).min(axis=1)
fe=abs(1+r2*np.cos(0.2222220471+2*np.pi/3))
sf=json.load(open('signflip.json')); eig=np.array(sf['S2']['eigs']); M=eig.sum()/3; fnu=np.abs(eig/M).min()
E1=float((F<=fe).mean()); E2=float((F<=fnu).mean())
out=dict(f_e=fe,E1=E1,f_nu_lightest=float(fnu),E2=E2,decision="close (no mechanism needed)" if min(E1,E2)>0.01 else "flag to user")
print(out); json.dump(out,open('edge.json','w'),indent=1)
