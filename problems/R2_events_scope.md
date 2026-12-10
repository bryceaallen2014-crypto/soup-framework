# Scope: an ice rule / Gauss law on random SPACETIME events (10 Dec 2026, literature, no test)
Context: v235-v237 built charges and light on random points in SPACE; v238d showed the averaged light operator on random EVENTS is
Lorentz invariant. Missing: the charge structure (compact links, ice rule, Gauss law) on events, where there are no time slices.

## What exists
- Sverdlov (2008, arXiv:0807.2066): SU(n) gauge fields on a causal set via holonomies on causally related pairs.
- Sverdlov (2018, arXiv:1805.08064): Maxwell Lagrangian living on causal-set edges (links). Holonomies are real numbers (not compact),
  no Gauss law or charge structure, and the author admits residual frame dependence removed by an artificial coefficient tuning.
- Random-lattice gauge theory (Christ-Friedberg-Lee 1982): Wilson action on triangles of a random lattice - but in Euclidean
  space, so it says nothing about boosts.
- Known obstruction (Dowker-Henson-Sorkin; Bombelli-Henson-Sorkin 2006 theorem): Lorentz-invariant discreteness forces every event to
  have INFINITELY many nearest links. Not found anywhere: a compact (angle-valued) gauge theory, ice rule or Gauss law on a causal set.

## Consequences for the Gyre model
1. A per-event ice rule like v236 ("net flow over the event's links = 0") is ill-defined: each event has infinitely many links.
   Ways round it: (a) sparse integer currents - flows nonzero on finitely many links per event, i.e. charged worldlines as chains;
   (b) do not impose Gauss's law by hand at all.
2. Route (b) is the covariant one and looks right: in a path integral, Gauss's law and charge conservation are not extra rules -
   they FOLLOW from gauge invariance of the action. The ice rule of v236 is the Hamiltonian (time-sliced) face of a compact U(1)
   gauge theory. So the event version of the ice rule = a gauge-invariant action for compact link angles on the causal set.
   Charge quantization then comes from compactness (as v235 G4 showed for monopoles), not from slices.
3. The open technical problem becomes sharp: an order-only, gauge-invariant "plaquette" action whose average is Maxwell's.
   Natural candidate: sum over causal triangles x < y < z of w(counts) (1 - cos Phi_xyz), Phi = holonomy x->y->z minus x->z.
   For a constant field, the triangle flux is Phi = (1/2) F_mn u^m w^n; averaged over a Lorentz-invariant sprinkling the result can
   only be a F_mn F^mn + b F_mn F~^mn. A parity-symmetric sprinkling gives b = 0 - so the theta-slip behind 0.209 deg cannot come
   from the grains' average and must be the global slip (A') already assumed. Good: consistent.
   The danger is the same as for light: the average runs over the infinite hyperboloid of near-null triangles and may diverge.
   For the scalar this is cured by Benincasa-Dowker's alternating-sign count weights; whether a triangle analogue cures it for
   the gauge field is UNKNOWN and is the test to run.

## Proposed next test (to pre-register as v240)
Exact Poisson average (v238d technique) of a BD-type triangle action for a constant field F: does it (T1) converge with
damping -> 0, (T2) depend only on the invariants (same for a purely electric field and its boosted versions), and (T3) give the
Maxwell sign and E^2 - B^2 structure (electric and magnetic fields with opposite sign, equal size)?
