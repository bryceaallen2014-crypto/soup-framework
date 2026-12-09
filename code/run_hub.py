import json
from cosmo import *
from run_fits import fit
use = ('bao','cmb','sn')
base=[0.679,0.02234,0.122]
out={}
r1 = fit('hub1', [base+[5.0], base+[8.0], base+[12.0], base+[3.0]], use)
r2 = fit('hub2', [base+[7.0,3.0], base+[5.0,1.5], base+[10.0,5.0]], use)
for k,r in [('hub1',r1),('hub2',r2)]:
    M=Model(k,r.x); out[k]={'x':list(map(float,r.x)),'chi2':float(r.fun),'bao':float(M.chi2_bao()),'cmb':float(M.chi2_cmb()),'sn':float(M.chi2_sn()),'Rinf':float(M.R_inf/M.ODE),'t0':float(M.t0_gyr),'Om':float(M.Om)}
    print(k,out[k],flush=True)
json.dump(out,open('hub.json','w'),indent=1)
