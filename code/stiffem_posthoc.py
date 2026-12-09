# NOT pre-registered: are the hot starts just stuck? Rerun hot starts 10x longer.
exec(open('stiffem.py').read().split('res={}\nfor f')[0])
import sys
out={}
for f in (0,0.02):
    g=np.random.default_rng(77).random(shape)<f; gaps=[tuple(x) for x in np.argwhere(g)]
    out[f]=runU1(8.37,gaps,'hot',therm=2500,meas=240); print(f,out[f],file=sys.stderr)
json.dump(out,open('stiffem_posthoc.json','w'),indent=1)
