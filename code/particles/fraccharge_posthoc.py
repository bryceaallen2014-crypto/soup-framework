# POST HOC (not scored): on a bipartite lattice at exactly half filling rho_i = 1/2 identically (chiral symmetry),
# so D2a's Q = 0 is forced. Occupying one extra (near-)zero mode puts its charge at the junction.
import numpy as np, json
src=open('fraccharge.py').read().split('# ---- D2b')[0].replace("occ=np.abs(v[:,:N//2])**2","occ=np.abs(v[:,:N//2+1])**2")
ns={}; exec(src,ns); Q,gap,e=ns['honey']()
out={'Q_with_one_extra_zero_mode_R5to8':Q,'mean':float(np.mean(Q))}; print(out)
json.dump(out,open('fraccharge_posthoc.json','w'),indent=1)
