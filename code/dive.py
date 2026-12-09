import numpy as np, json
exec(open('onemodel.py').read().split("res={}")[0])
a0=np.sqrt(1.5)
al,as_,E,grad=make(0); al[:]=a0; as_[:]=a0
xs,_=relax(E,grad,x0.copy()); xs,_=relax(E,grad,xs)
def width(th_in):
    th=np.concatenate([[0.0],th_in,[4*np.pi]]); return int((np.diff(th)>0.05).sum())
res={}
for vf in (2.0,20.0):
    al[:]=a0; as_[:]=a0
    damp=np.zeros(M); damp[:30]=0.5; damp[-30:]=0.5; L=np.zeros(M,bool); L[:30]=True; R=np.zeros(M,bool); R[-30:]=True
    th=xs.copy(); v=np.zeros(M); dt=0.02; lostL=lostR=0.0; maxd=0.0
    T=(170-30)/vf+100; f=-grad(th)
    for n in range(int(T/dt)):
        xf=30+vf*n*dt
        al[:]=np.where(np.arange(M+1)<xf,1.0,a0); as_[:]=np.where(np.arange(M+2)<xf,1.0,a0)
        v+=0.5*dt*f; th+=dt*v; f=-grad(th); v+=0.5*dt*f
        lostL+=dt*np.sum((damp*v*v)[L]); lostR+=dt*np.sum((damp*v*v)[R]); v*=np.exp(-damp*dt)
        full=np.concatenate([[0.0],th,[4*np.pi]]); maxd=max(maxd,np.diff(full).max())
    tot=lostL+lostR; res[vf]=dict(left=lostL/tot,right=lostR/tot,total=tot,maxd=maxd,width=width(th))
    print('v_f %.0f: splash total %.3f  behind %.2f  ahead %.2f  max twist %.2f  final width %d'%(vf,tot,lostL/tot,lostR/tot,maxd,width(th)))
H1=res[20.0]['left']>=0.8; H2=res[2.0]['right']>=0.3; H3=all(r['maxd']<np.pi and abs(r['width']-52)<=5.2 for r in res.values())
print('H1',H1,'H2',H2,'H3',H3,'PASS',H1 and H2 and H3); json.dump(dict(res={str(k):v for k,v in res.items()},H=[bool(H1),bool(H2),bool(H3)]),open('dive_results.json','w'))
