# v289 pre-registration: are glueballs knots? Faddeev-Skyrme knot energies vs the lattice SU(3) glueball spectrum
Filed 10 Dec 2026 (20:55 CST) before computing. User chose option 1 after the Yang-Mills mass gap discussion.
Not a mass-gap proof (no rigorous content); a failable physics comparison of RATIOS (the knot model's absolute scale is not fixed).

## Data (read before filing, disclosed)
Knots: Sutcliffe 2007 (arXiv 0705.1468) Table 2, minimal energies Q = 1-4: 1.204, 1.967, 2.754, 3.445 (Gyre's knot/knot.py
reproduces 1.204). Q >= 5 not used (not read from a verified table).
Glueballs: Athenodorou & Teper 2020 (arXiv 2007.06422) Table 17, continuum M/sqrt(sigma): 0++ 3.405(21); 2++ 4.894(22);
0-+ 5.276(45); 0++* 5.855(41); 1+- 6.065(40); 2-+ 6.32(9); 2++* 6.788(40); 3+- 7.27(12); 0-+* 7.29(13).
Prior art: Faddeev & Niemi (knots as glueballs); Buniy & Kephart 2002-2005 (tight-knot lengths matched by hand to f_J states).

## Mapping rules (fixed now) and criteria
- G1 (primary, the Faddeev-Niemi reading: each Hopf sector's ground knot is a scalar glueball; Q = 1 <-> 0++, Q = 2 <-> 0++*):
  E2/E1 vs M(0++*)/M(0++). PASS if within 10%. Expectation: PASS (~5%).
- G2 (no hand-matching: k-th lightest knot <-> k-th lightest glueball of any J^PC, k = 1..4): PASS if all three ratios within 15%.
  Expectation: FAIL - one knot per Hopf charge is far sparser than the glueball spectrum.
- G3 (state count below twice the gap): ground knots with E < 2 E1 vs lattice states with M < 2 M(0++). PASS if counts agree within
  a factor 2. Expectation: FAIL (about 2 vs 7). Knot rotational/vibrational excitations are not computed (would add states).
- G4 (look-elsewhere control, stated now): G1's knot ratio is essentially the generic E ~ Q^(3/4) scaling (2^(3/4) = 1.68); a first
  radial scalar excitation at 1.5-2.0 x the ground state is generic in many models. A G1 pass therefore counts as WEAK.
- Overall: the knot picture "explains" the gap only if G2 or G3 pass. No absolute gap is predicted (knot scale f/e is free).

## Recorded limits
Classical knots only (no quantization of spin/excitations); the Faddeev-Skyrme model is an effective model of SU(2) Yang-Mills at best
(Faddeev-Niemi decomposition), compared here with SU(3); Hopf charge is not a conserved quantum number of Yang-Mills.
