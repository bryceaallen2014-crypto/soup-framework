# v147 pre-registration: the code-like gate layer is a superfluid (quantized circulation h/m with gate-derived m)
Layer: v143 gate rule (rotated-basis 2D walk), theta=0.15, no bowl, periodic N=128. Gate-derived m_eff = 0.3112 (v143 theory).
State: upper-band spinor (1,i)/sqrt2 x Gaussian envelope (width 25) x vortex core r/sqrt(r^2+9) x exp(i n phi).
Flow: probability flux from the shift sub-steps (net +x flux = |psi_0|^2-|psi_1|^2 at Sx; +y likewise in H-rotated basis),
velocity v = J/rho, both averaged over steps 1-20 (removes spin jitter). Circulation Gamma(r) = loop integral of v around circles
of radius r (720 points, bilinear interpolation), centred on the vortex.
Prediction (hbar=1): Gamma = 2*pi*n/m_eff = 20.19 n.
V1 n=+1: Gamma within 5% of 20.19 at r = 8, 12, 16, 20.
V2 n=+2: within 5% of 40.38 at r = 12, 16, 20.
V3 n=-1: within 5% of -20.19 at r = 8, 12, 16, 20.
V4 n=0 control: |Gamma| < 0.5 at all four r.
PASS = V1-V4. Recorded either way.
