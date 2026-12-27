import numpy as np, sympy as sp, itertools
# --- equilibrium B-L when the twist drives weak sphalerons AND L-changing reactions are fast (L + H = 0; same condition from L Q dc L Q dc)
Q,u,d,L,e,H,S=sp.symbols('Q u d L e H S'); N=3
def solve(strong_drive=0):
    eq=[u-Q-H,d-Q+H,e-L+H,N*(Q+2*u-d-L-e)+2*H,N*(3*Q+L)-S,L+H]
    B=N*sp.Rational(1,3)*(6*Q+3*u+3*d); Lt=N*(2*L+e); s=sp.solve(eq,[Q,u,d,L,e,H],dict=True)
    return s,B,Lt
s,B,Lt=solve(); print('solution:',s)
if s: print('B =',sp.simplify(B.subs(s[0])),' B-L =',sp.simplify((B-Lt).subs(s[0])))
bl=float(sp.simplify((B-Lt).subs(s[0])/S)); K=(28/79)*bl/(72/79)      # matter from stored B-L, in units of S10b's own matter, at equal bias
print('matter from stored B-L / S10b matter at equal bias:',round(K,3))
MP=1.22e19; Hub=lambda T:1.66*np.sqrt(118)*T*T/MP
def rate(T,Mf,Mp,g,scale):
    x=Mf/T; nO=1 if x<1 else x**1.5*np.exp(1-x)
    tr=1e-2*g*g*T**5/Mp**4 if T<Mp else 1e-2*g*g*T
    on=0.04*g*Mp*(Mp/T if T>Mp else 1)*(np.exp(-Mp/T))         # on-shell leptoquark, couplings sqrt(g) each
    flip=1e-2*Mf*Mf/T if T>Mf else 1e-2*T
    t=(tr+on)*nO; return scale/(1/max(t,1e-300)+1/flip)
def matter(Mf,Mp,tau,Ts,T0,scale=1):
    g=np.sqrt(0.3*(Mp/7e8)**4*(2e3/Mf)**5/tau)
    if g>1: return None
    Y=0.; lt=np.linspace(np.log(T0),np.log(130),400); h=lt[0]-lt[1]
    for l in lt:
        T=np.exp(l); w=rate(T,Mf,Mp,g,scale)/Hub(T); eq=K*(min(T,Ts)/130)**2; Y=eq+(Y-eq)*np.exp(-min(w*h,700))
    return abs(Y)
if __name__=='__main__':
    G=[(a,b,t) for a in np.geomspace(2.5e3,2e4,4) for b in (1e8,3e8,7e8) for t in np.geomspace(1e-7,0.3,10)]
    G=[p for p in G if matter(*p,1e3,1e4) is not None]; print('P12 points',len(G))
    print('W1 max rate/expansion at 130 GeV: %.1e'%max(rate(130,a,b,1,10)/Hub(130) for a,b,t in G))
    for sc in (0.1,1,10):
        print('rates x',sc,'| share of P12 points within budget (rows T*, columns start temperature)'); cols=(1e4,1e5,1e6,1e7,1e8,1e9); print('   T*     ',*['%8.0e'%c for c in cols])
        for Ts in (1e3,1e4,1e5,1e6,1e7):
            print('  %.0e '%Ts,*['%8.2f'%np.mean([matter(*p,Ts,c,sc)<=1 for p in G]) for c in cols])
    print('worst case (T* 1e6, start 1e9): %.1e x observed matter'%max(matter(*p,1e6,1e9) for p in G))
    lim=[max([T0 for T0 in np.geomspace(1e3,1e9,49) if matter(*p,1e5,T0)<=1],default=0) for p in G]; print('T*=1e5: highest safe start T: min %.1e median %.1e max %.1e'%(min(lim),np.median(lim),max(lim)))
    # --- W3
    r=3.5e-6*(0.26e-9/130)**3*3.91/106.75; t=1.2e13/6.58e-25; print('W3 turn since recombination %.1e rad; needed rotation 4.9e-3 rad; short by %.0f x at coupling 1'%(r*t,4.9e-3/(r*t)))
