import numpy as np, json
rng=np.random.default_rng(31); L=8; S=4*L
exec(open('light3d.py').read().split("print('initial ice ok'")[0].split("rng=np.random")[0])
src=open('light3d.py').read(); pre=src.split("print('initial ice ok'")[0].replace('L=6','L=8').replace('default_rng(21)','default_rng(31)')
exec(pre)
def outs(v): return out_edges(v)
# create defect pair: open worm from v0 until head is at target distance
def dist(a,b):
    d=(pos[a]-pos[b]+S//2)%S-S//2; return np.sqrt((d**2).sum())
v0=0; e=outs(v0)[0]; sig[e]*=-1; h=other(e,v0); last=e
while dist(h,v0)<S*0.45:
    o=[x for x in outs(h) if x!=last]; e=o[rng.integers(len(o))]; sig[e]*=-1; last=e; h=other(e,h)
# after: v0 has 3 in 1 out (charge -), h has 3 out 1 in (charge +)
q=lambda v: len(outs(v))-2
print('charges', q(v0), q(h), 'dist', dist(h,v0))
plus,minus=h,v0; fixed={plus,minus}
def closed_worm():
    while True:
        s=rng.integers(len(pos))
        if s not in fixed and len(outs(s))==2: break
    flipped=[]; e=outs(s)[rng.integers(2)]; sig[e]*=-1; flipped.append(e); hh=other(e,s); last=e
    for _ in range(200000):
        if hh in fixed:
            for x in flipped: sig[x]*=-1
            return False
        o=[x for x in outs(hh) if x!=last]; e=o[rng.integers(len(o))]; nxt=other(e,hh); sig[e]*=-1; flipped.append(e); last=e
        if nxt==s: return True
        hh=nxt
    for x in flipped: sig[x]*=-1
    return False
for _ in range(20000): closed_worm()
# measurement: radial component of bond arrows around +charge; shell flux
rb=np.arange(1,13); Er=np.zeros(len(rb)); cnt=np.zeros(len(rb)); flux=np.zeros(len(rb)); nm=0
def rel(p): return (p-pos[plus]+S//2)%S-S//2
mids=np.array([rel(m) for m in bmid]); rmid=np.sqrt((mids**2).sum(1))
ra=np.array([np.sqrt((rel(pos[a])**2).sum()) for a,_ in bend]); rbb=np.array([np.sqrt((rel(pos[b])**2).sum()) for _,b in bend])
for m in range(1500):
    for _ in range(15): closed_worm()
    E=sig[:,None]*bdir  # unit vector A->B times sign
    rad=(E*mids).sum(1)/np.maximum(rmid,1e-9)
    for i,r in enumerate(rb):
        sel=(rmid>=r-0.5)&(rmid<r+0.5); Er[i]+=rad[sel].mean(); 
        # flux: bonds crossing sphere radius r+0.25 ; arrow points outward if head farther
        cross=((ra<r+0.25)&(rbb>=r+0.25))|((rbb<r+0.25)&(ra>=r+0.25))
        outward=np.where(rbb>ra, sig, -sig)   # sig=+1 arrow A->B
        flux[i]+=outward[cross].sum()
    nm+=1
Er/=nm; flux/=nm
sel=(rb>=3)&(rb<=10); p=-np.polyfit(np.log(rb[sel]),np.log(np.abs(Er[sel])),1)[0]
coef=np.mean(Er[sel]*rb[sel]**2)
out=dict(charges=[q(plus),q(minus)],separation=dist(plus,minus),Er={int(r):float(v) for r,v in zip(rb,Er)},
 shell_flux={int(r):float(v) for r,v in zip(rb,flux)},R1='PASS' if np.allclose(flux[:6],2,atol=0.05) else 'FAIL',
 p=p,R2='PASS' if abs(p-2)<=0.4 else 'FAIL',R3_coefficient=coef)
print(json.dumps(out,indent=1)); json.dump(out,open('knotfield.json','w'),indent=1)
