import sys; sys.argv=['post.py','10','0']
import json,numpy as np,warnings;warnings.filterwarnings('ignore')
import post
D=json.load(open('post_derived.json'))['samples']
keys=['de_z2','peak','zpeak','z10','S8','dm','sum_m4']
res={}
for tag,f in [('old_2.81',None),('A_3.66','mavan_A.json'),('R_3.33','mavan_R.json')]:
    if f: L=json.load(open(f))[-1]; x=L['x']+[L['tau_out']]
    else: x=json.load(open('fixtau_2.81.json'))[0]['x']+[2.81]
    d=post.derived(x);res[tag]={k:round(d[k],3) for k in keys};print(tag,res[tag])
def rng(sel,name):
    out={}
    for k in keys:
        v=np.array([s[k] for s in sel]);out[k]=[round(float(np.percentile(v,q)),3) for q in (50,16,84,2.5,97.5)]
    print(name,len(sel),out);return out
res['chain_all']=rng(D,'all')
res['chain_tau_3.2-3.8']=rng([s for s in D if 3.2<=s['tau']<=3.8],'tau3.2-3.8')
res['chain_tau_2.5-3.1']=rng([s for s in D if 2.5<=s['tau']<=3.1],'tau2.5-3.1')
json.dump(res,open('addendum_numbers.json','w'),indent=1)
