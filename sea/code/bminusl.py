"""B - L consistency check for the turning-twist (axiogenesis-type) route: Standard Model chemical equilibrium at T ~ 130 GeV,
3 generations, one Higgs; strong + weak sphalerons and all Yukawas in equilibrium; hypercharge neutral; weak sphaleron driven by an
external source S (the turning twist). Unknowns mu_Q, mu_u, mu_d, mu_L, mu_e, mu_H (generation-universal).
Densities in units of T^2/6 per mu (fermion multiplicity g; bosons x2)."""
from fractions import Fraction as F
import sympy as sp
Q,u,d,L,e,H,S=sp.symbols('Q u d L e H S')
Ng=3
eqs=[sp.Eq(u,Q+H), sp.Eq(d,Q-H), sp.Eq(e,L-H),                        # Yukawas
     sp.Eq(Ng*(6*sp.Rational(1,6)*Q+3*sp.Rational(2,3)*u+3*sp.Rational(-1,3)*d+2*sp.Rational(-1,2)*L+1*(-1)*e)+2*2*sp.Rational(1,2)*H,0),  # Y = 0
     sp.Eq(Ng*(3*Q+L),S)]                                                 # weak sphaleron driven by the twist
B=Ng*sp.Rational(1,3)*(6*Q+3*u+3*d); Lt=Ng*(2*L+e)
for label,extra in [("B - L = 0 (H1, exact; no hidden ledger)",[sp.Eq(B-Lt,0)])]:
    sol=sp.solve(eqs+extra,[Q,u,d,L,e,H],dict=True)[0]
    Bv=sp.simplify(B.subs(sol)); Lv=sp.simplify(Lt.subs(sol))
    print(label, "-> B =",Bv,"  L =",Lv,"  B/S =",sp.nsimplify(Bv/S))
# check the undriven case reproduces the standard 28/79
D=sp.symbols('D')
sol=sp.solve([*eqs[:4],sp.Eq(Ng*(3*Q+L),0),sp.Eq(B-Lt,D)],[Q,u,d,L,e,H],dict=True)[0]
print("undriven check: B =",sp.nsimplify(sp.simplify(B.subs(sol))),"(expect 28/79 D)")
