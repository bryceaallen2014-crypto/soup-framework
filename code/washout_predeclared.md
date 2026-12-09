# v151 pre-registration: how strong must knot washout be? (standard rate equations, leptogenesis-type)
Knots tie/untie like a heavy species decaying/inverse-decaying; bias eps per untying (CP-like). Standard Boltzmann system
(Buchmuller-Di Bari-Plumacher): z=M/T; N_eq=(3/8) z^2 K2(z); D=K z K1/K2; W=(1/4) K z^3 K1(z);
dN/dz = -D (N - N_eq); dA/dz = -eps D (N - N_eq) - W A; thermal start N(z=0.01)=N_eq. Efficiency kappa = |A_final|/(eps*3/4).
Target: v104 needs suppression of the twist bias by kappa* = 1.5e-10/3.42e-5 = 4.4e-6.
C1 (code check): kappa(K) within 30% of the published fit kappa = (2/(K zB))(1-exp(-K zB/2)), zB = 2+4K^0.13 exp(-2.5/K),
   at K = 10, 100, 1000.
C2 (derived, reported): K* with kappa(K*) = 4.4e-6, from the numerics.
C3 (derived, reported): the setting temperature this implies if knots untie at rate ~ their own clock (Gamma ~ M):
   K = Gamma/H(T=M) = M_P/(1.66 sqrt(g*) M) with g*=106.75, M_P=1.22e19 GeV -> M* = M_P/(1.66*10.33*K*).
PASS defined only for C1 (code validity); C2-C3 are the target the model must then hit.
