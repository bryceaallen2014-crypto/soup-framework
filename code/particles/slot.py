import json
S=313.85; Ss=S+93.5
pdg=dict(N=(938.272+939.565)/2, Lambda=1115.683, Sigma=(1189.37+1192.642+1197.449)/3, Xi=(1314.86+1321.71)/2,
 Delta=1232.0, Sigmastar=(1382.83+1383.7+1387.2)/3, Xistar=(1531.80+1535.0)/2, Omega=1672.45,
 rho=775.26, omega=782.66, phi=1019.461, Kstar=(891.67+895.55)/2)
pred=dict(N=3*S, Lambda=2*S+Ss, Sigma=2*S+Ss, Xi=S+2*Ss, Omega=3*Ss, Delta=3*S, rho=2*S, omega=2*S, phi=2*Ss, Kstar=S+Ss)
dev={k:(pred[k]-pdg[k])/pdg[k] for k in pred}
r={}
r['T1']=abs(dev['N'])<0.01
r['T2']=all(abs(dev[k])<0.05 for k in ['Lambda','Sigma','Xi','Omega'])
r['T3']=abs(pdg['Sigma']-pdg['Lambda'])/pdg['Lambda']<0.02
r['T4']=abs(dev['Delta'])<0.05
r['T5']=all(abs(dev[k])<0.10 for k in ['rho','omega','phi','Kstar'])
# diagnostic (post hoc, not scored): decuplet strange step, octet step
diag=dict(decuplet_steps=[pdg['Sigmastar']-pdg['Delta'],pdg['Xistar']-pdg['Sigmastar'],pdg['Omega']-pdg['Xistar']],
 octet_step_Lambda_minus_N=pdg['Lambda']-pdg['N'], rule_step=93.5,
 spin_split_baryon=pdg['Delta']-pdg['N'], spin_split_meson_rho_minus_pi=775.26-138.04,
 octet_plus_decuplet_avg_nonstrange=(2*pdg['N']+4*pdg['Delta'])/6)
out=dict(pred=pred,pdg=pdg,dev_percent={k:round(100*v,1) for k,v in dev.items()},tests={k:('PASS' if v else 'FAIL') for k,v in r.items()},
 verdict='SURVIVES' if all(r.values()) else 'FAILS',diagnostic=diag)
print(json.dumps(out,indent=1)); json.dump(out,open('slot.json','w'),indent=1)
