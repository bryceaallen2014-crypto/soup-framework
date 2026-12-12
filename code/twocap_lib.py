"""Shared pieces of twocap.py (v338) for v339: same generator, same seed, same call order."""

import json, math, numpy as np
from flat_twocap import flatI
rng = np.random.default_rng(338)
def rank3(M):
    M = (M % 3).astype(np.int16)
    if M.shape[0] > M.shape[1]: M = M.T.copy()
    r = 0; rows, cols = M.shape
    for c in range(cols):
        if r == rows: break
        piv = np.nonzero(M[r:, c])[0]
        if len(piv) == 0: continue
        p = r + piv[0]
        if p != r: M[[r, p]] = M[[p, r]]
        if M[r, c] == 2: M[r] = (M[r] * 2) % 3
        nz = np.nonzero(M[:, c])[0]; nz = nz[nz != r]
        if len(nz): M[nz] = (M[nz] - np.outer(M[nz, c], M[r])) % 3
        r += 1
    return r
def sphere(N):
    i = np.arange(N) + 0.5; z = 1 - 2 * i / N; ph = math.pi * (1 + 5**0.5) * i
    s = np.sqrt(1 - z**2); return np.stack([s * np.cos(ph), s * np.sin(ph), z], 1)
def ss2(X, N):
    d0 = math.sqrt(4 * math.pi / N); D = np.sqrt(np.clip(2 - 2 * X @ X.T, 1e-30, None)); np.fill_diagonal(D, np.inf)
    base = (D / d0)**-2.0; lo, hi = 1e-6, 1e3
    for _ in range(60):
        c = math.sqrt(lo * hi); deg = np.minimum(1, c * base).sum(1).mean(); lo, hi = (c, hi) if deg < 6 else (lo, c)
    A = np.triu(rng.random((N, N)) < np.minimum(1, c * base), 1)
    W = np.triu(rng.integers(1, 3, size=(N, N)).astype(np.int8) * A, 1); return (W + W.T).astype(np.int8)
