"""v244 analysis (see trinoise_predeclared.md)."""
import mpmath as mp, numpy as np, json
mp.mp.dps=40
c=[mp.mpf(1),mp.mpf('-1.8'),mp.mpf('0.7'),mp.mpf(-1)/15]
def SB_cut(T,eps):
    T=mp.mpf(T); eps=mp.mpf(eps); pref=mp.pi/5760*4*mp.pi
    P=lambda xi: mp.e**(-xi)*sum(c[k]*xi**k for k in range(4))
    def fB(t):
        A=mp.acosh(T/t); j1=(mp.sinh(A)*mp.cosh(A)-A)/2; j2=(mp.sinh(4*A)/4-A)/8
        return t**11*P(eps*mp.pi*t**4/24)*(j2-j1)
    return pref*mp.mpf(2)/3*mp.quad(fB,[mp.mpf(0)]+[T*k/24 for k in range(1,25)])
rows=[]
for e in ("0.8","0.4","0.2","0.1"):
    d=np.loadtxt(f"tnA_{e}.txt"); sig=float(SB_cut(8,e)); rows.append(("A",float(e),8.0,d[:,2].std(ddof=1),sig,d[:,2].mean(),d[:,2].std(ddof=1)/np.sqrt(len(d))))
for T in ("6","8","10","12"):
    d=np.loadtxt(f"tnB_{T}.txt"); sig=float(SB_cut(T,"0.2")); rows.append(("B",0.2,float(T),d[:,2].std(ddof=1),sig,d[:,2].mean(),d[:,2].std(ddof=1)/np.sqrt(len(d))))
for r in rows: print(r[0],"eps %.2f T %4.1f  sd %.4g  exact %.4g  sd/signal %.4g  (sample mean %.4g +- %.2g)"%(r[1],r[2],r[3],r[4],r[3]/abs(r[4]),r[5],r[6]))
# fits on log(sd/signal)
def fit(x,y):
    A=np.vstack([np.log(x),np.ones_like(x)]).T; c_,res,*_=np.linalg.lstsq(A,np.log(y),rcond=None)
    yy=A@c_; s2=((np.log(y)-yy)**2).sum()/max(len(x)-2,1); cov=s2*np.linalg.inv(A.T@A); return c_,np.sqrt(np.diag(cov))
xa=np.array([r[1] for r in rows if r[0]=="A"]); ya=np.array([r[3]/abs(r[4]) for r in rows if r[0]=="A"])
xb=np.array([r[2] for r in rows if r[0]=="B"]); yb=np.array([r[3]/abs(r[4]) for r in rows if r[0]=="B"])
(a,la),(ea,_)=fit(xa,ya); (b,lb),(eb,_)=fit(xb,yb)
C=dict(zip([r[2] for r in rows if r[0]=="B"],yb))[8.0]/(0.2**a*8**b)
lP=1.616e-35; req={}
for name,lam in (("visible_500nm",5e-7),("radio_1m",1.0)):
    L=lam/lP
    if a>0:
        eps_max=(1/(C*L**b))**(1/a); req[name]=dict(eps_max=float(eps_max),l_k_min_m=float(eps_max**-0.25*lP))
    else: req[name]=dict(eps_max=None,l_k_min_m=None)
light={"visible_500nm":2.3115e-23,"radio_1m":1.1656e-20}
out=dict(rows=[list(map(lambda v: v if isinstance(v,str) else float(v),r)) for r in rows],a=float(a),a_err=float(ea),b=float(b),b_err=float(eb),C=float(C),M2=req,light_v239=light)
out["grades"]=dict(M1=bool(a>0 and ea<=0.3),M2_kill_flag=bool(any((v["l_k_min_m"] or 1)>1e-19 for v in req.values())),
                   M3_triangle_binding=bool(all(req[k]["l_k_min_m"] and req[k]["l_k_min_m"]>light[k] for k in light)))
json.dump(out,open("trinoise.json","w"),indent=1); print(json.dumps({k:v for k,v in out.items() if k!="rows"},indent=1))
