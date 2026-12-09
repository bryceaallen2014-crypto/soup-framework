import numpy as np, json
V0=1.1426e15; Vofmu=lambda m: V0*np.exp(6*np.pi**2*(m-1)); muofV=lambda V: 1+np.log(V/V0)/(6*np.pi**2)
ok=lambda V: 1e-2<V<1.4e16
R={'W1':{}}
for pk,phi in {'square':np.pi/4,'hex':np.pi/(2*np.sqrt(3)),'random':0.867}.items():
    for u,cell in {'dof':1.0,'nat':4.0,'bit':4*np.log(2)}.items():
        r=np.sqrt(cell*phi/np.pi); m=r**2; V=Vofmu(m)
        R['W1'][f'{pk}/{u}']=dict(r_lP=r,mu=m,V14_GeV=V,allowed=bool(ok(V)))
R['W1_verdict']='PASS' if any(v['allowed'] for k,v in R['W1'].items() if k.startswith('random')) else 'FAIL'
R['mu_window']=[muofV(1e-2),muofV(1.4e16)]
As=2.1e-9; M=2.435e18; ns,sig=0.9649,0.0042; V=V0
eps=V**4/(24*np.pi**2*As*M**4); R['required']=dict(V14=V,eps=eps,r=16*eps)
Ns=np.arange(50,61)
st=[]
for N in Ns:
    e=3/(4*N**2); Vs=(24*np.pi**2*As*e*M**4)**0.25; st.append(dict(N=int(N),ns=1-2/N,r=16*e,V14=Vs,mu=muofV(Vs)))
R['W2_starobinsky']=dict(rows=st,verdict='PASS' if any(abs(x['ns']-ns)<2*sig and abs(x['mu']-1)<0.012 for x in st) else 'FAIL')
hq=[dict(N=int(N),ns=1-3/N) for N in Ns]
R['W2_hilltop4']=dict(rows=hq,verdict='PASS' if any(abs(x['ns']-ns)<2*sig for x in hq) else 'FAIL')
aa=[dict(N=int(N),ns=1-2/N,alpha=16*eps*N**2/12) for N in Ns]
R['W2_alpha_attractor']=dict(rows=aa,verdict='PASS (alpha fitted)' if any(abs(x['ns']-ns)<2*sig for x in aa) else 'FAIL',
   alpha_pred_range=[min(x['alpha'] for x in aa if abs(x['ns']-ns)<2*sig),max(x['alpha'] for x in aa if abs(x['ns']-ns)<2*sig)])
json.dump(R,open('left.json','w'),indent=1,default=float)
for k,v in R['W1'].items(): print(k, f"r={v['r_lP']:.3f} mu={v['mu']:.3f} V={v['V14_GeV']:.2e} {v['allowed']}")
print(R['W1_verdict'], R['mu_window']); print(R['required'])
print('Starobinsky', R['W2_starobinsky']['verdict'], st[5]); print('hilltop4', R['W2_hilltop4']['verdict'], hq[5], hq[-1])
print('alpha', R['W2_alpha_attractor']['verdict'], R['W2_alpha_attractor']['alpha_pred_range'])
