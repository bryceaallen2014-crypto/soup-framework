"""v243b (see triwave2_predeclared.md): exact small-frequency expansion of the triangle action's wave response."""
import sympy as sp, mpmath as mp, json
from math import comb
p1,p2=sp.symbols('p1 p2',real=True); t=sp.symbols('t',positive=True)
# |T|^2 series: T = 2[p2(e^{-ip1}-1) - p1(e^{-ip2}-1)]/(p1 p2 (p1-p2)); expand along (t*p1, t*p2)
T=2*(p2*(sp.exp(-sp.I*p1)-1)-p1*(sp.exp(-sp.I*p2)-1))/(p1*p2*(p1-p2))
Ts=sp.series(T.subs({p1:t*p1,p2:t*p2}),t,0,4).removeO()
Tc=sp.series(sp.conjugate(T).subs({p1:t*p1,p2:t*p2}),t,0,4).removeO()
A2=sp.expand(sp.simplify(sp.series(sp.expand(Ts*Tc),t,0,3).removeO()))
c0=sp.simplify(A2.coeff(t,0)); c2=sp.factor(sp.simplify(A2.coeff(t,2)))
print("|T|^2 =",c0,"+ t^2 *",c2)
alpha=sp.Poly(c2,p1,p2).coeff_monomial(p1**2); alpha2=sp.Poly(c2,p1,p2).coeff_monomial(p2**2); beta=sp.Poly(c2,p1,p2).coeff_monomial(p1*p2)
print("alpha",alpha,alpha2,"beta",beta)
# X3: direct numeric check
mp.mp.dps=40
def T2num(a,b):
    num=b*(mp.e**(-1j*a)-1)-a*(mp.e**(-1j*b)-1); v=2*num/(a*b*(a-b)); return abs(v)**2
X3={}
for ph in ('1e-3','1e-4','1e-5','1e-6'):
    a,b=mp.mpf('0.37')*mp.mpf(ph),mp.mpf('0.91')*mp.mpf(ph); pred=1+mp.mpf(alpha)*a*a+mp.mpf(alpha2)*b*b+mp.mpf(beta)*a*b
    X3[ph]=float(abs(T2num(a,b)-pred)/abs(T2num(a,b)-1))
print("X3 rel error of the phi^2 term:",X3)
# diamond integrals (unit tau): weight 2 pi rho^2 (1/8)(rho^2/3)(c^2 + C^2 (1-c^2)) * poly(u0)
s,r,c,C,S=sp.symbols('s rho c C S',real=True)
u0=C*s+S*r*c
base=2*sp.pi*r**2*sp.Rational(1,8)*r**2/3*(c**2+C**2*(1-c**2))
def diamond(f):
    g=sp.integrate(sp.expand(base*f),(c,-1,1))
    g1=sp.integrate(sp.integrate(g,(r,0,s)),(s,0,sp.Rational(1,2)))
    g2=sp.integrate(sp.integrate(g,(r,0,1-s)),(s,sp.Rational(1,2),1))
    return sp.expand((g1+g2).subs(S**2,C**2-1))
D0=diamond(1); D2=diamond(alpha*u0**2+alpha2*C**2+beta*u0*C)
print("D0 =",D0); print("D2 =",D2)
mp.mp.dps=30
def coeffs(D):
    P=sp.Poly(sp.expand(D*(C**2-1)),C); return [(m[0],mp.mpf(sp.N(cf,40))) for m,cf in zip(P.monoms(),P.coeffs())]
fD0=coeffs(D0); fD2=coeffs(D2)
def M(n,y): return sum(comb(n,j)*mp.besselk(abs(n-2*j),y) for j in range(n+1))/mp.mpf(2)**n
def g(y,fD):
    return 4*mp.pi*sum(cf*M(n,y) for n,cf in fD)
eps=mp.mpf('0.1')
def W(poly): return lambda tau: mp.e**(-eps*mp.pi*tau**4/24)*sum(mp.mpf(cc)*(eps*mp.pi*tau**4/24)**k for k,cc in enumerate(poly))
Pstar=W(['1','-1.8','0.7',mp.mpf(-1)/15]); BD=W(['1','-9','8',mp.mpf(-4)/3])
tmax=(24*mp.mpf(200)/(mp.pi*eps))**mp.mpf(0.25)
def S(delta,Wf,power,fD):
    d=mp.mpf(delta); f=lambda tau: tau**power*Wf(tau)*g(d*tau,fD)
    return mp.quad(f,mp.linspace(0,tmax,14))
out=dict(alpha=str(alpha),alpha2=str(alpha2),beta=str(beta),X3=X3)
s0=S('1e-4',Pstar,11,fD0); out["S0_check_1e-4"]=float(s0); print("S0 check (expect ~ -10/pi=-3.1831 for unit E):",s0,flush=True)
S2={}; BD2={}
for d in ('1e-3','1e-4','1e-5','1e-6'):
    S2[d]=float(S(d,Pstar,13,fD2)); print("S2 P*",d,S2[d],flush=True)
for d in ('1e-3','1e-4'):
    BD2[d]=float(S(d,BD,13,fD2)); print("S2 BD",d,BD2[d],flush=True)
out["S2_Pstar"]=S2; out["S2_BD"]=BD2
v=[S2[d] for d in ('1e-3','1e-4','1e-5','1e-6')]; first=[v[i+1]-v[i] for i in range(3)]; second=[first[i+1]-first[i] for i in range(2)]
out["first_diff"]=first; out["second_diff"]=second
out["log_coefficient_per_decade"]=first[-1]
out["grades"]=dict(X1=bool(max(abs(x) for x in second)<0.01*min(abs(x) for x in first)),X2=bool(abs(BD2['1e-4']/BD2['1e-3'])>100),
                   X3=bool(max(X3.values())<1e-2))
json.dump(out,open("triwave2.json","w"),indent=1); print(json.dumps(out["grades"]),first,second)
