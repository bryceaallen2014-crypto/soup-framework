# v334 shed — A1 tests T1 (fission energetics) and T3 (generations as excited knots)

Pre-registered 11 Dec 2026, before computing. Design: problems/A1_knot_shedding.md.

## T1: does splitting a knot cost energy?
Faddeev-Skyrme Hopfions relaxed with knot.py's energy and gradient flow (full mode: medium stiffness + light), one grid for all:
N = 64, L = 5.5. Initial fields W = z0^a / z1^b on the degree-1 Hopf map (Hopf charge a*b), profile width 1.6 Q^0.35.
Runs: Q = 1 (1,1); Q = 2 (2,1) and (1,2); Q = 3 (3,1) and (1,3). For Q = 2, 3 the lower final energy is used.
Validity: |Q measured| within 15% of a*b; otherwise that run is recorded as invalid and excluded.
- C1 (concavity): PASS if E(2) < 2 E(1) AND E(3) < E(1) + E(2). Then a mother knot never sheds on its own; shedding needs
  outside work (expansion stretching). FAIL means fission is free and A1's consequence 1 is wrong.
- C2 (scaling): fit E = c Q^p over Q = 1-3; PASS if 0.65 <= p <= 0.85 (Vakulenko-Kapitanski Q^(3/4) behaviour).
- Reported: work needed per shed Q = 1 daughter, n E(1) - E(n), in units of E(1).

## T3: can the muon and tau be excited states of the Q = 1 knot?
Required mass ratios 206.8 and 3477.
- G1 (stability bound): an excited Q = 1 knot with energy above E(1) + 2 E(1) can emit a knot-antiknot pair (Q = +1, -1, energy
  2 E(1) at rest, from T1). PASS for the generation idea only if a ratio >= 207 is below this threshold, i.e. never: the bound gives
  ratio <= 3. Cross-check with data: such a heavy excited knot would decay mainly by pair emission (mu -> e e e), measured
  branching < 1e-12 (SINDRUM). FAIL for the generation idea is expected.
- G2 (semiclassical consistency): an excitation h-bar omega = 206 E(1) means the quantum of vibration is 206 times the classical
  energy of the object, so the knot is no longer a classical soliton. Recorded as consistency check.
- Reported only: the breathing-mode stiffness from the Derrick scaling of the relaxed Q = 1 field
  (d2E/dlambda2 = 2 E4, linear kinetic metric of the scaling mode), omega_breathe in soliton units.

Outcome wording: A1 "masses from shedding" survives only if C1 FAILS or G1 passes. No criterion will be changed after computing.
