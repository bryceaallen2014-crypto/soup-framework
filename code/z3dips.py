"""v345 (see z3dips_predeclared.md): stable structures of a three-dip (Z3) landscape, 2D gradient flow."""
import json, math, numpy as np
eps, h, dt = 0.3, 0.5, 0.05
VAC = [np.exp(2j * math.pi * k / 3) for k in range(3)]
def dV(p): return 2 * (np.abs(p)**2 - 1) * p - 1.5 * eps * np.conj(p)**2
def V(p): return (np.abs(p)**2 - 1)**2 - eps * np.real(p**3)
# true vacuum modulus
rs = np.linspace(0.8, 1.4, 60001); rv = rs[np.argmin((rs**2 - 1)**2 - eps * rs**3)]; Vmin = (rv**2 - 1)**2 - eps * rv**3
VAC = [rv * v for v in VAC]
def lap(p): return (np.roll(p, 1, 0) + np.roll(p, -1, 0) + np.roll(p, 1, 1) + np.roll(p, -1, 1) - 4 * p) / h**2
def energy(p):
    gx = (np.roll(p, -1, 0) - p) / h; gy = (np.roll(p, -1, 1) - p) / h
    return float(np.sum(np.abs(gx)**2 + np.abs(gy)**2 + V(p) - Vmin) * h * h)
def label(p):
    a = np.angle(p) % (2 * math.pi); return np.round(a / (2 * math.pi / 3)).astype(int) % 3
def step(p, n, pin=None, val=None):
    for _ in range(n):
        p = p + dt * (lap(p) - dV(p))
        if pin is not None: p[pin] = val[pin]
    return p
N = 256; x = (np.arange(N) - N / 2); X, Y = np.meshgrid(x, x, indexing='ij'); out = {}
# R1 bubble
p = np.where(X**2 + Y**2 < 40**2, VAC[1], VAC[0]).astype(complex); hist = []
for k in range(60):
    p = step(p, 200); A = int((label(p) == 1).sum()); E = energy(p); hist.append((round((k + 1) * 200 * dt, 1), A, round(E, 2)))
    if A == 0: break
out['R1'] = dict(history=hist, survived=bool(hist[-1][1] > 0), final_energy=hist[-1][2])
print('R1', hist[::5], hist[-1], flush=True)
# R2 junction pair (winding +1 at A, -1 at B)
ax, bx = -32, 32
th = np.arctan2(Y, X - ax) - np.arctan2(Y, X - bx)
p = np.array(VAC)[np.round((th % (2 * math.pi)) / (2 * math.pi / 3)).astype(int) % 3].astype(complex); hist = []
for k in range(80):
    p = step(p, 250); E = energy(p); hist.append((round((k + 1) * 250 * dt, 1), round(E, 2)))
    if E < 1.0: break
out['R2'] = dict(history=hist, survived=bool(hist[-1][1] > 1.0), final_energy=hist[-1][1])
print('R2', hist[::5], hist[-1], flush=True)
# R3 pinned junction
R = np.hypot(X, Y); TH = np.arctan2(Y, X) % (2 * math.pi)
sec = np.array(VAC)[(TH // (2 * math.pi / 3)).astype(int) % 3]
p = sec.astype(complex).copy(); pin = R > 110
p = step(p, 6000, pin, sec)
L = label(p); ang = []
for r in (20, 30, 40):
    t = np.linspace(0, 2 * math.pi, 3600, endpoint=False); xi = np.clip(np.round(r * np.cos(t) + N / 2).astype(int), 0, N - 1); yi = np.clip(np.round(r * np.sin(t) + N / 2).astype(int), 0, N - 1)
    lab = L[xi, yi]; ch = [t[i] for i in range(len(t)) if lab[i] != lab[i - 1]]
    if len(ch) == 3:
        ch = sorted(ch); d = [math.degrees(ch[1] - ch[0]), math.degrees(ch[2] - ch[1]), 360 - math.degrees(ch[2] - ch[0])]; ang.append(d)
out['R3'] = dict(angles_deg=ang, junction_present=bool(len(ang) > 0))
print('R3', ang, flush=True)
# wall tensions (1D)
def wall(a, b, n=800):
    z = np.linspace(-100, 100, n); hz = z[1] - z[0]; q = np.where(z < 0, VAC[a], VAC[b]).astype(complex)
    for _ in range(40000):
        l = (np.roll(q, 1) + np.roll(q, -1) - 2 * q) / hz**2; q = q + 0.2 * hz**2 * (l - dV(q)); q[0], q[-1] = VAC[a], VAC[b]
    g = np.diff(q) / hz; return float(np.sum(np.abs(g)**2) * hz + np.sum(V(q) - Vmin) * hz)
t01, t02 = wall(0, 1), wall(0, 2)
out['walls'] = dict(t01=t01, t02=t02, ratio=t01 / t02)
print('walls', t01, t02, flush=True)
D1 = out['R1']['survived'] or out['R2']['survived']
species = 2   # analytic: one wall type (all pairs related by Z3 + conjugation) + one junction type (winding +-1 = particle/antiparticle)
D2 = species == 3 and abs(t01 / t02 - 1) < 1e-3
D3 = bool(ang) and all(abs(a - 120) <= 5 for d in ang for a in d)
out.update(D1=dict(pass_=bool(D1)), D2=dict(species=species, pass_=bool(D2), equal_tensions=bool(abs(t01 / t02 - 1) < 1e-3)), D3=dict(pass_=bool(D3)))
json.dump(out, open('z3dips.json', 'w'), indent=1)
print({k: out[k] for k in ('D1', 'D2', 'D3')})
