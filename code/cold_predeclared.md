# v161 pre-registration (cold: nothing computed before this file was hashed)
Removes v160's free relaxation shape q. Wall tension = pressure difference across the wall. Inside pressure rises in
proportion to the light inside (fraction s), from 0 at opening to the outside value when full:
  tau(a(s)) = tau_max * (1 - s), on the stable branch 1 <= a <= a_sp,
with the SAME equation of state as v160: tau(a) ~ (a^-(n+d) - a^-d), d=3, n=1 (gravity), a_sp = 4/3.
Matter ratio = 3.42e-5 x integral_0^1 exp(-B(a(s))) ds, B(a) from v158. Needed 1.5e-10.
H1: ratio within a factor 10 of 1.5e-10 (same convention as v151/v156/v160).
H2 (stricter, reported and scored separately): within a factor 3.
Recorded either way.
