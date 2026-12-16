# SEA-T11 result and SEA-P9 status (15 Dec 2026, run after pre-registration commit 01f4a27)
Pre-registration: sea/restframe_predeclared.md (DISCLOSED NON-BLIND: bounds read before writing). Code: sea/code/restframe.py.

Input: l_grain = 2.096 l_P = 3.39e-35 m, E_grain = 0.477 E_Pl = 5.8e18 GeV, order-one coefficients.
Bounds used: LHAASO GRB 221009A (PRL 133, 071501; arXiv 2402.06009 v3) E_QG,1 > 10 E_Pl, E_QG,2 > 6e-8 E_Pl (95% CL);
rotating cavities Delta c/c ~1e-18 (Nagel et al. 2015, Nat. Commun. 6, 8174); leakage argument Collins, Perez, Sudarsky,
Urrutia, Vucetich 2004 (PRL 93, 191301; gr-qc/0403053).

| Rule | Computed | Verdict |
|---|---|---|
| (a) linear speed change at grain scale | E_grain / bound = 0.048 (excluded x21); linear would need l_grain <= 0.10 l_P | FAIL |
| (b) quadratic | E_grain / bound = 8e6; quadratic allows l_grain up to 1.7e7 l_P | PASS |
| (c) low-energy leakage | unprotected ~ alpha/pi = 2.3e-3 vs 1e-18 (excluded ~2e15) | OPEN (no protection mechanism named) |

OVERALL: the picture does NOT yet survive T11. It survives only if it FORBIDS the linear order (rule (a)) and names a
protection mechanism (rule (c)). Neither is in CORE yet. Recorded as FAIL on (a) pending the user's decision; (c) OPEN.

Energies at which knots could sense the frame (if the effect is quadratic, order one, at the grain):
- direct speed differences: only near E_grain (~6e18 GeV).
- time delays over 1 Gpc: 1 ms needs ~6e8 GeV, 1 s needs ~2e10 GeV (photons seen so far reach ~1e6 GeV).
- threshold reactions change when the violation term beats the mass term, E* ~ sqrt(m E_grain): neutrinos (0.05 eV) ~2e4 GeV,
  electrons ~5e7 GeV, protons ~2e9 GeV. Neutrinos are already observed far above their E* (IceCube, PeV) and cosmic-ray protons
  above theirs (to ~3e11 GeV): these are the next places to check against published limits (not done here).
- frame direction: our speed vs the CMB is beta = 1.23e-3, so first-order effects carry a sidereal/annual signal of that size.

SEA-P9 (preferred frame = CMB frame): ALIVE (no preferred-frame effect detected).

## T11 verdict rerun (15 Dec 22:45, after fix (a) and S25; POST-HOC fix disclosed)
Fix (a) (adopted on the user's "do all", 22:26): the calm condensate is mirror/CPT symmetric; handedness lives only in the knots
(S8). The linear (n=1) speed change is CPT-odd (dimension-5) and is therefore forbidden -> rule (a) no longer applies.
(b) quadratic: PASS (unchanged). (c) leakage: S25 names a mechanism (frictionless standoff flow below the grain, one shared
speed limit for every band) -> PASS by the letter of the rule, but NAMED, NOT DERIVED.
T11 rerun: SURVIVES, conditionally (post-hoc fix; protection not derived). See SEA-T12 (throatcheck_result.md): the surviving
quadratic order is itself pushed to |xi| << 1 in three sectors.
