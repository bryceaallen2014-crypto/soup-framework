# v186 pre-registration: do colliding inward shell waves make knotted threads? (shell-wave candidate)
Date 2026-12-09. Fix 1 adopted: shell twist = light rotation/handedness only; matter excess from ordinary physics.

Model: deep inside the bubble, waves arriving from all shell directions = superposed plane waves with one wavelength,
random directions and phases. Periodic box 8 wavelengths wide, grid 128^3 (16 points per wavelength), field built by FFT.
Threads = nodal (vortex) lines of the complex scalar psi = E_z of the light field. Loops that wrap the box are excluded.
Twist: each wave is circularly polarised; helicity +1 with probability (1+eps)/2. Runs: eps = 0 (random shell), +1, -1. 3 seeds each.

Scale check (written before running): threads have structure on the wavelength scale; 16 points per wavelength resolves it;
box of 8 wavelengths holds many small loops (expected size ~1 wavelength) but cuts off the largest fractal loops (known, accepted).

Measured: number of closed loops; loop sizes (radius of gyration / wavelength); knot type of each closed loop (pyknotid);
mean writhe of closed loops (signed handedness measure).

Expectations (from Dennis, Padgett, Taylor literature): closed loops common; knotted loops present but rare;
small loops ~0.5-3 wavelengths; mean writhe ~0 at eps = 0 and opposite signs at eps = +1 and -1.

PASS (A) at least one non-trivial knot among closed loops over all eps=0 seeds;
PASS (B) median closed-loop size within 0.3-5 wavelengths;
PASS (C) mean writhe at eps=+1 and eps=-1 have opposite signs, each at least 2 standard errors from zero, and eps=0 within 2 standard errors of zero.
Overall: PASS if A, B, C all pass. Reproduces known optics; a pass means the soup picture is consistent, not new evidence.
