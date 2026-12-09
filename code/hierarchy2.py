"""v182: as v181 but with the layer temperature at knot setting (T = 3.9e17 GeV, E_grain = 6.1e18 GeV)."""
import numpy as np, json
E=1.0; J=np.pi/4*E; T=E*3.9e17/6.1e18
out=[]
for rf in (0.9,1.0,1.1):
    for cf in (0.8,1.0,1.2):
        rho=0.49*J*rf; c=2.6*J*cf
        xi=(np.e/8)*(c/(2*np.pi*rho))*np.exp(2*np.pi*rho/T); out.append(np.log10(xi))
res=dict(central_log10_xi=float(np.log10((np.e/8)*(2.6*J/(2*np.pi*0.49*J))*np.exp(2*np.pi*0.49*J/T))),
         band=[float(min(out)),float(max(out))],needed=[18.8,22.1],exponent=float(2*np.pi*0.49*J/T))
res['PASS']=bool(res['band'][1]>=18.8 and res['band'][0]<=22.1)
print(json.dumps(res,indent=1)); json.dump(res,open('code/hierarchy2.json','w'),indent=1)
