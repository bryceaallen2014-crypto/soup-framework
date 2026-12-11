# v322 pre-registration: prediction 1 (the 0.2091 deg ladder and its positive sign) against the 2025-2026 birefringence results
Filed 11 Dec 2026 (16:40 CST) before computing. User option 1. Prediction: beta = n x alpha/2, n = 1 -> +0.2091 deg (v245, v287).

## Data (found before filing; 68% errors)
- J: ACT DR6 x Planck joint analysis (arXiv 2608.06480, Aug 2026): beta = 0.277 +- 0.057 deg (beta = 0 excluded at 4.8 sigma) - PRIMARY
  (largest data set, miscalibration angles sampled jointly). Sub-blocks: ACT x ACT 0.207 +- 0.073, ACT x Planck 0.178 +- 0.078,
  Planck 0.387 +- 0.094 (mild tension noted by the authors).
- A: ACT DR6 alone (Diego-Palazuelos & Komatsu, PRD 2026): 0.215 +- 0.074.
- W: WMAP9 + Planck PR4: 0.342 +0.094 -0.091.
- (Planck legacy 0.30 +- 0.05 excludes the instrumental-angle systematic - reported only, not graded.)
## Criteria (code/ladder26.py)
- L1 (ladder, on J): |beta - 0.2091| < 2 sigma -> PASS. Reported: distance to rung 0 (0) and rung 2 (0.4182) in sigma, and the relative
  probabilities of n = 0, 1, 2, 3 (equal priors, Gaussian likelihood) for J, A, W and the Planck block.
- L2 (sign, on J): beta > 0 at > 3 sigma -> PASS.
- L3 (rival ladder): the alpha/6 = 0.0697 deg ladder (slip also moving the gluon angle; sheet item 1) puts a rung at 4 x 0.0697 =
  0.2788 deg, almost exactly J's central value. Reported: likelihood ratio of the nearest alpha/6 rung vs the alpha/2 rung 1 on J,
  and the precision needed to tell 0.2091 from 0.2788 at 3 sigma (sigma < 0.0232 deg).
- L4 (sharpened kill lines, fixed now): with a future measurement of error sigma, the alpha/2 ladder with n = 1 is KILLED if
  |beta - 0.2091| > 3 sigma AND the nearest other alpha/2 rung is also > 3 sigma away; it is CONFIRMED-as-ladder only if beta is within
  1 sigma of 0.2091 with sigma <= 0.02 deg (then rung 4 of alpha/6 is excluded at 3.5 sigma).
## Recorded limits
Gaussian likelihoods; the datasets overlap (A is inside J), so they are not combined; instrument calibration remains the dominant
systematic for all ground-based numbers.
