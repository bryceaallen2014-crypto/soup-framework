"""Swap DESI DR2 Lya BAO (z=2.33) for the joint Lya AP+BAO result (arXiv:2607.27410), correlation assumed -0.4306."""
import numpy as np, drivers, cosmo
C = np.linalg.inv(cosmo.bao_icov); s = (0.066, 0.33); r = -0.4306
for i in (11, 12): C[i, :] = 0; C[:, i] = 0
C[11, 11], C[12, 12] = s[0]**2, s[1]**2; C[11, 12] = C[12, 11] = r * s[0] * s[1]
cosmo.bao.loc[11, 'v'] = 8.600; cosmo.bao.loc[12, 'v'] = 39.32; cosmo.bao_icov = np.linalg.inv(C)
