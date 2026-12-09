import numpy as np, json, sys
exec(open('packing.py').read().split("R={}")[0].replace("prog=open('packing_progress.txt','w')","prog=open('/dev/null','w')"))
J=json.load(open('jam2.json')); x=np.load('jam2_x.npy'); L=J['L']; box=np.array([L,L]); d=1.0
pr=contacts(x,box,d,1e-6); deg=np.bincount(pr.ravel(),minlength=len(x))
prof,A=hops_ratio(x,box,d,pr); means,C=content(x,box,d)
t=cKDTree(x,boxsize=box); psi=[]
for i in range(0,len(x),5):
    nb=[j for j in t.query_ball_point(x[i],1.05) if j!=i]
    if len(nb)<3: continue
    v=x[nb]-x[i]; v-=np.round(v/box)*box; psi.append(abs(np.mean(np.exp(6j*np.arctan2(v[:,1],v[:,0])))))
phi=J['phi_J']
out=dict(phi_J=phi,contacts_per_circle=float(np.mean(deg[deg>=3])),rattlers_frac=float(np.mean(deg<3)),
  psi6_mean=float(np.mean(psi)),frac_crystalline=float(np.mean(np.array(psi)>0.7)),P1_profile=prof.tolist(),P1_anisotropy=A,
  P1='PASS' if A<0.02 else 'FAIL',P2_spread=C,P2='PASS' if C<0.01 else 'FAIL',P3_radius_lP=float(np.sqrt(4*phi/np.pi)),
  P3='PASS' if abs(np.sqrt(4*phi/np.pi)-1)<0.05 else 'FAIL')
R=json.load(open('packing.json')); R['random_jammed_run1_underjammed']=R.pop('random_jammed'); R['random_jammed']=out
json.dump(R,open('packing.json','w'),indent=1,default=float)
print(json.dumps(out,indent=1,default=float))
