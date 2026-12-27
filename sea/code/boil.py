"""Boiling instead of a popping balloon: weak spots = heat flickers, rate ~ T^4 exp(-S). Standard thermal-nucleation estimate, not blind."""
import numpy as np
MP=1.22e19
for k in (1,2,3):                     # S ~ T^k-like dependence: burst speed b = k*S
    for v in (.58,.1,.01):
        T=1e14
        for _ in range(100):
            S=4*np.log(MP/(1.66*np.sqrt(106.75))/T)   # about one bubble per patch per expansion time
            b=k*S; T=9.3e14*(v/.58)/(b**3/8/np.pi)**(1/3)
        print(f'k={k} relief {v}c: barrier S={S:.0f}, burst speed b={b:.0f}, bubbles per patch {b**3/8/np.pi:.1e}, burst at {T:.1e} GeV; if hands 99% cancel: {T*100**(1/3):.1e}')
