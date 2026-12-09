# Disclosed fix AFTER seeing H2 FAIL. Diagnosis: both edge modes cross E=0 at the same momentum (k=0 in this cell choice),
# so sorted-index tracking and exact-k evaluation mix them. Fix: just off the crossing (k = +/-0.02), take the two states
# nearest E=0, assign each to an edge by <y>, and get each edge's velocity from the slope of its own energy.
import numpy as np, json
exec(open('handed.py').read().split('ks=np.linspace')[0])
def edge_states(k):
    H,P=ribbon2(k); e,v=np.linalg.eigh(H); idx=np.argsort(abs(e))[:2]; y=P[:,1]
    return {('bottom' if (abs(v[:,i])**2*y).sum()<y.mean() else 'top'):float(e[i]) for i in idx}, [float((abs(v[:,i])**2*y).sum()) for i in idx]
out={}
for phi in (np.pi/2,-np.pi/2):
    exec("pass")
    def rb(k,phi=phi): return ribbon2(k,phi=phi)
    Ep,_=( lambda k:( {('bottom' if (abs(np.linalg.eigh(rb(k)[0])[1][:,i])**2*rb(k)[1][:,1]).sum()<rb(k)[1][:,1].mean() else 'top'):float(np.linalg.eigh(rb(k)[0])[0][i]) for i in np.argsort(abs(np.linalg.eigh(rb(k)[0])[0]))[:2]},0))(0.02)
    Em,_=( lambda k:( {('bottom' if (abs(np.linalg.eigh(rb(k)[0])[1][:,i])**2*rb(k)[1][:,1]).sum()<rb(k)[1][:,1].mean() else 'top'):float(np.linalg.eigh(rb(k)[0])[0][i]) for i in np.argsort(abs(np.linalg.eigh(rb(k)[0])[0]))[:2]},0))(-0.02)
    vel={edge:np.sign(Ep[edge]-Em[edge]) for edge in Ep if edge in Em}
    out[f'phi={phi:+.3f}']=dict(E_plus=Ep,E_minus=Em,velocity_sign={k:int(v) for k,v in vel.items()})
r=out[f'phi={np.pi/2:+.3f}']['velocity_sign']; s=out[f'phi={-np.pi/2:+.3f}']['velocity_sign']
ok=len(r)==2 and r['top']==-r['bottom']
out['H2_fixed']='PASS' if ok else 'FAIL'; out['handedness_flips_with_twist']=bool(len(s)==2 and s['top']==-r['top'])
print(json.dumps(out,indent=1)); json.dump(out,open('handed_h2fix.json','w'),indent=1)
