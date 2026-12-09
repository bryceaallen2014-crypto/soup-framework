# Deriving the steering rule: are knots carried by the 2D layer's flow? (superfluid vortex advection) — pre-declared (2026-12-08)
v124 assumed the guidance law v = grad(phase). Candidate derivation from the soup's own picture: the 2D layer is a
superfluid; its order parameter psi = sqrt(rho) e^{iS} has flow velocity v_s = grad S (hbar = m = 1) - the same
formula as the guidance law; knots in the 2D layer are its quantized vortices (the hairy-ball points of the earlier
discussion). Kelvin/Helmholtz: a vortex is carried along with the local background flow. If true in the simulation,
the steering rule is not an extra postulate, given a superfluid 2D layer.
Simulation: 2D Gross-Pitaevskii equation i psi_t = -1/2 lap psi + (|psi|^2 - 1) psi (healing length = 1, sound speed 1),
periodic box 128 x 128 (grid 0.5), split-step Fourier. A vortex-antivortex pair 64 apart along x (pair-induced motion is
along y, so it does not enter the x-velocity). Cores formed by imaginary-time relaxation; then a uniform background flow
v_s along x is imposed by a phase gradient exp(i k x), k = 2 pi n / 128.
G1 Scored: for v_s = k at n = 1, 2, 3 (0.049, 0.098, 0.147), the measured x-velocity of each vortex (core tracked by the
   density minimum, sub-grid fit, t = 20-120) equals v_s within 5%.
G2 Reported: the y-velocity (pair-induced, expected ~ 1/64 = 0.016 plus image corrections) and any x-velocity offset at
   v_s = 0 (should be ~0).
Caveat declared now: GP is nonlinear; the pilot wave in v124 obeyed the linear Schrodinger equation. A pass shows knots
follow the 2D layer's flow; it does not show that the layer's wave is linear.
