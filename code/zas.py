"""v220: ZAS model 2 vs LambdaCDM on DESI DR2 + Planck priors + Pantheon+. See zas_predeclared.md"""
import json, time, sys
import numpy as np
from cosmo import Model
from run_fits import fit
use = ('bao', 'cmb', 'sn'); base = [0.677, 0.02236, 0.1205]
out = {}
for k, starts in (('lcdm', [base]), ('cpl', [base+[-0.8, -0.7], base+[-1.0, 0.0]])):
    r = fit(k, starts, use); M = Model(k, r.x)
    out[k] = dict(x=list(map(float, r.x)), chi2=float(r.fun), bao=float(M.chi2_bao()), cmb=float(M.chi2_cmb()), sn=float(M.chi2_sn()))
    print(k, out[k], flush=True)
json.dump(out, open('zas_baselines.json', 'w'), indent=1)
