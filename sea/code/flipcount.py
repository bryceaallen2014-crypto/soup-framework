"""Bulk-flip rule (S62): n = 3(B-L) = thirds of a turn. n mod 3 = colour grouping (triality), n mod 2 = half flip. Paper check, not blind."""
import numpy as np
P=[# name, n=3(B-L), triality, 2*spin
("quark (u,d)",1,1,1),("antiquark",-1,2,1),("charged lepton",-3,0,1),("neutrino (L and R)",-3,0,1),("photon",0,0,2),("gluon",0,0,2),("W, Z",0,0,2),
("Higgs",0,0,0),("graviton",0,0,4),("proton/neutron",3,0,1),("Delta",3,0,3),("pion",0,0,0),("hydrogen-1 atom",0,0,0),("deuteron",6,0,2),("helium-3 nucleus",9,0,1),
("P12 leptoquark (from q+l)",-2,1,0),("P12 octet (from d + leptoquark)",3,0,1),("P12 triplet scalar",0,0,0),("P12 heavy quark doublet",1,1,1)]
for n,k,t,s in P: print(f"{n:34s} n={k:3d} colour {'ok' if k%3==t else 'BAD'}  flip {'ok' if k%2==s%2 else 'BAD'}")
print("would break it: neutralino/gluino n=0 spin 1/2:", "BAD" if 0%2!=1 else "ok","| squark n=1 spin 0:","BAD" if 1%2!=0 else "ok")
# --- Majorana leak from SEA-P12 (Weyl octet + leptoquark): order-of-magnitude two-loop size, g = product of the two couplings
mb=2.4; loop=(16*np.pi**2)**2; R=[]
for Mf in np.geomspace(2.5e3,2e4,15):
  for Mp in np.geomspace(1e8,7e8,15):
    tau1=0.3*(Mp/7e8)**4*(2e3/Mf)**5            # s at g=1, scaled from r4unify_result.md
    for tau in np.geomspace(1e-7,0.3,30):       # registered lifetime window
      g2=tau1/tau
      if g2>1: continue
      for fac in (1,10): R.append((fac*g2*mb**2*Mf/loop/Mp**2*1e9,))
R=np.array(R)[:,0]; print("Majorana mass leak (eV): %.1e to %.1e"%(R.min(),R.max()))
for m in (3.6e-4,8.6e-3,5e-2): print("  Dirac mass %.1e eV -> pair splitting dm2 %.0e to %.0e eV2"%(m,2*m*R.min(),2*m*R.max()))
print("solar limit ~1e-12 eV2; share of scanned points below it (m=8.6e-3): %.2f"%np.mean(2*8.6e-3*R<1e-12))
