"""Effective Majorana mass m_bb = |c12^2 c13^2 m1 + s12^2 c13^2 m2 e^{ia} + s13^2 m3 e^{ib}| over Majorana phases,
normal ordering, NuFIT 6.0-like mixing (s12^2 = 0.307, s13^2 = 0.02195) and splittings; also m_beta for tritium."""
import numpy as np, json
s12, s13 = 0.307, 0.02195; c12, c13 = 1 - s12, 1 - s13; d21, d31 = 7.49e-5, 2.513e-3
ph = np.linspace(0, 2 * np.pi, 721); A, B = np.meshgrid(ph, ph)
out = {}
for m1 in [2.3e-3, 4.2e-3, 5.0e-3, 7.3e-3, 8.7e-3]:
    m2, m3 = np.sqrt(m1**2 + d21), np.sqrt(m1**2 + d31)
    mbb = np.abs(c12 * c13 * m1 + s12 * c13 * m2 * np.exp(1j * A) + s13 * m3 * np.exp(1j * B))
    mbeta = np.sqrt(c12 * c13 * m1**2 + s12 * c13 * m2**2 + s13 * m3**2)
    out[f'{1e3*m1:.1f}'] = dict(mbb_min_meV=float(1e3 * mbb.min()), mbb_max_meV=float(1e3 * mbb.max()), mbeta_meV=float(1e3 * mbeta), sum_meV=float(1e3 * (m1 + m2 + m3)))
    print('m1 %4.1f meV: m_bb %.2f - %.2f meV ; m_beta %.1f meV ; sum %.1f meV' % (1e3 * m1, 1e3 * mbb.min(), 1e3 * mbb.max(), 1e3 * mbeta, 1e3 * (m1 + m2 + m3)))
json.dump(out, open('mbb.json', 'w'), indent=1)
