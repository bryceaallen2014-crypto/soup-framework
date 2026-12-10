# S3D brainstorm: what stops 3D knots collapsing? (paper, 2026-12-09 11:20)

## Constraint (Derrick's scaling argument)
Shrink a static 3D texture by a factor L: gradient (stiffness) energy scales as L, potential energy as L^3, so both fall
as L -> 0 and the texture collapses (v178). Something must grow as the knot shrinks, e.g. a term scaling as 1/L.

## Candidates and kill tests
1. **One-bit floor (grain size).** Collapse stops at one grain, but at that size the texture slips through the grid and
   unwinds: v178 shows exactly this (energy -> ~0, twist lost). FAIL (already observed).
2. **Quantum jiggle (zero-point pressure).** Dimensionally right (a one-loop energy ~ hbar c / L), but its sign is not
   guaranteed; published one-loop estimates for the closely related Skyrme model come out negative (they lower the
   energy), which would not stop collapse. INDETERMINATE, leaning fail; a full fluctuation calculation would be needed.
3. **The gyre's own light energy (Faddeev-Skyrme term).** Not a new ingredient: in Ranada's topological electromagnetism
   the light field of a knotted texture is F_ij = n . (d_i n x d_j n), and its energy is exactly the Faddeev-Skyrme term,
   which scales as 1/L. Light pushes outward (on its own it spreads), stiffness pulls inward (on its own it collapses);
   together they balance (Derrick: at the minimum the two energies are equal). The gyre already has this model:
   knot/knot.py (4 Dec) gives a stable Q = 1 Hopfion, E = 1.2039 (published 1.204), rms size 1.40 sqrt(c4/c2).
   PASS on paper.
   - Why v178 collapsed: the 1D chain has no light term (F_ij vanishes in 1D), and the PR1 model copied only the chain's
     stiffness and gap into 3D. Diagnosis of v178 refined: missing ingredient = the light energy, which the gyre has.
   - The one number to fix: the light-to-stiffness ratio c4/c2 (it sets the knot size). Proposed rule, fixed by an existing
     gyre number: the 3D knot's rms radius equals the 1D chain knot width sqrt(K/U) = 4.52 grains, giving
     c4/c2 = (4.52/1.40)^2 = 10.4 grain^2. Caveat: matching "rms radius" to "chain width" is a definitional choice
     (could shift c4/c2 by a factor ~2); must be registered before use.
   - Deeper route (later): c4 from the light field's normalization (the electromagnetic coupling) and c2 from the
     stiffness, once the gyre's energy unit U is tied to hbar c / grain (the same missing conversion as in the gravity
     derivation).

## Result
S3D resolved on paper by candidate 3: the stabilizer is the gyre's own light energy. Next: register the c4/c2 rule,
then use it in A1 (shedding from a mother knot) and R1 (light in 3D); PR1 could be reopened as variant 2 with the light term.
