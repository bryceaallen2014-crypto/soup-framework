# SEA-T11: grain scale vs Lorentz-violation bounds; energies where knots could sense the condensate's rest frame.
import math
E_Pl = 1.22089e19          # GeV
l_P  = 1.616255e-35        # m
E_g  = E_Pl/2.096          # grain energy (S4e)
print(f"E_grain = {E_g:.3e} GeV = {E_g/E_Pl:.3f} E_Pl ; l_grain = {2.096*l_P:.3e} m")
b1, b2 = 10*E_Pl, 6e-8*E_Pl  # LHAASO GRB 221009A 95% CL
print(f"(a) linear bound {b1:.2e} GeV ; E_grain/bound = {E_g/b1:.3f} -> {'PASS' if E_g>=b1 else 'FAIL'} "
      f"(excluded by x{b1/E_g:.0f}); max allowed l_grain if linear = {l_P*E_Pl/b1:.2e} m = {E_Pl/b1:.2f} l_P")
print(f"(b) quadratic bound {b2:.2e} GeV ; E_grain/bound = {E_g/b2:.2e} -> {'PASS' if E_g>=b2 else 'FAIL'}; "
      f"max l_grain if quadratic = {l_P*E_Pl/b2:.2e} m = {E_Pl/b2:.2e} l_P")
print(f"    allowed quadratic coefficient up to xi2 <= (E_g/b2)^2 = {(E_g/b2)**2:.1e}")
alpha=1/137.036
print(f"(c) unprotected leakage ~ alpha/pi = {alpha/math.pi:.1e} vs cavity bound 1e-18 -> excluded by ~{alpha/math.pi/1e-18:.0e}; OPEN unless protected")
# Time delays (quadratic), source at 1 Gpc, delay = (E/E_g)^2 * D/c ; GRB 221009A ~ 0.75 Gpc used for scale
D_s = 3.086e25/2.998e8     # 1 Gpc light travel time, s
for target in (1e-3, 1.0):
    E = E_g*math.sqrt(target/D_s)
    print(f"quadratic delay {target:g} s over 1 Gpc needs E ~ {E:.1e} GeV")
print(f"linear (if it existed) 1 s over 1 Gpc needs E ~ {E_g/D_s:.1e} GeV")
# Threshold crossover: violation term (E^2/E_g)^... quadratic: dE^2 ~ E^4/E_g^2 vs m^2 -> E* ~ sqrt(m E_g)
for name,m in (("neutrino 0.05 eV",5e-11),("electron",5.11e-4),("proton",0.938)):
    print(f"threshold crossover {name}: E* ~ sqrt(m E_g) = {math.sqrt(m*E_g):.1e} GeV")
print("highest cosmic rays ~3e11 GeV; LHAASO photons ~1e4-1e6 GeV")
beta=369.8e3/2.998e8
print(f"our speed vs CMB beta = {beta:.2e}; first-order frame signal ~ beta x (effect), second-order ~ beta^2 = {beta**2:.1e}")
