# v187 pre-registration: bigger box + Hopf-type handedness (variant 2 of 3 for the knot-count test)
Date 2026-12-09. Chosen by Claude (user delegated: "work on this yourself").
Change from v186 (diagnosis: box too small; handedness measure not topological):
- Box 16 wavelengths, 256^3, 16 points per wavelength. Same wave model (plane waves |k| fixed, random directions/phases,
  circular polarisation, helicity +1 with probability (1+eps)/2). eps = 0, +1, -1; 2 seeds each.
- Threads of TWO components: psi_a = E_z and psi_b = E_x. In Ranada's construction a Hopf knot is two LINKED families of
  such nodal lines; the sign of their linking is the knot's hand (sign of Hopf charge).
Scale check: wavelength resolved by 16 points; closed loops up to ~16 wavelengths across can close inside the box
(v186 max was 2.6); expected ~8x more crossings (~4e5 per component) -> Python tracing a few minutes per run.
Measured: knot determinant of closed loops (both components; loops > 8000 points skipped and counted);
signed linking number L_ab between every closed a-loop and closed b-loop with overlapping bounding boxes.
PASS A': at least one non-trivial knot (det > 1) among all closed loops in the eps = 0 runs.
PASS C': total signed linking per run: eps = +1 and eps = -1 runs give opposite mean signs, each at least 2 standard errors
from zero (standard error from the per-pair spread), and eps = 0 within 2 standard errors of zero.
Expectation stated now: A' likely pass (longer loops); C' uncertain (if the twist is real at the knot level, pass).
