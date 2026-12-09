import numpy as np, json
hc=197.327; L=np.log(2)
H={'p':(938.272,0.8409,3),'pi+':(139.570,0.659,2),'K+':(493.677,0.560,2),'Sigma-':(1197.449,np.sqrt(0.61),3)}
N={k:2*np.pi*m*r/(hc*L) for k,(m,r,n) in H.items()}
bpq={k:N[k]/H[k][2] for k in H}; mean=np.mean(list(bpq.values()))
T1=all(abs(v/mean-1)<0.10 for v in bpq.values())
T2=all(abs(v-round(v))<0.15 for v in N.values())
b=round(N['p']/3)
pred={k:H[k][2]*b*hc*L/(2*np.pi*H[k][1]) for k in H}
dev={k:round(100*(pred[k]-H[k][0])/H[k][0],1) for k in H}
T3=all(abs(dev[k])<10 for k in ['pi+','K+','Sigma-'])
out=dict(bits={k:round(v,2) for k,v in N.items()},bits_per_quark={k:round(v,2) for k,v in bpq.items()},b=b,pred=pred,dev_percent=dev,
 T1='PASS' if T1 else 'FAIL',T2='PASS' if T2 else 'FAIL',T3='PASS' if T3 else 'FAIL')
print(json.dumps(out,indent=1)); json.dump(out,open('translate.json','w'),indent=1)
