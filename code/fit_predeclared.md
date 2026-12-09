# v156 pre-registration: "only what fits translates" (code-subspace suppression)
User's idea: only 2D information that matches the bubble's seeded pattern crosses into 3D; the rest stays untranslated.
Physics counterpart: bulk information lives in a code subspace of the boundary; a random boundary state fits with
probability 2^(bulk bits - boundary bits).
PART 1 (toy check, [[5,1,3]] perfect-tensor tree from v128-v130):
 depth 1: 1 tile, 1 bulk -> 5 boundary qubits. depth 2: root + 5 child tiles (6-leg perfect tensors), 6 bulk -> 20 boundary.
 Measure over 200 Haar-random boundary states (depth 2: 40) the mean fit fraction ||W^dag psi||^2, and the seeded fit
 fraction (root bulk qubit fixed to |0>).
 T1: means within 10% of 2^(k-n): depth1 1/16 (seeded 1/32); depth2 2^-14 (seeded 2^-15).
 T2: every seeded-fitting state decodes with root logical Z = +1 (the seed's pattern is inherited exactly) to 1e-9.
PART 2 (the real test, arithmetic): mismatch per knot from the soup's OWN numbers, candidates fixed now:
 C-a: 1D twist chain: mismatch = (knot length in links) - 1, using the generic knot size 25 grains (v112: 6 of 8 lumps) -> 2^-24.
 C-b: same with the wide family 43 grains -> 2^-42.
 C-c: same with the bare kink length 4.52 links -> 2^-3.52.
 C-d: holographic area bits of the generic knot: A/(4 l_P^2 ln2), knot diameter 25 grains = 50 l_P -> pi*25^2/ln2 bits.
 Targets: knot-bias route needs 4.4e-6 (v104); parent-spin route needs 1.1e-9 (v155).
 F1: the generic-size candidate C-a lands within a factor 10 of either target. (C-b, C-c, C-d reported; a hit there counts
     only as a look-elsewhere hint, not a pass.)
