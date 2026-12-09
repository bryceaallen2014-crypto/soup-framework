import json, numpy as np
exec(open('pinchoff.py').read().split("res=[run(0.32)")[0])
Tp=float(np.log(1.5)*56.0/(np.sqrt(20.46)*2.0))
r=run(Tp); f=r['f_bulk']; r['verdict']='PASS' if f<=0.06 else ('FAIL' if f>0.10 else 'PARTIAL'); r['tied']=bool(r['max_twist']<np.pi)
for k in (4.1,2.47):
    R=f*k*73.45/2.7; D=(1+R)**0.75; r[f'dilution_kpp{k}']=D; r[f'matter_low_factor_kpp{k}']=2.2*D
print(json.dumps(r,indent=1)); json.dump(r,open('pinchoff3.json','w'),indent=1)
