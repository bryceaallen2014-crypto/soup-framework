"""v279 POST HOC diagnostic (not graded): which splittings carry CP violation?"""
import numpy as np, json
exec(open('lepto.py').read().split('cps=[]')[0])
rng=np.random.default_rng(2791); rows=[]
for t in range(400):
    D=rng.normal(size=(3,3)); D=(D+D.T)/2
    cp=[analyse(r,D)[0] for r in (1e-12,1e-8,1e-4,1e-2)]
    # does D commute with P (preserves the reflection symmetry)?
    comm=np.linalg.norm(D@P-P@D)/np.linalg.norm(D)
    rows.append((cp,comm))
cp=np.array([r[0] for r in rows]); comm=np.array([r[1] for r in rows])
frac=(cp>1e-6).mean(axis=0)
# symmetric (P-commuting) splittings only
symD=[]
for t in range(200):
    D=rng.normal(size=(3,3)); D=(D+D.T)/2; D=(D+P@D@P)/2
    symD.append(analyse(1e-4,D)[0])
out=dict(fraction_cp_gt_1em6_by_rel={str(r):float(f) for r,f in zip((1e-12,1e-8,1e-4,1e-2),frac)},
         median_cp_by_rel={str(r):float(np.median(cp[:,k])) for k,r in enumerate((1e-12,1e-8,1e-4,1e-2))},
         P_commuting_splittings_max_cp=float(max(symD)))
print(json.dumps(out,indent=1)); json.dump(out,open('lepto_posthoc.json','w'),indent=1)
# minimum symmetry-breaking size reaching eta_B = 6.1e-10 (median over random reflection-breaking directions)
rng=np.random.default_rng(2792); rels=10.0**np.arange(-12,-0.9,0.25); med=[]
Ds=[]
for t in range(60):
    D=rng.normal(size=(3,3)); D=(D+D.T)/2; D=D-(D+P@D@P)/2   # pure reflection-breaking part
    Ds.append(D/np.linalg.norm(D))
for r in rels: med.append(float(np.median([analyse(r,D)[1] for D in Ds])))
need=[float(r) for r,m in zip(rels,med) if m>=6.1e-10]
out['eta_median_by_rel']={f"{r:.2e}":m for r,m in zip(rels,med)}; out['min_rel_breaking_for_eta']=need[0] if need else None
print({k:v for k,v in out.items() if k!='eta_median_by_rel'}); print([ (f"{r:.0e}",f"{m:.1e}") for r,m in zip(rels[::4],med[::4])])
json.dump(out,open('lepto_posthoc.json','w'),indent=1)
