"""v214: robustness of reading C's R to fluctuating dark energy. See RvsLambda_predeclared.md"""
import numpy as np, math, json
Om, Or = 0.31, 9e-5; OL = 1 - Om - Or
Ngrid = np.linspace(math.log(1e-6), 0.0, 6000); dN = Ngrid[1]-Ngrid[0]
def smooth_noise(rng):
    w = rng.normal(size=Ngrid.size)
    k = np.exp(-0.5*((np.arange(-600, 601)*dN)/1.0)**2); k /= np.sqrt((k**2).sum())
    x = np.convolve(w, k, mode="same"); return x/np.std(x)
def R_of(eps, rng):
    a = np.exp(Ngrid)
    base = Om*a**-3 + Or*a**-4 + OL
    E2 = base*(1 + eps*smooth_noise(rng)) if eps > 0 else base
    if np.any(E2 <= 0): return None
    lnH = 0.5*np.log(E2); dlnH = np.gradient(lnH, dN)
    Omm = Om*a**-3/E2
    p, dp = 0.0, 0.0; phi = np.empty_like(Ngrid)
    for i in range(Ngrid.size):
        phi[i] = p
        ddp = -(3 + dlnH[i])*dp + 3*Omm[i]
        dp += ddp*dN; p += dp*dN
    f = lambda z: np.interp(-math.log(1+z), Ngrid, phi)
    return (phi[-1]-f(8))/(phi[-1]-f(1100))
rng = np.random.default_rng(7)
out = {"eps0": R_of(0, rng)}
for eps in (0.01, 0.03, 0.1, 0.3):
    Rs = [r for r in (R_of(eps, rng) for _ in range(300)) if r is not None]
    out[str(eps)] = dict(n=len(Rs), median=float(np.median(Rs)), lo95=float(np.percentile(Rs, 2.5)), hi95=float(np.percentile(Rs, 97.5)))
print(json.dumps(out, indent=1)); json.dump(out, open("code/RvsLambda.json", "w"), indent=1)
