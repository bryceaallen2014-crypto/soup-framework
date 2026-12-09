import numpy as np, json
exec(open('bondgravity.py').read().split('# sanity')[0])
L=14; N,nb,pos,ends,stars,tris,h1,h2=build(L)
Z=np.vstack([tris,h1,h2]); X=stars
G=np.zeros((len(X)+len(Z),2*nb),np.uint8); G[:len(X),:nb]=X; G[len(X):,nb:]=Z
rankG=gf2rank(G); print('rank G',rankG,'n',nb)
Lx=np.array([L,0.]); Ly=np.array([L/2,L*np.sqrt(3)/2]); c=pos[(L//2)*L+L//2]
def disp(p):
    best=None
    for m in (-1,0,1):
        for n in (-1,0,1):
            d=p-c-m*Lx-n*Ly
            best=d if best is None else np.where((np.hypot(*d.T)<np.hypot(*best.T))[:,None],d,best)
    return best
D=disp(pos); rr=np.hypot(*D.T); ang=np.arctan2(D[:,1],D[:,0])
def S_of_sites(mask):
    A=mask[ends[:,0]]&mask[ends[:,1]]; Abar=~A
    cols=np.concatenate([np.where(Abar)[0],nb+np.where(Abar)[0]])
    return gf2rank(G[:,cols])-int(Abar.sum()), int((mask[ends[:,0]]^mask[ends[:,1]]).sum())
disks=[]
for R in (1.5,2.5,3.5,4.5):
    S,cut=S_of_sites(rr<=R); disks.append(dict(R=R,S_bits=S,cut_bonds=cut,boundary_sites=int(((rr<=R)&(rr>R-1.01)).sum())))
    print(disks[-1])
# Kitaev-Preskill: disk R<=4.5 split into three 120-degree sectors, centre site assigned to sector A
R=4.5; inD=rr<=R; sec=np.floor(((ang+np.pi)%(2*np.pi))/(2*np.pi/3)).astype(int)
Am=inD&(sec==0);Bm=inD&(sec==1);Cm=inD&(sec==2)
Sx=lambda m:S_of_sites(m)[0]
kp=Sx(Am)+Sx(Bm)+Sx(Cm)-Sx(Am|Bm)-Sx(Bm|Cm)-Sx(Am|Cm)+Sx(Am|Bm|Cm)
gamma=-kp
x=np.array([d['cut_bonds'] for d in disks]); y=np.array([d['S_bits'] for d in disks]); sl,ic=np.polyfit(x,y,1)
G2=abs(gamma-1)<=0.05
out=dict(rank_check=dict(rankG=rankG,n=nb),disks=disks,linear_fit=dict(slope_bits_per_cut_bond=sl,intercept_bits=ic),
 KP_combination=kp,gamma_bits=gamma,G2='PASS' if G2 else 'FAIL')
print(json.dumps(out,indent=1)); json.dump(out,open('bondgravity_G2.json','w'),indent=1)
