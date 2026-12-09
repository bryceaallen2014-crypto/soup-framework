# POST HOC (not scored): what strange mass would the bag need, and how do strange baryons look then?
import bag, numpy as np, json
from scipy.optimize import brentq
B,C=bag.B,bag.C
def omg(m):
    bag.ms=m; return bag.M(*bag.H['Omega'],B,C)-bag.pdg['Omega']
m=brentq(omg,93.5,600); bag.ms=m
pred={k:round(100*(bag.M(q,S,B,C)-bag.pdg[k])/bag.pdg[k],1) for k,(q,S) in bag.H.items()}
out=dict(ms_needed=m,dev_percent=pred); print(json.dumps(out,indent=1)); json.dump(out,open('bag_posthoc.json','w'),indent=1)
