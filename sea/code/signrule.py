"""SEA-T6 signrule (pre-registered) + twist-stiffness estimate (brainstorm, reported separately)."""
import math
data={"Planck+WMAP (Eskilt-Komatsu)":(0.342,0.093),"ACT DR6 (Diego-Palazuelos-Komatsu)":(0.215,0.074),"ACT+Planck joint (2026)":(0.277,0.057)}
for k,(b,s) in data.items():
    print(f"{k:36s} beta = {b:+.3f} +- {s:.3f} deg -> {b/s:.1f} sigma from zero")
b,s=data["ACT+Planck joint (2026)"]
print(f"F-local (beta = 0): off by {b/s:.1f} sigma -> {'KILLED' if b/s>5 else 'DISFAVOURED' if b/s>3 else 'CONSISTENT'} (systematics debated)")
print(f"F-kick (beta > 0): sign agrees at {b/s:.1f} sigma -> CONSISTENT")
# twist-stiffness estimate (brainstorm): theta-dot needed at T_EW with c_B = 12/79 (c_W = 1), and energy bound
YB=8.7e-11; gs=106.75; T=130.0; cB=12/79
td=YB*2*math.pi**2*gs/(45*cB)*T
rho_r=math.pi**2/30*gs*T**4
fmax=math.sqrt(2*rho_r)/td
print(f"twist turning needed at 130 GeV: {td:.2e} GeV = {td*1e6:.2f} keV")
print(f"rotation energy f^2 theta-dot^2/2 must not exceed radiation: stiffness f < {fmax:.1e} GeV (grain is 5.8e18 GeV)")
