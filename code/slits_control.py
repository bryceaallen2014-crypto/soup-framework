# NOT pre-registered control: is the 4-peak screen pattern interference, or just two separate slits added together?
# Run each slit alone (other slit closed) over the same 24 starts, add the two profiles, compare with both-open.
import numpy as np, json, math
src=open('slits.py').read()
pre=src.split("screen_acc=np.zeros(N)")[0]
loop=src[src.index("screen_acc=np.zeros(N)"):src.index("prof=gaussian_filter")]
res={}
for name,cond in (('upper_only',"((np.abs(yy-190)<=6))"),('lower_only',"((np.abs(yy-130)<=6))")):
    code=pre.replace("~((np.abs(yy-130)<=6)|(np.abs(yy-190)<=6))","~"+cond)
    g={}; exec(code+loop,g); res[name]=(g['screen_acc']/24).tolist()
both=np.array(json.load(open('slits.json'))['screen_profile'])
from scipy.ndimage import gaussian_filter
summ=gaussian_filter(np.array(res['upper_only'])+np.array(res['lower_only']),3)
m=slice(25,-25); corr=float(np.corrcoef(summ[m],both[m])[0,1]); rel=float(np.abs(summ[m]-both[m]).sum()/both[m].sum())
out=dict(corr_sum_vs_both=corr,rel_diff=rel,both_at_160=float(both[160]),sum_at_160=float(summ[160]))
print(json.dumps(out,indent=1)); res.update(out); json.dump(res,open('slits_control.json','w'),indent=1)
