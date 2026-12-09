# The 2D layer as a guiding wave: do the odds of where knots land settle into the Born rule by themselves? — pre-declared (2026-12-08)
Picture (Bryce + v123): the 2D information layer holds all possibilities as a wave; the 3D bubble reads out one definite
position. v123 showed the classical medium alone gives no quantum statistics. Candidate readout rule (declared, not
derived from the soup): each knot is steered by the 2D layer's wave psi with velocity v = grad(phase of psi)
(the de Broglie-Bohm guidance law, hbar = m = 1). The question: started with WRONG odds, do the odds relax to |psi|^2
(Born's rule) on their own, as Valentini's "quantum relaxation" says? This puts no |psi|^2 into the starting state.
Setup: the 2D layer region = a square [0, pi]^2; psi = sum of the 16 lowest box modes (m, n = 1..4), equal amplitudes,
random phases (seed 1); 40,000 knots placed UNIFORMLY (not |psi|^2); RK4 steps dt = 0.002 (velocities clipped at 200 near
nodes); run to t = 4 pi (two periods of the slowest beat).
Measure: coarse-grained H(t) = sum over 16 x 16 cells of rho ln(rho / |psi|^2_cell) (rho = knot fraction per cell).
B1 PASS if H(4 pi) <= 0.1 H(0) (relaxation to Born).
B2 Alternative rule check: the same H computed against |psi| (normalised) stays >= 0.5 of its start (the odds do not go to
   |psi|), i.e. the readout picks |psi|^2 specifically.
Expected: B1 and B2 PASS (known result for this guidance law). Caveat stated now: the guidance law is assumed, so a pass
shows the Born rule needs no extra postulate GIVEN guidance by the 2D layer's wave, not that the soup implies guidance.
