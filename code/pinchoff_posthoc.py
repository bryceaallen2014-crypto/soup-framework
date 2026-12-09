"""v176 post-hoc (unscored): bulk fraction vs pinch-off time."""
import json, numpy as np
src=open('pinchoff.py').read().split("res=[run(0.32)")[0]
exec(src)
out={}
for Tp in [0.5,1.0,1.5,2.0,3.0]:
    r=run(Tp); out[Tp]=r['f_bulk']; print(Tp, round(100*r['f_bulk'],2),'%',flush=True)
json.dump(out,open('pinchoff_posthoc.json','w'),indent=1)
