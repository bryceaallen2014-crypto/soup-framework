# Pre-declaration: SEA-T14 - vibration during contact slows contact-history charge ordering (S34c) - 22 Dec 2026, 20:05 CT
Written BEFORE any build or measurement. Background: identical PDMS samples order into a triboelectric series by contact history;
more-contacted samples charge NEGATIVE against less-contacted ones; nanoscale roughness smooths with contacts (Sobarzo et al.,
Nature 638, 664, 2025).
Sea claim (S34c): closing needs uninterrupted exchange; vibrating the contact DURING touching keeps exchanges open, so the
history that drives ordering builds more slowly. A plausible mechanical alternative (vibration speeds surface smoothing) predicts
the OPPOSITE (faster ordering) - so the test has two-sided teeth.
Samples: PDMS cast in one batch, cured together, cut into identical pieces; handled with gloves; stored and tested at constant
relative humidity (target 35 +- 3%, logged), constant temperature.
Protocol: sample A receives k "pre-contacts" against a dummy PDMS piece, then ONE test contact against a fresh, never-contacted
sample B; the sign of A's charge is read with a Faraday cup + electrometer. Contacts: linear actuator, fixed force and dwell time.
k ladder: 0, 5, 10, 20, 40, 80, 160. 12 independent A/B pairs per k per condition.
Conditions (randomised order; coded so the analyst is blind):
 REF - pre-contacts without vibration.
 VIB - pre-contacts with a voice coil vibrating A DURING each contact (5 um amplitude, 2 kHz).
 CTRL - same vibration, but only BETWEEN contacts (never during).
Analysis: logistic fit of P(A negative) vs log k per condition; k75 = k where P(A negative) = 0.75; bootstrap 95% CIs.
Verdicts:
 PASS (Sea): k75(VIB)/k75(REF) >= 1.5 with CI lower bound > 1.1, AND k75(CTRL)/k75(REF) CI includes 1.
 FAIL: k75(VIB)/k75(REF) CI upper bound < 1.2 (no slowing), or VIB orders faster than REF.
 INCONCLUSIVE: anything else, or REF itself shows no ordering by k = 160 (then extend the ladder before judging).
Standard physics: no firm expectation; either outcome informs.
