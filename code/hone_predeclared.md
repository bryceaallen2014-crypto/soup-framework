# Honing the EM window: where exactly does a gap background start to lock EM? — pre-declared (2026-12-07)
Same sea and updater as v98 (4D compact U(1), 8^4, beta 8.37, overrelaxation, annealed hot start), same gap seed.
Disclosure: the shape rule below was chosen AFTER seeing v98's numbers, where chi33/chi22 split cleanly
(about 0.33 for f <= 0.05 = falling, Coulomb-like = free; about 0.85 at f = 0.10 and 0.20 = flat = lock;
the 2% outlier had 1.72, anomalous). New random seeds are used, so the runs themselves are fresh.
Per run: FREE if chi33/chi22 <= 0.5; LOCKED if chi33/chi22 >= 0.7 and chi33 >= 0.01; otherwise UNCLEAR.
Per f: 2 cold + 2 annealed-hot runs (seeds 1001..). f counts as free if >= 3 of 4 runs are FREE; locked if >= 3 of 4 LOCKED.
f in {0.02, 0.05, 0.06, 0.07, 0.08, 0.09, 0.10}.
H1 f = 0.02 is free (settles the v98 outlier).
H2 The EM locking threshold f_EM lies in [0.05, 0.10].
H3 Report f_EM = midpoint of last free and first locked f (resolution 0.01).
Context: the strong stand-in (SU(2)) is locked at every f in 4D (v96), so the window where strong is locked and EM free
is f < f_EM.
