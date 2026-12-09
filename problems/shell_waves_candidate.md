# Candidate: knots = knotted dark threads in the shell's standing wave field (9 Dec)
User idea: bits on the bubble's shell point inward; waves from many angles collide; knots form where they interfere. Throats probably not needed.
Literature: random optical fields contain closed, sometimes knotted, vortex lines (O'Holleran, Dennis, Padgett 2008; Dennis et al. 2010; Taylor & Dennis 2016). Knot size is about the wavelength.
Status: candidate only (moratorium: needs a failable prediction before adoption).

## User decision: shell handedness is random
Paper check (matter vs antimatter):
- With random handedness, left and right knots appear equally on average. The imbalance from chance alone is ~1/sqrt(N).
- Global: N ~ 1e89 (early pairs, about the photon count) gives 3e-45, against the needed ~6e-10. FAIL by 35 orders.
- Patchy: 1/sqrt(N) = 6e-10 needs patches of ~3e18 knots, but each patch picks its sign at random, which gives matter and antimatter domains. No antimatter domains are seen within the observable universe (Cohen, De Rujula, Glashow 1998). FAIL.
- Consequence: the matter excess cannot come from the shell. Another source is needed (Sakharov conditions: baryon-number change, CP violation, out of equilibrium). Possible inside-bubble sources are ordinary physics (principle 1): electroweak or leptogenesis-type CP violation in the knot dynamics.
- Not a kill of the candidate; it removes one prediction it could have made.

Remaining failable predictions: knots need a steady shell pattern (stability test); knot size tracks the shell wavelength (wavelength test, R4).

## User decision revised (16:33): the bits are twisted one way
- A fully one-handed shell makes only one hand of knot, but antimatter exists (pair creation inside the bubble). So the twist must be a tiny bias, about 1e-9. Unless derived, that is a fitted number.
- Coincidence (FLAGGED, not evidence; many combinations were possible): sqrt(a/L) = 4e-10 (proton) to 9e-12 (electron), against eta = 6.1e-10.
- Possible link (unproven): a handed shell could be the reason the weak force acts only on left-handed particles (parity violation).
- Failable prediction regained: a handed shell should rotate the polarisation of light by the same sign across the whole sky (isotropic cosmic birefringence). Data: ACT DR6 beta = 0.215 +- 0.074 deg; joint ACT+Planck 0.277 +- 0.057 deg (4.8 sigma, systematics still debated). The soup must predict the angle and its sign, not fit them. FAIL if beta -> 0 with better calibration, or if the soup's predicted angle disagrees.

## v184 twist-size test (pre-registered, code/twist_size_predeclared.md): FAIL
- M1 (handed medium): with eps = eta the rotation would be ~4e20 rad. To get 0.277 deg it needs eps ~ 7e-33, which is 23 orders below eta. Also beta ~ nu, but Planck data give n = -0.35 +0.48/-0.47 (Eskilt 2022), so n = 1 is disfavoured at ~2.8 sigma. FAIL twice.
- M2 (geometric, frequency independent): eps = 4.8e-3 rad from beta, against eta = 6.1e-10. Ratio 8e6. FAIL.
- Post hoc coincidence (FLAGGED, five powers were tried): beta^4 = 5.5e-10, close to eta = 6.1e-10. Not evidence. It would count only if a derivation gives the fourth power before checking.
- Consequence: one plain twist number cannot give both. Either the rotation and the matter excess come from different sources, or the link between them has to be derived (e.g. a fourth power from four-fold knot formation).

## v185 deriving the power (fix 2, variant 2 of 3): FAIL
- S1 symmetry: antiparticle = mirror knot (soup rule), so flipping the shell twist must flip the matter excess. eta must be odd in eps. eps^4 is even: a mirrored shell would give the SAME matter excess, which contradicts the rule. The beta^4 ~ eta coincidence is ruled out by symmetry.
- S3 odd powers: beta^3 = 1.1e-7 (185x too big), beta^5 = 2.6e-12 (230x too small). No odd power within a factor 10. FAIL.
- S2 not needed after S1/S3; no formation count tried.
- Result: the CMB rotation angle and the matter excess cannot be one twist raised to a power. One variant left for this link.

## v186 knot-count simulation (pre-registered, code/knotcount_predeclared.md): FAIL (A and C), B pass
- 9 runs (eps = 0, +1, -1; 3 seeds), 762 waves each, box 8 wavelengths, 128^3. About 50k thread crossings per run. Most thread length is in a few huge lines that wrap the box (excluded); 41-55 closed loops per run.
- (A) Knots: 0 of 437 closed loops non-trivial (detector checked: trefoil det = 3). FAIL.
- (B) Size: median radius 0.35-0.38 wavelengths, largest 2.6. PASS.
- (C) Handedness: mean writhe +0.010 +- 0.017 (eps 0), -0.006 +- 0.018 (eps +1), -0.004 +- 0.022 (eps -1). No signal. FAIL.
- Diagnosis: the scale check was wrong about where knots live. Small closed loops are almost all unknotted; knotting in random waves sits in long loops (Taylor & Dennis 2016), which the 8-wavelength box cuts off by wrapping. The handedness test used one field component (E_z) and small loops; chirality may need a helicity-sensitive measure.

## v187 bigger box + linking (pre-registered, code/knotcount2_predeclared.md; variant 2 of 3): FAIL
- 6 runs, 256^3, 16-wavelength box, ~3,200 waves; ~380-420 closed loops per component per run (~4,700 closed loops total).
- Disclosed changes after pre-registration: loops shorter than 24 steps skipped (no cubic-lattice knot is shorter);
  pyknotid's simplifier crashed on some curves in the eps=+1 runs, so the detector retries from rotated viewpoints (no loop was finally skipped).
- A': 1 knot found (a trefoil, radius 3.1 wavelengths, ~200 wavelengths long), in an eps = +1 run. None in eps = 0 runs. FAIL as pre-registered; knots exist but ~1 per 5,000 closed loops.
- C': mean linking per linked pair: eps 0: +0.18 +- 0.12; eps +1: +0.01 +- 0.13; eps -1: +0.36 +- 0.28. No sign flip with the twist. FAIL.
- Diagnosis: nodal lines of single Cartesian components depend on the chosen axes; the twist of a light field lives in its full polarisation pattern (C-lines), which these lines don't track. But the main lesson is stronger: linear colliding waves make knots only rarely and they are not self-holding.

## Conclusion (Claude, 2026-12-09, under the user's delegation)
Shell waves alone do not make particles. Knots appear (1 in ~5,000 loops) but are rare, unbiased and unstable in a linear field.
The stable knot remains the nonlinear soliton of CORE_MODEL (stiffness + light term). Shell waves may SEED knots (supply twist and energy),
but cannot replace the soliton. Candidate status: PARKED (not supported). Variant 3 (C-line linking) kept in reserve.
Kept from this line: throats are not needed; the hologram counting rule (v183) stands on its own; twist -> CMB rotation remains an open,
testable idea that needs a derived angle; the matter excess goes to ordinary physics.
