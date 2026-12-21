# Proposed bench test: asymmetric pulsed coil array (20 Dec 2026, 22:55 CT) - PROPOSED, not pre-declared yet
Purpose: put Maxwell-stress tension into a linear, pulsed, direction-biased (non-symmetric) pattern with coils only, and test the
Sea claims S29/S37b/S39a/S41a: momentum is conserved through the bulk; local tension has no net push; any isolated device is at
most a photon rocket (P/c). Sea prediction: NULL (no net force beyond P/c ~ 33 nN at 10 W) in the coils-only configuration.
Hardware: 6-8 identical air-core coils (enamelled copper, ~50-100 turns, 3-5 cm dia) on a dielectric rail (acrylic, PTFE or
HDPE); low-voltage driver (<= 24 V supply, MOSFET half-bridges with flyback diodes, microcontroller sequencing, kHz-100 kHz
pulses), battery on board (no cables to the outside), all inside a grounded aluminium box (Faraday shield).
Configs: (A) positive control - aluminium plate under the array: travelling-wave (linear induction) force on the plate, equal and
opposite on the coils; (B) coils only - the test; (C) symmetric drive (all coils in phase) - control; (D) dummy resistive load with
the same heat - control.
Measurement: whole sealed box on an analytical balance (0.1 mg ~ 1 uN) or a torsion pendulum (nN-capable). Reverse the sequence
direction (a real effect must flip sign); rotate the box 90/180 deg (Earth-field coupling); log temperature (convection and
buoyancy artefacts); repeat blind (sequence direction hidden from the person reading the balance).
Known artefacts that faked "reactionless" thrust before: thermal drift, cable/magnetic interactions with the environment
(EmDrive null results, Dresden 2021). Any signal must survive all controls before it counts.
Safety: low voltage only; no Tesla coils, high-voltage capacitors or RF amplifiers; flyback diodes; current-limit the supply.
