"""Knots as throats: geometrized charge and mass radii of particles (Reissner-Nordstrom), vs Planck length.
r_Q = sqrt(G k e^2)/c^2 = sqrt(alpha) * l_P (exactly, for one unit of charge); r_M = G m / c^2."""
import numpy as np, json
G=6.67430e-11; c=2.99792458e8; hbar=1.054571817e-34; k=8.9875517923e9; e=1.602176634e-19; alpha=7.2973525693e-3
lP=np.sqrt(hbar*G/c**3); mP=np.sqrt(hbar*c/G)
rQ=np.sqrt(G*k)*e/c**2
parts={'electron':(9.1093837e-31,1),'proton':(1.67262192e-27,1),'up quark (2/3 e, ~2.2 MeV)':(2.2e6*1.78266192e-36,2/3),
       'neutrino, m1 = 2.3 meV':(2.3e-3*1.78266192e-36,0),'neutrino, m1 = 8.7 meV':(8.7e-3*1.78266192e-36,0)}
out={'l_P_m':lP,'r_Q_unit_m':rQ,'r_Q_over_lP':rQ/lP,'sqrt_alpha':np.sqrt(alpha),'throat_area_over_lP2':4*np.pi*rQ**2/lP**2,
     'bits_per_throat (A/4lP^2/ln2)':4*np.pi*rQ**2/(4*lP**2)/np.log(2)}
rows=[]
for n,(m,q) in parts.items():
    rM=G*m/c**2; rq=q*rQ
    rows.append(dict(particle=n,rM_m=rM,rQ_m=rq,rQ_over_rM=(rq/rM if q else 0),naked=(q>0 and rq>rM),m_over_mP=m/mP))
out['particles']=rows
json.dump(out,open('throats.json','w'),indent=1,default=float)
print('l_P = %.3e m ; unit-charge throat r_Q = %.3e m = %.4f l_P ; sqrt(alpha) = %.4f'%(lP,rQ,rQ/lP,np.sqrt(alpha)))
print('throat area / l_P^2 = %.3f ; boundary bits per throat = %.3f'%(out['throat_area_over_lP2'],out['bits_per_throat (A/4lP^2/ln2)']))
for r in rows: print('%-30s r_M %.2e m  r_Q %.2e m  r_Q/r_M %.2e  m/m_P %.1e %s'%(r['particle'],r['rM_m'],r['rQ_m'],r['rQ_over_rM'],r['m_over_mP'],'NAKED (no horizon)' if r['naked'] else ''))
