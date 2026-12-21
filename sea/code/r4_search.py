import math, itertools, numpy as np
SM=np.array([33.5,48.8,52.1]); EG=5.8e18
F=4/3; S=1/3  # Dirac fermion / complex scalar weights (x T(R) x dim)
def db(col,dimc,dimw,Y,Tc,Tw,w):  # GUT-normalised one-loop shifts
    return np.array([3/5*w*dimc*dimw*Y*Y, w*Tw*dimc, w*Tc*dimw])
reps={'Q':(3,2,1/6,.5,.5),'U':(3,1,2/3,.5,0),'D':(3,1,-1/3,.5,0),'L':(1,2,-1/2,0,.5),'E':(1,1,-1,0,0)}
menu={}
for k,(c,w2,Y,Tc,Tw) in reps.items():
    menu['f'+k]=(db(None,c,w2,Y,Tc,Tw,F),c>1); menu['s'+k]=(db(None,c,w2,Y,Tc,Tw,S),c>1)
menu['fO']=(np.array([0,0,2.0]),True); menu['fT']=(np.array([0,4/3,0]),False)
menu['sO']=(np.array([0,0,1.0]),True); menu['sT']=(np.array([0,2/3,0]),False)  # complex scalar adjoints
keys=list(menu); B=np.array([menu[k][0] for k in keys]); col=np.array([menu[k][1] for k in keys])
Ms=np.logspace(np.log10(1e3),17,141); res=[]
for n in range(1,7):
  for combo in itertools.combinations_with_replacement(range(len(keys)),n):
    cnt=np.bincount(combo,minlength=len(keys))
    if cnt.max()>3: continue
    dB=cnt@B; colored=(cnt*col).sum()>0
    for M in Ms:
      if M<(1.5e3 if colored else 1e3): continue
      a=SM-dB*math.log(EG/M)/(2*math.pi)
      if a.min()<=5: continue
      if np.abs(a-a.mean()).max()<=1.5:
        res.append((n,'+'.join(f'{cnt[i]}{keys[i]}' for i in np.nonzero(cnt)[0]),M,a.round(1),a.mean()))
  if res and n>=min(r[0] for r in res)+1: break
nmin=min(r[0] for r in res) if res else None
print('minimal multiplet count:',nmin)
best={}
for r in res:
  if r[0]==nmin:
    sp=np.abs(r[3]-r[3].mean()).max()
    if r[1] not in best or sp<best[r[1]][0]: best[r[1]]=(sp,r)
for k,(sp,r) in sorted(best.items(),key=lambda x:x[1][0])[:15]:
  print(f'{k:22s} M={r[2]:.1e} GeV  1/a={r[3]}  1/aU={r[4]:.1f}  spread={sp:.2f}')
print('total passing (count,M) points at nmin and nmin+1:',len(res))
