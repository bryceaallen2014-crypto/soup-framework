# Gyre framework: update of 11 December 2026 (code v331)

Bryce Allen

## Summary

This update reports 49 pre-registered tests (v283–v331) of the Gyre framework, a speculative model in which spacetime is a random
set of events (a causal set), light is the twist of the links between them, particles are knots, and a three-state information
layer sits on every horizon. Each test's criteria were hashed (SHA-256) and committed before computing; 23 failed and are recorded
with their diagnoses. Results are toy-level unless stated.

## What changed

1. **Flagship prediction checked against new data.** Gyre predicts the CMB polarization rotation lies on a ladder of steps of
   alpha/2 = 0.2091°, with positive sign. The joint ACT DR6 × Planck analysis (0.277° ± 0.057°) places it on the first rung at 1.2σ
   and positive at 4.9σ. Kill lines are now explicit: the ladder fails if a measurement lies more than 3σ from every rung, and is
   confirmed only at a precision of 0.02° or better.

2. **Dark energy defined.** Dark energy is recorded as the uniform tension of the 2D–3D boundary, which passes through every point of
   space as local horizons. This gives w = −1 exactly; the value is an input. Versions tied to the size of our horizon, to particle
   production, to clumping, or to fluctuations of the spacetime events at their natural size are excluded by DESI DR2, Planck and
   Pantheon+.

3. **A new prediction from discreteness.** The random events jostle photon energies. The CMB blackbody bounds the smoothing length of
   Gyre's fields to 1.2×10⁻²¹–10⁻¹⁹ m, and a PIXIE-class spectrometer would detect a spectral smear if the length lies in
   1.2–5.0×10⁻²¹ m.

4. **A new prediction for the dark-energy drift.** If DESI's hint of evolving dark energy is confirmed, the candidate mechanisms that
   fit it divide by the clumpiness of matter: S8 ≈ 0.79 if dark matter feeds the boundary tension as structure forms, ≈ 0.81 for a
   constant tension alone, and ≈ 0.83–0.84 if dark energy changes on its own. Current independent lensing (0.815–0.82) is nearest the
   constant. Euclid lensing and DESI's final data decide.

5. **Structure without sizes.** One weight on the events yields the form of both Maxwell's and Einstein's equations, and every field
   type can be stored on and read out from the horizon layer. None of these steps fixes a coupling or a mass: alpha, G, the Higgs value
   and dark energy's value remain inputs, as in the Standard Model.

## Live predictions

(1) CMB rotation on the 0.2091° ladder, positive; (2) the same rotation at reionization (LiteBIRD); (3) a rotation step in distant
radio sources; (4) twist-field scale below 7×10¹⁵ GeV; (5) open space, Ωk > 0; (6) black-hole area in steps of 4 ln 3, suppressing
tidal heating below spin ~0.9; (7) dark energy constant, w = −1; (8) CMB spectral smear from spacetime discreteness; (9) S8 decides
any dark-energy drift.

Code, pre-registrations and the claims registry: github.com/bryceaallen2014-crypto/soup-framework (release notes:
release_notes_v331.md).
