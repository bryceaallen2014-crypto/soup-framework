# Pre-declaration: asymmetric pulsed coil array null test (Sea S29/S37b/S39a/S41a) - 20 Dec 2026, 23:05 CT
Written BEFORE any build or measurement. Proposal: sea/bench_coil_null_test.md.

## Claim under test
A sealed, battery-powered array of coils fired in sequence (a one-way travelling tension pulse) produces NO net force on itself
beyond radiation leakage (P/c ~ 3 nN per watt radiated; effectively zero here). Sea prediction: NULL.
A real, controlled, direction-flipping force would contradict S39a/S41a (and momentum conservation).

## Geometry (so a balance can read the thrust axis)
Rail mounted VERTICALLY inside the box: any thrust along the rail appears as a change in weight. Total rig mass target <= 100 g
(fits a 120 g / 0.1 mg analytical balance, or a 50-100 g / 1 mg jewelry scale with reduced sensitivity).

## Protocol (fixed)
0. Calibrate: 10 mg and 50 mg check weights; record readings. Warm the balance 30 min; draft shield or closed room.
1. Config A (rig check): aluminium plate free to slide inside the box (video it). Plate must move with the pulse; net balance
   reading must not change beyond noise (internal action = reaction). If the plate does not move, stop: rig not working.
2. Config B (test): coils only. Blocks of 60 s: OFF, FWD, OFF, REV, ... 20 full cycles. Record balance every 1 s.
   Firing direction set by a second person or a randomised script; the reader does not know FWD/REV.
3. Config C (symmetric): all coils in phase, same power; 10 cycles ON/OFF.
4. Config D (heat): resistor dissipating the same power, coils disconnected; 10 cycles ON/OFF.
5. Repeat B with the box rotated 180 deg about the vertical axis, and once with the rail inverted (up <-> down).
Log temperature inside the box each block.

## Statistics
Block value = mean of the last 40 s of each block (first 20 s discarded for settling).
Delta_dir = mean(FWD) - mean(REV). Delta_on = mean(ON) - mean(OFF). sigma = std of OFF-block values / sqrt(n).
## Verdicts
- NULL (Sea passes): |Delta_dir| < 3 sigma, and Delta_on in B matches Delta_on in D (heat) within 3 sigma.
- ANOMALY (Sea fails): |Delta_dir| >= 5 sigma, sign flips with sequence, flips with rail inversion, survives 180 deg rotation,
  absent in C and D. Then: independent replication before any claim.
- 3-5 sigma or failing any control: INCONCLUSIVE - find the artefact (heat, magnetic coupling to balance, air currents).
Expected noise: ~0.2-1 mg (2-10 uN) per block on a 0.1 mg balance; ~3-10 mg (30-100 uN) on a 1 mg scale.
