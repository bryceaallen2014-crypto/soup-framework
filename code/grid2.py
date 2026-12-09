import json, numpy as np
from multiprocessing import Pool
from grid import prof
if __name__=='__main__':
    jobs=[('hub2',m,g) for g in [3,4.5,6,9,12] for m in np.arange(10,40.01,1.0)]
    with Pool(2) as p: res=p.map(prof,jobs,chunksize=4)
    json.dump(res,open('grid2.json','w'))
    from collections import defaultdict
    b=defaultdict(lambda:(1e9,0))
    for k,m,g,h,c in res:
        if c<b[g][0]: b[g]=(c,m)
    for g in sorted(b): print(g, round(b[g][0],1), b[g][1])
