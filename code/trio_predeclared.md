# Reduce / Expel / Cancel: three field-based locks — pre-declared (2026-12-07)
Picture (Bryce): maybe the lock is LESS field, not more: field reduced at the knot, expelled to a surface like a
superconductor, or fields cancelling each other out.

## A. Reduce (Casimir-like squeeze), in the ice sea (diamond, 1728 nodes)
A knot body = a region whose bond arrows are frozen (no jiggling there). Its cost = entropy lost by the rest of the sea,
measured exactly by the chain rule: freeze bonds one at a time; cost += -ln p_k, p_k = probability the next bond already
holds its frozen value given the earlier ones (loop-move Monte Carlo on unfrozen bonds only). Units: kT ("jiggle").
Shapes: balls of radius 1.5, 2.5, 3.5 and a straight tube (radius 1.5) of lengths 4, 8, 12 (bond-length units ~ a).
A1 Squeeze exists: cost rises with size for both shapes (strictly increasing). Expected PASS (freezing always costs).
A2 Squeeze vs untying: cost per frozen bond. If it is ~constant (cost ~ volume) the sea squeezes but does NOT resist
   untying at fixed size. Scored: "volume-like" if per-bond cost varies < 25% across sizes, else "shape-dependent".
A3 Proton: cost of the radius-3.5 ball >= 150 kT? Reported; caveat: only resists loosening, not untying.
Boyer sphere-vs-tube sign: not resolvable at this size; reported only (equal-bond-count comparison), not scored.

## B. Expel (superconductor / conductor), in the ice sea with charges allowed
Charge cost J*Q^2/4 per node, T=1. Ball of radius 7 = "condensed" region (J=0.5: charges abundant); outside J=6 (rare).
A charge +2 is pinned at the centre. Moves: single bond flips (Metropolis) + charge-preserving loop moves.
Measure Q_enc(r) = net charge within radius r (field flux through a sphere of radius r, Gauss's law).
B1 Screened inside: Q_enc averaged over r in [3,5] <= 0.3 x 2.
B2 Pushed to the surface: Q_enc at r in [8.5,10] >= 0.7 x 2 (the compensating charge sits at the ball's surface,
   so the field reappears outside - like a conductor / Meissner skin).
B3 Control (no condensed ball, J=6 everywhere): Q_enc averaged over r in [3,5] >= 0.6 x 2.

## C. Cancel (colour-style confinement), Z3 gauge sea on a 12^3 cubic lattice
Three charges of Z3 cancel (1+1+1 = 0 mod 3), like red+green+blue. Heat-bath Monte Carlo, beta in {0.3,0.5,0.7,1.0,1.5}.
Cost of pulling a charge out measured by Wilson loops, Creutz ratio chi(3,3) = string tension (cost per unit distance).
C1 Lock phase exists: some beta has chi(3,3) >= 0.05 (cost keeps rising with distance).
C2 No-lock phase exists: some beta has chi(3,3) <= 0.01 (cost levels off).
C3 Our ice sea (U(1), deconfined charges in v80) is in the no-lock phase for its own charges: stated now, from v80/v90.
Proton caveat declared now: confinement locks a quark INSIDE the proton; it does not stop the whole neutral trio from
decaying. That needs a separate conserved count.
