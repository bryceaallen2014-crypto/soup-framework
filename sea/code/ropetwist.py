import numpy as np
from math import pi,log
rng=np.random.default_rng(0);N=4000
g=lambda a,s:rng.normal(a,s,N);U=lambda a,b:np.exp(rng.uniform(log(a),log(b),N))
def tw(m):
    s=np.sqrt(np.array(m));k=np.arange(3)[:,None];return 3*abs(np.angle(((s/s.mean(0)-1)*np.exp(-2j*pi*k/3)).sum(0)))
sl,ud,bs=g(27.23,.10),g(.465,.024),g(53.94,.12);sd=sl*(1+ud)/2
mt,als=g(168.3,2),g(.118,.001);MB,ML=U(2.5e3,2e4),U(1e8,7e8)
th=1+g(0,.005)
def go(B,Et=5.8e18,n=6000):
    t=np.linspace(log(91.19),log(Et),n);h=t[1]-t[0]
    ai=np.array([np.full(N,59.),np.full(N,29.6),1/als]);yt=mt/174.1;yb=np.full(N,2.84/174.1);ytau=np.full(N,1.7286/174.1)
    Lb=np.zeros(N);Lt=np.zeros(N) # log growth of b/s and tau/mu
    for x in t[:-1]:
        b=np.array([np.full(N,4.1),np.full(N,-19/6),np.full(N,-7.)])
        if B:
            on=x>np.log(MB);b=b+on*np.array([2/15,8/3,10/3])[:,None];b=b+(x>np.log(ML))*np.array([1/15,0,1/6])[:,None]
        g2=4*pi/ai;T=3*yt**2+3*yb**2+ytau**2;c=h/(16*pi**2)
        dt=T+1.5*(yt**2-yb**2)-.85*g2[0]-2.25*g2[1]-8*g2[2];db=T+1.5*(yb**2-yt**2)-.25*g2[0]-2.25*g2[1]-8*g2[2];dl=T+1.5*ytau**2-2.25*g2[0]-2.25*g2[1]
        Lb+=1.5*(yb**2-yt**2)*c;Lt+=1.5*ytau**2*c   # mixing with first two families neglected
        yt=yt*np.exp(dt*c);yb=yb*np.exp(db*c);ytau=ytau*np.exp(dl*c);ai=ai-b*h/(2*pi)
    dn=tw([bs*np.exp(Lb),1/sd,np.ones(N)]);lp=tw([1728.6*np.exp(Lt),np.full(N,.4831),np.full(N,101.77)])
    return lp/dn*th,dn,lp,yt,ai
for n,B in(('SM only',0),('S38 content',1)):
    r,d,l,yt,ai=go(B);a,m,z=np.percentile(r,[2.5,50,97.5]);print(n,'ratio %.3f [%.3f, %.3f] half-width %.1f%%'%(m,a,z,50*(z-a)/m),'T_down %.3f T_lep %.4f y_t(grain) %.3f'%(np.median(d),np.median(l),np.median(yt)),'1/alpha',np.round(np.median(ai,1),1))
