# Disclosed fix AFTER seeing G2: Kitaev-Preskill needs regions that are true unions of qubit (bond) sets. v1 built each region from
# site sets ("bonds with both ends inside"), so A-B crossing bonds sat in AB but in neither A nor B. Here every bond of the disk is
# assigned to one sector by its midpoint angle, so AB = A u B exactly.
import numpy as np, json
exec(open('bondgravity2.py').read().split('disks=[]')[0])
def S_bonds(A):
    Abar=~A; cols=np.concatenate([np.where(Abar)[0],nb+np.where(Abar)[0]])
    return gf2rank(G[:,cols])-int(Abar.sum())
mid=(D[ends[:,0]]+D[ends[:,1]])/2
# fix wrap: use displacement of end0 plus local bond vector
v=pos[ends[:,1]]-pos[ends[:,0]]
v=np.where((np.hypot(*v.T)>1.5)[:,None],np.nan,v)
mid=D[ends[:,0]]+0.5*np.nan_to_num(v,nan=0.0)
res={}
for R in (3.5,4.5,5.5):
    inD=(rr[ends[:,0]]<=R)&(rr[ends[:,1]]<=R)
    a=np.arctan2(mid[:,1],mid[:,0]); sec=np.floor(((a+np.pi+0.123)%(2*np.pi))/(2*np.pi/3)).astype(int)
    A=inD&(sec==0);B=inD&(sec==1);C=inD&(sec==2)
    kp=S_bonds(A)+S_bonds(B)+S_bonds(C)-S_bonds(A|B)-S_bonds(B|C)-S_bonds(A|C)+S_bonds(A|B|C)
    res[R]=dict(KP=kp,gamma_bits=-kp)
    print(R,res[R])
gam=[v['gamma_bits'] for v in res.values()]
out=dict(KP_by_radius=res,G2_fixed='PASS' if all(abs(g-1)<=0.05 for g in gam) else 'FAIL',
 note='Area law exact in v1: S = (boundary balls) - 1 for every disk.')
print(json.dumps(out,indent=1,default=str)); json.dump(out,open('bondgravity_G2fix.json','w'),indent=1,default=str)
