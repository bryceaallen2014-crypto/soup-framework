# EX2: dark energy as the lag of a bunched, nearly incompressible medium (user idea, 11 Dec 2026 14:36)
User: "if our particles produce negative pressure when the medium moves out of the way for them, maybe dark energy is the reverse
process, in regions where what should be an incompressible medium bunches up due to gravity or electromagnetism and can't get out of
the way in time." Design note (user option 2, 14:40): equations, sign check, kill tests. No fitting yet.

## 1. Picture
- The medium is nearly incompressible. Gravity (and electromagnetism) drags it toward clumps faster than it can flow back.
- Clumps: medium squeezed, positive pressure. Voids: medium stretched, tension = negative pressure. Voids fill most of the volume.
- Lag: the medium relaxes with a finite time tau ("can't get out of the way in time").
- Link to earlier work: the 3-4 Dec flagship fit drove dark energy with the collapsed fraction of matter and needed an intrinsic
  relaxation time of ~3 Gyr (Hubble friction failed): delta chi2 -14.1 vs constant on full Planck + growth (README_HANDOFF steps 3-7).
  EX2 is a candidate MECHANISM for that rule. It is also close to backreaction / timescape cosmology (Buchert; Wiltshire).

## 2. Sign check: static bunching gives NOTHING (a theorem)
For any stationary, self-contained system the volume-averaged stress vanishes (von Laue's theorem; the tensor virial theorem):
  Int T^ij dV = (1/2) d^2/dt^2 Int T^00 x^i x^j dV.
Its trace gives the mean pressure of a region of volume V:
  p_mean = (1 / 6V) d^2 I / dt^2,   I = Int (energy density) r^2 dV  (the medium's "spread").
- Static bunching: I constant, p_mean = 0. Squeezed clumps and stretched voids cancel EXACTLY. The user's void-tension picture is
  right locally, but averages to zero.
- So the lag is not a detail - it is the whole effect. Net pressure exists only while the medium is still moving.
- Newtonian backreaction also vanishes globally for a periodic universe (Buchert-Ehlers 1997): any net effect must come from the
  medium's own dynamics (or relativity), not from Newtonian clumping alone.

## 3. What the lag gives
Medium dragged toward clumps lowers its spread: I_medium ~ I0 - A f(t), with f the collapsed fraction and A the medium energy moved
times its displacement squared. Then
  p_DE(t) = -(A / 6V) d^2 f / dt^2   (instant response);   with a lag: replace f by f_lag = f convolved with e^{-t/tau}/tau.
  rho_DE from energy conservation: d rho_DE / dt = -3H (rho_DE + p_DE).
- Sign: NEGATIVE pressure (acceleration) while the medium's inflow toward clumps is SPEEDING UP (f_lag'' > 0);
  POSITIVE (deceleration) while it slows (f_lag'' < 0).
- Risk: today structure growth is slowing (f'' < 0), which gives the WRONG sign unless the lag shifts the accelerating phase of
  collapse (z ~ 1-3) into the present. tau ~ 3 Gyr (the old flagship's value) is roughly the delay that would be needed.

## 4. Size
Collapse speeds are v ~ 1e-3 c, so p ~ (energy moved) x (v/c)^2 per unit volume. Matching rho_DE ~ 0.7 rho_crit needs the medium
energy moved to be ~1e5 - 1e6 rho_crit. That medium energy must NOT gravitate when the medium is at rest. Gyre already assumes this
(Step 5: q-theory, Klinkhamer-Volovik - an equilibrated medium relaxes to zero gravitating energy); here only its disturbances do.
This matches the user's "held very tightly, energetic in nature".

## 5. Kill tests (in order)
- K1 (sign, decisive): compute f(t) for haloes above ~1e8 Msun (Press-Schechter / Sheth-Tormen) and p_DE(t) with lag tau. Is there a
  tau for which p_DE < 0 today and rho_DE ends with w ~ -1 within today's limits? If no tau gives acceleration now, EX2 dies.
- K2 (fit): with the derived driver (f'' with lag, two numbers A and tau), on identical data (DESI DR2 + Planck + Pantheon+, as v283),
  head-to-head with QCD (v283, -7.89) and particle-making rate (v310, -7.61).
- K3 (environment): void interiors expand slightly faster than average; predict the size and compare with void-expansion data.
- K4 (growth): the medium exchanging energy with clumps should shift structure growth (old fit: S8 ~ 0.79); check against lensing.
## Recorded limits
Flat-space virial theorem applied to cosmological cells; medium energy and drag coefficient not derived (one amplitude A); collapse
mass threshold is a choice; relativistic corrections not included.

## v311 (pre-registered, code/bunchsign_predeclared.md, SHA on file; code/bunchsign.py, bunchsign.json): K1 sign test - FAIL
Collapsed fraction (Press-Schechter, haloes > 1e8 Msun/h), lag tau 0.1 - 20 Gyr, pressure p = -A f_lag'' (virial theorem).
- K1a FAIL: f_lag'' < 0 today for EVERY tau and every mass threshold tried (sigma0 3, 5.69, 8): with the medium dragged INTO clumps
  (A > 0) the pressure today is positive - it slows the expansion. No lag rescues the sign: smoothing a curve that has been bending
  over for ~10 Gyr cannot make it bend upward now.
- K1b not reached. Dark energy built this way also changes sign within z <= 3 for every tau.
- Reported, not graded: the REVERSED sign (A < 0: the medium pushed OUT of clumps into voids) does accelerate today, with
  w0 = -0.92 (tau 5 Gyr) or -1.20 (tau 7 Gyr), but dark energy then turns negative beyond z ~ 0.8 - 1 (rho(z=1)/rho(0) = -0.95 at
  tau 5). That is the user's first statement ("particles produce negative pressure when the medium moves out of the way"), not EX2.
Reading: EX2 as written (bunching + lag) is dead. Its sign is set by how collapse is changing NOW, and collapse has been slowing for
billions of years. The old flagship's collapsed-fraction rule worked as a spring driven by f itself, not by the virial pressure; it
has no virial derivation.

## v312 (pre-registered, code/pushout_predeclared.md, SHA on file; code/pushout.py, pushout.json): medium pushed OUT - FAIL
- B1 FAIL, killed: all dark energy from the pushed-out medium is excluded at every lag: best delta chi2 +618 vs LambdaCDM (tau 2 Gyr);
  dark energy goes strongly negative before z ~ 1.5 (-3.9 x today's at z 2), which the CMB and BAO distances reject. Lags >= 12 Gyr
  make the expansion rate imaginary (dark energy below minus matter).
- B2 FAIL as worded: a constant floor plus a SMALL pushed-out part fits well - delta chi2 -7.31 (tau 2 Gyr), close to QCD (-7.89) and
  particle-making (-7.61) - but the pushed-out share is only 0.076, under the pre-set 0.1 bar.
Reading: the medium-moves-out picture can only be a ~5-8% ripple on a constant. That ripple is the same feature the data reward in
every model here (dark energy slightly larger around z ~ 0.5); three different mechanisms fit it equally (QCD, particle-making rate,
small pushed-out ripple), so the data do not single out a mechanism. EX2 closed in both directions pending the user.

## CLOSED (user, 11 Dec 2026 15:53)
Bunched medium excluded in both directions (v311 wrong sign today; v312 pure version +618, only a ~5-8% ripple). Dark energy recorded as
the uniform boundary tension (constant, w = -1, input; v313).
