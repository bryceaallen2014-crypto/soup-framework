# Kibble-Zurek: how many knots does a fast cooling trap? — pre-declared (2026-12-07)
Picture: the "flash" is a rapid cooling of the medium into its ordered (superfluid-like) state; knots/vortices get trapped
where differently-settled regions meet (Kibble-Zurek). Goal: the knot count, aimed at the matter question.

Part 1 (simulation): 3D XY sea (angles on a 32^3 lattice; the standard superfluid model), Metropolis (model-A dynamics),
T_c = 2.2016 (J = 1). Equilibrate at T = 1.3 T_c, then cool linearly at rate dT/dt = -T_c/tau_Q,
tau_Q in {64, 128, 256, 512, 1024, 2048} sweeps, 3 runs each. Vortex lines found from plaquette windings.
Measurement time (declared): when t - t_c = t_hat = tau_Q^(z nu/(1+z nu)) with z = 2, nu = 0.6717 (Zurek freeze-out time).
K1 Line density n ~ tau_Q^(-kappa): fitted kappa within 25% of the KZ value 2 nu/(1+z nu) = 0.573 (0.43-0.72), R^2 >= 0.9.
Part 2 (universe, arithmetic): flash at the reduced Planck scale T_c = 2.4e18 GeV, radiation era, g* = 106.75:
tau_Q/tau_0 = T_c/H(T_c). Knots per photon n_K/n_gamma = (xi_hat T_c)^-3 / (2 zeta(3)/pi^2), xi_hat = (tau_Q/tau_0)^(nu/(1+z nu)),
capped below at one per correlation volume (xi_hat >= 1/T_c).
K2 Report n_K/n_gamma. If >= 1e-3, KZ OVER-produces knots relative to matter (baryons per photon 6.1e-10), so matter must be
   a small net excess of knots over anti-knots, and the bias needed is eps = 6.1e-10 / (n_K/n_gamma) (reported).
This reframes the v-series "7x shortfall": counted this way the problem is too many knots, not too few, unless annihilation
is efficient. Stated now, before computing.
