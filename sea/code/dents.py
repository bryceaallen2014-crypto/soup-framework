"""Creases dent both sides (S68): can dents POP through or threads FLIP? Order-of-magnitude, paper sizes, not blind."""
hb=6.58e-25; L6=2.5e-5; G=5.8e18          # GeV s; hadronic size (GeV^6) for a six-quark operator, rough; grain
M=(L6/(hb/4.7e8))**.2; print('neutron pop-through: today limit 4.7e8 s -> popping scale M > %.1e GeV'%M)
for T in (2e13,1e14,4e14):
    m=(T**9/1.4e-18)**.1; print('  matter from a burst at %.0e GeV survives only if M > %.1e GeV -> pop time > %.0e s'%(T,m,hb/(L6/m**5)))
v=174.; mm=v*v/G*1e9; print('thread flip at the grain, strength 1: Majorana mass %.1e eV, pair splitting (m=8.6e-3 eV) %.0e eV2 vs solar limit 1e-12 -> too big by %.0e'%(mm,2*8.6e-3*mm,2*8.6e-3*mm/1e-12))
