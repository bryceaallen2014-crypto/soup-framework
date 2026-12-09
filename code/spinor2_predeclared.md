# v149 pre-registration: h/m packet with large packets; which mass sets the swirl?
Same method as v148 (spinor.py run/circ; flipped-vortex difference [Gamma(+1)-Gamma(-1)]/2 removes the spin part).
Large packets: s in {40, 48}; theta in {0.15, 0.3}; grid N=224 (s=40), 256 (s=48); radii 0.6 s, 0.8 s.
Candidate masses (theory, fixed): motion (curvature) mass m_eff = 0.3112, 0.6851; rest energy m0 = 2 theta = 0.30, 0.60.
Theory expectation: flow follows group velocity dE/dk = k/m_eff -> packet = 2 pi / m_eff.
P1: [Gamma(+1)-Gamma(-1)]/2 within 5% of 2 pi/m_eff at all 8 (theta, s, r).
P2: at theta=0.3, mean |error| vs 2 pi/m_eff smaller than vs 2 pi/m0.
PASS = P1 and P2. Last planned test on problem 2 in this session.
