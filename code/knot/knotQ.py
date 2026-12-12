"""Hopfion relaxation in the Faddeev-Skyrme medium (quartic = Ranada light, quadratic = medium stiffness).
v334 shed: knot.py with W = z0^a/z1^b initial data (Hopf charge a*b).
usage: python knotQ.py <N> <L> full <iters> <tag> <a> <b>
Energy normalisation as Sutcliffe arXiv:0705.1468: E = 1/(32 pi^2 sqrt2) * sum[ |d n|^2 + sum_{i<j} |d_i n x d_j n|^2 ] h^3."""
import sys, json, math, time, numpy as np, torch
torch.set_default_dtype(torch.float64); torch.set_num_threads(2)
N, L, mode, iters, tag = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3], int(sys.argv[4]), sys.argv[5]
A_, B_ = int(sys.argv[6]), int(sys.argv[7]); Qn = A_ * B_
h = 2 * L / (N - 1); ax = torch.linspace(-L, L, N)
X, Y, Z = torch.meshgrid(ax, ax, ax, indexing='ij'); R = torch.sqrt(X**2 + Y**2 + Z**2) + 1e-12
f = math.pi * torch.exp(-(R / (1.6 * Qn**0.35))**2)                                   # profile: pi at centre, 0 far away
z0r, z0i = X / R * torch.sin(f), Y / R * torch.sin(f); z1r, z1i = torch.cos(f), Z / R * torch.sin(f)
Ac = torch.complex(z0r, z0i)**A_; Bc = torch.complex(z1r, z1i)**B_; den = Ac.abs()**2 + Bc.abs()**2; P = 2 * Ac * Bc.conj() / den
n1, n2 = P.real, P.imag; n3 = (Bc.abs()**2 - Ac.abs()**2) / den
v = torch.stack([n1, n2, n3]).clone().requires_grad_(True)
edge = torch.zeros(N, N, N, dtype=torch.bool); edge[[0, -1], :, :] = True; edge[:, [0, -1], :] = True; edge[:, :, [0, -1]] = True
vac = torch.tensor([0., 0., 1.]).view(3, 1, 1, 1)
NORM = 1 / (32 * math.pi**2 * math.sqrt(2))
def field(v):
    n = v / v.norm(dim=0, keepdim=True); return torch.where(edge, vac.expand_as(n), n)
def derivs(n):  # central differences on interior
    c = n[:, 1:-1, 1:-1, 1:-1]
    dx = (n[:, 2:, 1:-1, 1:-1] - n[:, :-2, 1:-1, 1:-1]) / (2 * h)
    dy = (n[:, 1:-1, 2:, 1:-1] - n[:, 1:-1, :-2, 1:-1]) / (2 * h)
    dz = (n[:, 1:-1, 1:-1, 2:] - n[:, 1:-1, 1:-1, :-2]) / (2 * h)
    return c, dx, dy, dz
def fderivs(n):  # forward differences (penalise grid-scale zigzags)
    c = n[:, :-1, :-1, :-1]
    dx = (n[:, 1:, :-1, :-1] - c) / h; dy = (n[:, :-1, 1:, :-1] - c) / h; dz = (n[:, :-1, :-1, 1:] - c) / h
    return c, dx, dy, dz
def energy(v, parts=False):
    n = field(v); c, dx, dy, dz = derivs(n)
    if parts: e2 = (dx**2 + dy**2 + dz**2).sum(0)
    else:
        _, fx, fy, fz = fderivs(n); e2 = (fx**2 + fy**2 + fz**2).sum(0)
    cr = lambda a, b: torch.cross(a, b, dim=0)
    e4 = (cr(dx, dy)**2).sum(0) + (cr(dy, dz)**2).sum(0) + (cr(dz, dx)**2).sum(0)
    E2, E4 = NORM * e2.sum() * h**3, NORM * e4.sum() * h**3
    if parts: return E2, E4, e2 + e4, (c, dx, dy, dz)
    return (E2 + E4) if mode == 'full' else E4
def diagnostics(v):
    with torch.no_grad():
        E2, E4, dens, (c, dx, dy, dz) = energy(v, True)
        dot3 = lambda a, b: (a * b).sum(0)
        Bx, By, Bz = dot3(c, torch.cross(dy, dz, dim=0)), dot3(c, torch.cross(dz, dx, dim=0)), dot3(c, torch.cross(dx, dy, dim=0))
        M = Bx.shape[0]; k = torch.sin(torch.fft.fftfreq(M, d=h) * 2 * math.pi * h) / h
        KX, KY, KZ = torch.meshgrid(k, k, k, indexing='ij'); K2 = KX**2 + KY**2 + KZ**2; K2[K2 < 1e-12] = 1
        bx, by, bz = torch.fft.fftn(Bx), torch.fft.fftn(By), torch.fft.fftn(Bz)
        ax_ = 1j * (KY * bz - KZ * by) / K2; ay_ = 1j * (KZ * bx - KX * bz) / K2; az_ = 1j * (KX * by - KY * bx) / K2
        Ax, Ay, Az = torch.fft.ifftn(ax_).real, torch.fft.ifftn(ay_).real, torch.fft.ifftn(az_).real
        Q = float(((Ax * Bx + Ay * By + Az * Bz).sum() * h**3) / (16 * math.pi**2))
        Xi, Yi, Zi = X[1:-1, 1:-1, 1:-1], Y[1:-1, 1:-1, 1:-1], Z[1:-1, 1:-1, 1:-1]
        w = dens / dens.sum(); size = float(torch.sqrt((w * (Xi**2 + Yi**2 + Zi**2)).sum()))
        return dict(E=float(E2 + E4), E2=float(E2), E4=float(E4), Q=Q, size=size)
CFL = 0.02
DT = CFL * h**2
def closure():
    for _ in range(20):
        if v.grad is not None: v.grad.zero_()
        e = energy(v); e.backward()
        with torch.no_grad():
            v.sub_(DT * v.grad / (NORM * h**3)); v.div_(v.norm(dim=0, keepdim=True))
    return e
log = []; d = diagnostics(v); d['step'] = 0; log.append(d); print(json.dumps(d), flush=True); t0 = time.time()
for s in range(1, iters + 1):
    closure()
    if s % 5 == 0 or s == iters:
        d = diagnostics(v); d['step'] = s * 20; d['t'] = time.time() - t0; log.append(d); print(json.dumps(d), flush=True)
        json.dump(dict(N=N, L=L, mode=mode, log=log), open(f'knot_{tag}.json', 'w'), indent=1)
        if len(log) > 3 and abs(log[-1]['E'] - log[-2]['E']) < 2e-5 * abs(log[-1]['E']) and mode == 'full': break
np.save(f'knot_{tag}_field.npy', field(v).detach().numpy().astype(np.float32))
print('DONE', flush=True)
