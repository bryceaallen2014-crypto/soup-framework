# v303 pre-registration: does ONE shared coupling on the weight Q fix light's strength against gravity's (an alpha-G link)?
Filed 11 Dec 2026 (00:10 CST) before computing. User option 1 after v302. v300 U4 noted that one weight fixes the shape, not the
couplings; this test ties the couplings: S = kappa [ sum_pairs Q-kernel + sum_triangles Q-kernel (1 - cos theta) ], one kappa.

## Derivation (stated before computing)
Grains at density rho = l^-4; both kernels act at the smoothing (mesoscale) density rho_k = eps rho, eps <= 1 (a kernel cannot be finer
than the grains), l_k = rho_k^(-1/4).
- Gravity: per grain the raw pair sum averages to (1/(eps lambda_Q)) l_k^2 (-R/2) (v302: lambda_Q = 32.66, GCD universality).
  Summed (rho Int): |S_G| = kappa eps^(-3/2) l^-2 / (2 lambda_Q) Int R  ==  1/(16 pi G) Int R.
- Light: per grain the triangle sum averages to C_L eps^-3 l^4 E^2 (eps^-3 follows from tau^11 moments once the vanishing conditions
  hold, v241). C_L = |S0_Q| eps^3 at the computed eps = 0.1: S0_Q = 31.83 (v301) -> C_L = 0.0318. Maxwell: kappa C_L eps^-3 == 1/(2e^2)
  = 1/(8 pi alpha).
- Dividing: l_k = l_P sqrt( eps / (alpha lambda_Q C_L) ), l_P = sqrt(G) = 1.616e-35 m. Largest at eps = 1.
## Criteria (code/tiedq.py)
- T1 (sign, from conventions, not a new computation): gravity needs kappa > 0 on the raw pair sum (BD's action puts +(l/l_p)^2 4/sqrt6 on
  links; lambda_Q > 0, v302) and Q's healthy light needs kappa > 0 (v301). PASS if the two signs agree. Expectation: PASS.
- T2 (scale): the predicted l_k range (0 < eps <= 1) must reach the allowed smoothing window 1.2e-22 - 1e-19 m (v299/v301) within a
  factor 1000 (slack for O(1-100) normalisation constants in C_L). Expectation: FAIL by ~11 orders (l_k <~ 12 l_P).
- Reported: the alpha implied if l_k sits at the window's lower edge; the eps that would be needed.
## Recorded limits
Tree-level, averaged sums; normalisation constants of S0 trusted to O(100) only; G is taken as bare (no induced or renormalised
gravity); light in the bulk (not on the ledger). If T2 fails, the honest reading is the hierarchy problem in Gyre form: one coupling
cannot serve both; the separate-couplings status of v301-v302 stands.
