import numpy as np, json
from spinor import run, circ
ME={0.15:0.3112,0.3:0.6851}; M0={0.15:0.30,0.3:0.60}; P1=True; err={'eff':[],'rest':[]}; out={}
for th in [0.15,0.3]:
    for s in [40,48]:
        N=224 if s==40 else 256; Gp=run(1,th,s,N); Gm=run(-1,th,s,N)
        for fr in [0.6,0.8]:
            rad=fr*s; c=(circ(*Gp,rad,N)-circ(*Gm,rad,N))/2; qe=2*np.pi/ME[th]; q0=2*np.pi/M0[th]
            P1&=abs(c/qe-1)<=0.05
            if th==0.3: err['eff'].append(abs(c/qe-1)); err['rest'].append(abs(c/q0-1))
            out[f'{th}_{s}_{fr}']=c; print('theta',th,'s',s,'r',rad,' packet %.3f | h/m_eff %.3f (%+.1f%%) | h/m0 %.3f (%+.1f%%)'%(c,qe,100*(c/qe-1),q0,100*(c/q0-1)))
P2=np.mean(err['eff'])<np.mean(err['rest']); print('theta .3 mean err: motion mass %.3f, rest %.3f'%(np.mean(err['eff']),np.mean(err['rest'])))
print('P1',P1,'P2',P2,'PASS',P1 and P2); json.dump(dict(out=out,err=err,P=[bool(P1),bool(P2)]),open('spinor2_results.json','w'))
