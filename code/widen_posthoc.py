# NOT pre-registered: for the bound 720-deg knot (E2), is the ~43-grain width robust among starts that DO form one?
exec(open('widen.py').read().split("res={'E1'")[0])
import math
f=lambda N: 1+(N-1)*math.sin(3*math.pi/(2*(N-1)))**2-N*math.sin(2*math.pi/N)**2
out={}
for s_mult in (0.75,1.0,1.25):
    for gap in (1.0,1.5,2.0,2.5,3.0):
        s=s_mult*l; a=c-(s+gap*l)/2-s/2; b=a+s+gap*l
        th=kink(a)+kink(a+s)-kink(b)-kink(b+s)
        r=run1d(th); out[f's{s_mult}_g{gap}']=r; print(s_mult,gap,r,flush=True)
formed=[v['width90'] for v in out.values() if v['kept']>=0.2]
summ=dict(n_formed=len(formed),n_total=len(out),widths=formed,
          mean=float(np.mean(formed)) if formed else None,std=float(np.std(formed)) if formed else None)
if formed:
    N=summ['mean']; b=1.0575*f(N); B=b*20.46; summ.update(barrier_over_Kt=b,B=B,bias=3.42e-5*math.exp(-B))
print(summ); json.dump(dict(runs=out,summary=summ),open('widen_posthoc.json','w'),indent=1)
