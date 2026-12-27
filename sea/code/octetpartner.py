import math, numpy as np, itertools
src=open(__file__.replace('octetpartner','r4_twoloop')).read().split("print('SM b'")[0]; exec(src)   # same coefficients and SM content
ct=np.array([17/10,3/2,2]); LG=math.log(5.8e18/91.1876)
def run(new,h=0.1):
    """new = [(mass, reps)]; piecewise RK4 between thresholds"""
    cuts=sorted({0,LG}|{math.log(m/91.1876) for m,_ in new if 0<math.log(m/91.1876)<LG}); y=np.array([59.0,29.6,8.47,0.94**2]); lo=y[:3].min()
    for t0,t1 in zip(cuts,cuts[1:]):
        reps=SM+[r for m,R in new if math.log(m/91.1876)<=t0+1e-12 for r in R]; bb,BB=coeffs(reps)
        def f(y):
            a=1/y[:3]; g2=4*math.pi*a; yt=y[3]
            return np.append(-bb/(2*math.pi)-(BB@a)/(8*math.pi**2)+ct*yt/(16*math.pi**3), yt/(8*math.pi**2)*(4.5*yt-17/20*g2[0]-9/4*g2[1]-8*g2[2]))
        n=max(1,int((t1-t0)/h)); d=(t1-t0)/n
        for _ in range(n):
            k1=f(y);k2=f(y+d/2*k1);k3=f(y+d/2*k2);k4=f(y+d*k3); y=y+d/6*(k1+2*k2+2*k3+k4); lo=min(lo,y[:3].min())
            if y[:3].min()<2: return y[:3],0
    return y[:3],lo
sp=lambda a:np.abs(a-a.mean()).max(); ok=lambda a,lo: sp(a)<1.5 and lo>5
D=lambda n,d3,d2,Y:[(n,'F',d3,d2,Y,1),(n+'b','F',d3,d2,-Y,1)]
Q=D('Q',3,2,1/6); T=[('T','S',1,3,0,1)]; LQ=[('LQ','S',3,1,-1/3,1)]; O1=[('O','F',8,1,0,1)]; O2=[('O','F',8,1,0,2)]
if __name__=='__main__':
    a,lo=run([(5e3,Q+T+O1),(1e8,LQ)]); print('CHECK vs r4_twoloop (32.45 33.25 31.52):',a.round(2))
    print('D1'); 
    for M in (2.5e3,5e3,1e4,2e4):
        for L in (1e8,7e8): a,lo=run([(M,Q+T+O2),(L,LQ)]); print(f'  M={M:.1e} LQ={L:.0e} 1/a={a.round(2)} spread={sp(a):.2f}',ok(a,lo))
    print('D2')
    for M in (2.5e3,5e3,1e4,2e4):
        for L in (1e8,7e8):
            g=np.geomspace(2.5e3,1e18,120); r=[(m,)+run([(M,Q+T),(L,LQ),(m,O2)]) for m in g]; w=[(m,sp(a),a.mean()) for m,a,lo in r if ok(a,lo)]
            b=min(w,key=lambda x:x[1]) if w else None
            print(f'  M={M:.1e} LQ={L:.0e} window', (f'{w[0][0]:.1e}-{w[-1][0]:.1e} GeV, best {b[0]:.1e} spread {b[1]:.2f} 1/aU {b[2]:.1f}' if w else 'none'))
    print('D3')
    menu={'Q':Q,'U':D('U',3,1,2/3),'D':D('D',3,1,-1/3),'L':D('L',1,2,-1/2),'E':D('E',1,1,-1),'W':[('W','F',1,3,0,2)],
      'sQ':[('q','S',3,2,1/6,1)],'sU':[('q','S',3,1,2/3,1)],'sD':[('q','S',3,1,-1/3,1)],'sL':[('q','S',1,2,1/2,1)],'sE':[('q','S',1,1,1,1)],'sW':T,'sO':[('q','S',8,1,0,1)]}
    col={'Q','U','D','sQ','sU','sD','sO'}; grid=np.geomspace(2.5e3,1e17,40)
    for tag,base,kmax in (('a: Dirac octet + leptoquark',['O'],3),('b: no octet, no leptoquark',[],4)):
        tot=0;npt=0
        for k in range(0,kmax+1):
            hits=[]
            for c in itertools.combinations_with_replacement(menu,k):
                R=sum([menu[x] for x in c],[])+(O2 if base else []); tot+=1; g=[]
                for m in grid:
                    new=[(m,R)]+([(3e8,LQ)] if base else [])
                    a,lo=run(new,h=1.0)
                    if ok(a,lo): g.append((m,sp(a),a.mean()))
                if g: npt+=1; b=min(g,key=lambda x:x[1]); hits.append((base+list(c),g[0][0],g[-1][0],b[0],b[1],b[2]))
            print(f' {tag} size {k+len(base)}: {len(hits)} passing contents')
            for h in sorted(hits,key=lambda x:x[4])[:12 if k<3 else 4]: print('    ',h[0],'M %.1e-%.1e best %.1e spread %.2f 1/aU %.1f'%h[1:])
        print('   tried',tot,'passed',npt)
