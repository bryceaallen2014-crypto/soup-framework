# Pre-registration: SEA-T13 - friction across the superconducting transition
Written 19 Dec 2026, 00:10 CT, BEFORE reading any superconducting-friction dataset beyond the 1998 abstract-level facts below.
Hashed in code/soup_predictions_SHA256.txt.

## Claim tested (S34a, proposed): friction = open ghost-exchange channels x energy each can make real; a channel closes when
## electrons MERGE into one shared dip (coherence), not as the BCS gap grows.

## Prediction
The ELECTRONIC part of sliding/non-contact friction on a metal drops ABRUPTLY at Tc: at least 70% of the total electronic
drop (from its value just above Tc to its low-temperature value) has occurred by T = 0.95 Tc.
Baseline it is tested against: quasiparticle-limited (BCS-like) dissipation ~ 2 f(Delta(T)), which has removed only 34% of the
electronic friction by 0.95 Tc (47% by 0.90 Tc) - computed 19 Dec from the BCS gap interpolation before any data were read.

## Verdict rules (per dataset; "dataset" = one material, one technique, published temperature dependence)
- PASS: >= 70% of the electronic drop by 0.95 Tc.
- FAIL: <= 45% by 0.95 Tc (consistent with the gradual BCS-like curve).
- INCONCLUSIVE: between, or the paper gives too few points near Tc to tell.
OVERALL: T13 passes only if every usable dataset PASSES; any FAIL in any superconductor fails T13 (the claim says the shape is
the same across superconductors).

## Disclosure (non-blind elements)
- Known before writing: Dayo, Alnasrallah & Krim (PRL 1998), N2 on Pb, QCM: friction dropped "abruptly" by ~2x at Tc
  (abstract and commentary only; points near Tc not yet examined). Its verdict is therefore partly non-blind.
- Vague, UNCHECKED memory: a non-contact pendulum-AFM study on niobium (Kisiel et al., ~2011) may have reported a decline
  following BCS theory. Not read before writing. If confirmed, it is a FAIL under these rules.
