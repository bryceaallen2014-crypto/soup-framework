# v296 pre-registration: an axis inherited from a spinning parent black hole (user image: polar discs fading after resolution)
Filed 10 Dec 2026 (22:50 CST) before computing. Option 1 after the image detail (snowglobe.md, 22:39).

## Data (read before filing): Saadeh et al. 2016 (PRL 117, 131302; Planck T+P): (sigma_V/H)_0 < 4.7e-11 (vector/vorticity, 95%);
## weakest mode (sigma_T,reg/H)_0 < 1.0e-6 (95%); anisotropic expansion disfavoured 121 000:1.

## A1 inherited shear (computed in code/parentspin.py)
Initial shear at the start of our bubble (curvature-dominated, Omega_k,i = 1): (sigma/H)_i = a* in {0.1, 1} (parent spin parameter).
Inflation: sigma/H x e^{-3N}, Omega_k x e^{-2N}. After inflation (instant reheating at T_rh, radiation -> matter -> Lambda; sigma ~ a^-3):
Omega_k grows by G, sigma/H changes by D (both computed from the background H(a)). N fixed by today's Omega_k,0 (0.0018 hint and
1e-4 floor): e^{-2N} = Omega_k,0 / (G Omega_k,i). Then (sigma/H)_0 = a* e^{-3N} D.
EXCLUDED if (sigma/H)_0 > 4.7e-11 for a* = 1 at any T_rh in {5e10, 1e15} GeV. Expectation: NOT excluded and undetectable
(~1e-80 or smaller): inflation's no-hair erases the axis - matching the image's "fade at full resolution", but leaving nothing to test.
## A2 can the parent's spin pick the twist-slip sense (v287's sign rule)? (symmetry, fixed now)
Slip sense = sign of thetadot: parity-odd, time-reversal-even. Spin J: parity-even, time-odd -> no pseudoscalar from J alone (J^2 is a
true scalar). J.v (spin along infall velocity v: parity-odd, time-odd x time-odd = even) has the right symmetry. Verdict fixed now:
spin alone CANNOT pick the sense; infall helicity J.v CAN - but its sign is random across parents, so no prediction of the sign.
## Verdict rule
If A1 not excluded and undetectable: the inherited-axis reading is allowed, untestable; the fading lights = inflation erasing it.
A2 recorded as a symmetry statement.
