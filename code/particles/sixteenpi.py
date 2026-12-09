import numpy as np, json, running as R
M=2.435e18; MZ=R.MZ
a3=R.run(1/(16*np.pi),M,MZ)
T1=abs(a3-0.1180)<=3*0.0009
L=np.log(M/MZ)
a1inv=16*np.pi+41/10/(2*np.pi)*L; a2inv=16*np.pi-19/6/(2*np.pi)*L
T2=abs(a1inv/59.0-1)<0.05 and abs(a2inv/29.6-1)<0.05
out=dict(alpha_s_MZ_pred=a3,sigma_off=(a3-0.1180)/0.0009,T1='PASS' if T1 else 'FAIL',alpha1inv_MZ_pred=a1inv,alpha2inv_MZ_pred=a2inv,T2='PASS' if T2 else 'FAIL')
print(json.dumps(out,indent=1)); json.dump(out,open('sixteenpi.json','w'),indent=1)
