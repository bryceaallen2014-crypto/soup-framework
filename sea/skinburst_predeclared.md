# Pre-declaration: does a bursting skin limit itself to about one opening per patch? (S63) - 26 Dec 2026
Model: a 3D skin (our space, periodic box). Weak points sit at random; the number per volume that break below strain e is n0 e^m (m = how EVEN the skin is: small = very uneven,
large = nearly all alike). Strain e = ln(stretch). A point opens when the strain reaches its limit, unless relief from an earlier opening (spreading at speed v) has reached it.
Relieved regions never open again. Two ways of stretching: (R) slowing down, like a hot glow (stretch ~ t^1/2); (I) runaway at a constant rate.
Grid: m = 2, 5, 10, 20; typical bursting strain 0.3, 1, 3; v = 1/sqrt3 (v only rescales length). ~400 openings per run, 3 seeds.
Patch = (v / expansion rate)^3 at the median opening time.
- T1 SELF-LIMITING: offering 10x more (stronger) weak points changes the number of openings by < 10%, in every R run.
- T2 ONE PER PATCH: openings per patch between 0.1 and 10 in every R run.
- T3 FORMULA: count per patch agrees within a factor 1.5 with (b^3)/(8 pi), b = m / strain (the known bubble-nucleation result, exponential burst).
- I runs: reported, not scored. Expectation: they do NOT limit themselves.
VERDICT: SUPPORTED if T1 and T2 pass. PARTLY if only T1 passes (limited, but the skin's evenness decides the count, so the burst temperature moves). FAILED if T1 fails.
NOT BLIND: the formula suggests T1 passes and T2 fails for even skins (m / strain >~ 6).
