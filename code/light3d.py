"""v231: Maxwell light from a twist-only (rotationally elastic) 3D medium. See light3d_predeclared.md"""
import numpy as np, itertools, json, math

a = 1.0; c = 1.0                                   # grid spacing, sqrt(K/rho)

def cross_mat(D):
    return np.array([[0, -D[2], D[1]], [D[2], 0, -D[0]], [-D[1], D[0], 0]], complex)

def modes(kvec):
    D = (np.exp(1j*kvec*a) - 1)/a                  # forward-difference derivative in Fourier space
    C = cross_mat(D); M = c**2*(C.conj().T @ C)    # dynamical matrix (K/rho) C^H C
    w2, V = np.linalg.eigh(M)
    return np.sqrt(np.clip(w2, 0, None)), V, D

dirs = [np.array(v, float) for v in
        [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1),(1,1,1),(1,1,-1),(1,-1,1),(-1,1,1)]]
dirs = [d/np.linalg.norm(d) for d in dirs]
E1_dev = 0; E1_pol = 0; E2_max = 0
for n in dirs:
    for ka in (0.02, 0.05, 0.1):
        w, V, D = modes(n*ka/a)
        E2_max = max(E2_max, w[0])                 # smallest eigenvalue = longitudinal
        Dh = D/np.linalg.norm(D)
        for j in (1, 2):
            E1_dev = max(E1_dev, abs(w[j]/(ka/a) - c)/c)
            E1_pol = max(E1_pol, abs(np.vdot(Dh, V[:, j])))
out = dict(E1_max_speed_dev=E1_dev, E1_max_pol_overlap=E1_pol, E2_max_long_omega=E2_max)
E1 = E1_dev < 0.01 and E1_pol < 1e-9; E2 = E2_max < 1e-10

# E3 time domain, 64^3 periodic, leapfrog with the same discrete operator applied by FFT
N = 64; k1 = 2*np.pi*np.fft.fftfreq(N, d=a)
KX, KY, KZ = np.meshgrid(k1, k1, k1, indexing='ij')
D = [(np.exp(1j*K*a) - 1)/a for K in (KX, KY, KZ)]
def accel(u):
    U = [np.fft.fftn(ui) for ui in u]
    curl = [D[1]*U[2]-D[2]*U[1], D[2]*U[0]-D[0]*U[2], D[0]*U[1]-D[1]*U[0]]
    Dc = [d.conj() for d in D]                     # adjoint of the curl (C^H C u)
    f = [Dc[1]*curl[2]-Dc[2]*curl[1], Dc[2]*curl[0]-Dc[0]*curl[2], Dc[0]*curl[1]-Dc[1]*curl[0]]
    # f = D* x (D x u) = -(C^H C) u, so the restoring acceleration -c^2 C^H C u equals +c^2 f.
    # (v231 disclosure: the first run had -c^2 f, an anti-restoring force; fixed before E3 was judged; criteria unchanged.)
    return [c**2*np.real(np.fft.ifftn(fi)) for fi in f]
x = np.arange(N)*a; X, Y, Z = np.meshgrid(x, x, x, indexing='ij')
def periodic_gauss(s, s0, sig, period):
    return sum(np.exp(-((s - s0 + m*period)**2)/(2*sig**2)) for m in (-2, -1, 0, 1, 2))
def run(w, scale, pol, sig_normal, moving, dt=0.25, steps=60):
    """w: propagation coordinate on the lattice, periodic with period N; scale = units of w per unit normal distance."""
    s0 = N/4; sig = sig_normal*scale
    g0 = periodic_gauss(w, s0, sig, N)
    gm = periodic_gauss(w, s0 - c*dt*scale, sig, N) if moving else g0   # one step earlier, for a right-moving start
    u0 = [p*gm for p in pol]; u1 = [p*g0 for p in pol]
    for _ in range(steps):
        A = accel(u1); u2 = [2*b - a_ + dt**2*Ac for a_, b, Ac in zip(u0, u1, A)]; u0, u1 = u1, u2
    e = sum(ui**2 for ui in u1); wm = np.mod(w, N)
    cen = float((e*wm).sum()/e.sum())
    return (cen - s0)/scale, c*dt*steps
dx, ct = run(X, 1.0, (0, 1, 0), 5.0, True)
dd_norm, _ = run(X+Y+Z, np.sqrt(3), (1/np.sqrt(2), -1/np.sqrt(2), 0), 5.0, True)
dl, _ = run(X, 1.0, (1, 0, 0), 5.0, False)
out.update(E3_axis_speed=dx/ct, E3_diag_speed=dd_norm/ct, E3_long_shift_frac=abs(dl)/ct)
E3 = abs(dx/ct - 1) < 0.02 and abs(dd_norm/ct - 1) < 0.02 and abs(dl)/ct < 0.02

# E4 grain-scale dispersion: omega^2 = c^2 sum (4/a^2) sin^2(k_j a/2) = c^2 k^2 [1 - g (ka)^2/12 + ...], g = sum n_j^4 in [1/3, 1]
# group velocity v_g = c [1 - g (ka)^2 / 8]; quadratic LIV convention |dv/c| = (3/2) (E/E_QG2)^2; k a = (E/E_Pl)(a/l_P)
a_over_lP = 2*math.sqrt(math.log(3))
EQG2_worst = math.sqrt(12)/(1.0*a_over_lP)       # in Planck energies, g = 1 (axis)
EQG2_best = math.sqrt(12)/(math.sqrt(1/3)*a_over_lP)
out.update(E4_a_over_lP=a_over_lP, E4_EQG2_worst_EPl=EQG2_worst, E4_EQG2_best_EPl=EQG2_best, E4_LHAASO_bound_EPl=6e-8,
           E4_margin=EQG2_worst/6e-8)
E4 = EQG2_worst > 6e-8
out.update(E1=bool(E1), E2=bool(E2), E3=bool(E3), E4=bool(E4))
print(json.dumps(out, indent=1)); json.dump(out, open("light3d.json", "w"), indent=1)
