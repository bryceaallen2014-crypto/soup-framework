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

## Amendment 1 (21 Dec 2026, 11:25 CT) - config B2, conical "umbrella" ring (user sketch) - added BEFORE any build
Geometry (user drawing, interpreted): 8 coil spokes at 45 deg in plan, around an empty central hub; seen from the side the
spokes slope DOWN and outward from the hub (~25 deg below horizontal), like an umbrella. Coil axes run along the spokes.
Wirings, each a separate run block:
 B2-same: all inner ends the same pole. In a flat ring this gives a cusp null at the centre (S41 case 2); the 25 deg tilt
   makes the horizontal parts cancel and the vertical parts add, so flux is funnelled along the central axis (strongest at the
   hub, weaker outward - the user's intent).
 B2-alt: alternating poles: field loops between neighbouring spokes (S41 case 1 channels), tightest near the hub where the
   spokes converge.
 B2-pulse: each spoke carries 3 short coils fired outer -> inner, all spokes in sync: a converging, upward-tilted tension pulse
   (linear, pulsed, non-symmetric along the vertical).
Controls: same coils flat (0 deg tilt); umbrella inverted into a bowl (asymmetry reverses: a real force must flip sign);
heat-only resistor; rotate 45 deg about the vertical.
Measurement change: the asymmetry axis is vertical = the balance's axis (good). Mount the rig on a non-magnetic acrylic riser
20-30 cm above the balance pan: aluminium shields only high frequencies, not low-frequency magnetic fields, and force-restoration
analytical balances contain magnets. Rig mass will exceed 100 g: use a 500 g / 0.01 g scale (~100 uN per block) or a
counterweighted beam with the 0.1 mg balance at the far end.
Verdict rules: unchanged (NULL / ANOMALY / INCONCLUSIVE as above), applied to umbrella-minus-bowl as Delta_dir.
Sea prediction: NULL - closed-loop magnetic forces cancel in pairs; geometry changes local tension, not net momentum.

## Amendment 2 (21 Dec 2026, 11:35 CT) - drive pattern (user) - added BEFORE any build
No in-phase firing. Drive = "jittery back-and-forth power cycle": sweeps run outer->inner then inner->outer (or around the ring
and back) with pseudorandom timing jitter on every pulse. To keep the pattern NON-symmetric (a symmetric back-and-forth would
cancel its own direction), the forward sweep is faster than the return (default ratio 3:1, a sawtooth-like ratchet) and the
jitter is drawn from a fixed, recorded seed so every run is reproducible.
Direction control: the TIME-REVERSED sequence (same pulses, played backwards: slow forward, fast return). A real effect must flip
sign under time reversal and under umbrella -> bowl inversion. Symmetric control: equal sweep speeds, same jitter statistics.
Note: jitter spreads power over a broad frequency band -> more heating and more interference with electronics; keep the balance
on the riser and log temperature every block. Verdict rules unchanged. Sea prediction: NULL.
Geometry "about 20 degrees between coils" - meaning pending (plan spacing of 20 deg = 18 spokes, or spoke tilt 20 deg instead of 25).

## Amendment 3 (21 Dec 2026, 11:50 CT) - size, coil count, potting (user) - added BEFORE any build
Constraints: whole rig <= 6 in (152 mm) diameter; coils potted in resin; as many coils as fit comfortably and still work.
Fit study (outer coil radius 72 mm, spoke tilt 25 deg, potted coil 9.5 mm dia, >= 3 mm gaps at the hub):
  15 mm coils x2/spoke: 20 spokes (18 deg), hub r 40 mm, rel. axial field 3.1
  12 mm coils x2/spoke: 22 spokes (16.4 deg), hub r 46 mm, rel. axial field 2.3
  12 mm coils x3/spoke: 16 spokes (22.5 deg), hub r 33 mm, rel. axial field 4.4   <- SELECTED (default)
  15 mm coils x3/spoke: 12 spokes (30 deg), hub r 25 mm, rel. axial field 7.8   (strongest at the axis, fewest coils)
Selected: 16 spokes at 22.5 deg, 3 coils each (48 coils), 25 deg tilt. 3 coils per spoke keep a 3-step ratchet sweep.
Coil: 34 AWG on a 6 mm former, 12 mm long, ~330 turns (5 layers), ~7.8 mm OD bare, ~6 ohm, ~1.2 A at 7.4 V; potted to ~9.5 mm.
Drive channels: 4 sectors x 3 spoke positions = 12 channels (each 4 coils in parallel, ~5 A pulses), independent jitter per
channel (not in phase); one channel on at a time; duty <= 10% (~3-4 W average).
Potting: at 7.4 V there is no corona (needs kV), but potting is kept - it locks windings (no vibration/hum to shake the balance).
Use slow-cure low-exotherm epoxy, ~1 mm shell, degassed. Potting traps heat: log temperature every block; abort above 50 C.
Frame: PETG or ASA (PLA softens near 55-60 C). Estimated rig mass ~200 g -> 500 g / 0.01 g scale on a 20-30 cm acrylic riser.
Shield: grounded aluminium can slightly larger than the frame (~165 mm). Verdict rules unchanged. Sea prediction: NULL.
