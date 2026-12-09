# v146 pre-registration: no-signalling forces a linear layer (Gisin-type test inside the gate model)
Bob's layer: 1D quantum walk (coin rotation theta=0.15, shift s=0 +1 / s=1 -1), N=240 periodic sites. Optional nonlinearity per step:
psi(x,s) -> exp(-i*lam*rho(x)*20) psi(x,s), rho = sum_s |psi|^2 (normalized state; factor 20 ~ 1/peak density so lam is O(1)-dimensionless).
Entangled start: (|0>_A|L> + |1>_A|R>)/sqrt2; L,R = Gaussian packets (width 8, spin (1,i)/sqrt2) centred at -30, +30.
Alice's choice Z -> Bob's ensemble {L, R} (1/2 each); choice X -> {(L+R)/sqrt2, (L-R)/sqrt2}. Each member evolved separately (Bob's
conditional pure states, as nonlinear dynamics requires). Bob's observable: ensemble-average density rho_B(x,t).
D(t) = total-variation distance between rho_B under Z and X. 300 steps.
N1: lam=0 -> max_t D < 1e-10 (no signalling).
N2: lam in {0.1, 1} -> max_t D > 1e-3 (Alice's choice is visible to Bob: signalling).
N3: max D(lam=0.01)/max D(lam=0.1) in [0.05, 0.2] (signal grows linearly with nonlinearity).
PASS = N1-N3. Known result (Gisin 1990; Polchinski 1991) checked inside the soup's own layer model.
