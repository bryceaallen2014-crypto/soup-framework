# SEA-T13 result - friction across the superconducting transition (19 Dec 2026, after pre-registration commit d1661a2)
Rules (pre-registered): PASS if >= 70% of the electronic friction drop has occurred by 0.95 Tc; FAIL if <= 45% (BCS-like,
2f(Delta) removes 34% by 0.95 Tc); any FAIL in any superconductor fails T13.

| Dataset | What it shows | Verdict |
|---|---|---|
| N2 on Pb, QCM (Dayo, Alnasrallah & Krim, PRL 80, 1690, 1998) | "rapid (nearly discontinuous) drop" by ~2x at Tc (authors, arXiv cond-mat/9905264) | PASS (non-blind, disclosed); later QCM with improved cryogenics found N2 films fully pinned on Pb (Vanossi et al. review, arXiv 1712.06355) - result disputed |
| N2, H2O, He on Pb(111), QCM (Highland & Krim, PRL 96, 226107, 2006) | drop at Tc, larger for polar adsorbates; temperature shape not checked | INCONCLUSIVE (shape not available here) |
| Ne on Pb, QCM (Pierno et al., PRL 105, 016102, 2010) | "not accompanied by any change in dissipation" | INCONCLUSIVE (no electronic part to shape-test) |
| Non-contact pendulum AFM on Nb (Kisiel et al., Nature Mater. 10, 119, 2011) | friction falls ~3x below Tc; "temperature decay of Gamma ... in good agreement with BCS theory" | FAIL (gradual, BCS-like; abstract-level statement, point data not read) |

OVERALL: SEA-T13 FAILS. The Nb dataset - the cleanest, non-contact, ultrahigh-vacuum measurement - follows the gradual BCS
curve, not an abrupt coherence-onset drop. The one abrupt case (N2/Pb) is non-blind and disputed (pinning artefacts).
Consequence for S34a: "a channel closes when coherence APPEARS" is wrong as stated. What survives: electronic friction is
switched off as electrons join the merged state - in proportion to the fraction merged (two-fluid / BCS), i.e. the standard
picture.
