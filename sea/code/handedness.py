"""SEA-T5 handedness (pre-registered in sea/handedness_predeclared.md)."""
import math
eta_obs=6.1e-10; T=132.0; gs=106.75; MP=1.2209e19
m=dict(u=0.00216,d=0.00467,s=0.0934,c=1.27,b=4.18,t=172.57); J=3.08e-5
d=J*(m['t']**2-m['c']**2)*(m['t']**2-m['u']**2)*(m['c']**2-m['u']**2)*(m['b']**2-m['s']**2)*(m['b']**2-m['d']**2)*(m['s']**2-m['d']**2)/T**12
H=1.66*math.sqrt(gs)*T**2/MP
def eta_mu(mu): return 7.04*45/(12*math.pi**2*gs)*mu/T
e2=eta_mu(H)
need=eta_obs/eta_mu(1.0)   # theta-dot (GeV) needed
def grade(e): return "PASS" if e>eta_obs/10 else f"SHORT by {math.log10(eta_obs/e):.1f} orders"
print(f"O3 handed Higgs floor (SM CKM): eta ~ {d:.1e} -> {grade(d)}")
print(f"O2 expanding side, mu = H(T_sph) = {H:.2e} GeV ({H*1e9:.1e} eV): eta = {e2:.1e} -> {grade(e2)}")
print("O1 static twisted frame: eta = 0 -> EXCLUDED (CPT-even static background cannot bias equilibrium)")
print(f"C12 turning twist: needs theta-dot = {need:.2e} GeV = {need*1e9:.0f} eV during sphaleron freeze-out = {need/H:.1e} x H -> NEEDS-INPUT")
