import json, numpy as np, cosmo, membrane, sys
from scipy.optimize import minimize
def de_ratio(M,z): return float(np.interp(z,M.zg,M.de)/M.de[0])
print('pipeline per catalog:')
for c,f in [('pantheon+','fits.json'),('union3','sn_union3.json'),('desy5','sn_desy5.json'),('dovekie','sn_dovekie.json')]:
    d=json.load(open(f)); d=d['bao+cmb+sn'] if c=='pantheon+' else d
    x=d['pipe']['x']; M=cosmo.Model('pipe',x)
    zz=np.linspace(0,3,301); r=[de_ratio(M,z) for z in zz]; i=int(np.argmax(r))
    print('  %-9s tau %.2f zeta %.2f  DE(z=2)/today %.3f  peak %.3f at z=%.2f'%(c,x[3],x[4],de_ratio(M,2),r[i],zz[i]))
x=json.load(open('fits.json'))['bao+cmb+sn']['cpl']['x']; M=cosmo.Model('cpl',x); print('w0wa (Pantheon+) DE(z=2)/today %.3f'%de_ratio(M,2))
# Dovekie with Pantheon+-like membrane shape
cosmo.set_sn('dovekie'); import importlib
s=[3.23,0.48,1.91]
r=minimize(lambda q: membrane.chi(list(q)+s,'mem'),[0.674,0.0225,0.12],method='Nelder-Mead',options={'xatol':1e-6,'fatol':1e-3})
print('dovekie with Pantheon+ membrane shape fixed: chi2 %.2f (its own best 1637.97, LCDM 1647.57)'%r.fun)
