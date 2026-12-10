"""v264 post hoc (NOT graded; added after K1-K3): if delta = 2/9 is exact and r (i.e. Q) floats, fit r and M to m_e, m_mu and
predict m_tau; compare with the Q = 2/3-exact prediction. Which is exact could be decided by a precise tau mass."""
import mpmath as mp, json
mp.mp.dps=40
me,mm=mp.mpf('0.51099895000'),mp.mpf('105.6583755'); d=mp.mpf(2)/9
f=lambda r: ((1+r*mp.cos(d+2*mp.pi/3))/(1+r*mp.cos(d+4*mp.pi/3)))**2-me/mm
r=mp.findroot(f,mp.sqrt(2)); M=mp.sqrt(mm)/(1+r*mp.cos(d+4*mp.pi/3)); mt=(M*(1+r*mp.cos(d)))**2
Q=(me+mm+mt)/(mp.sqrt(me)+mp.sqrt(mm)+mp.sqrt(mt))**2
out=dict(r=float(r),r_minus_sqrt2=float(r-mp.sqrt(2)),mtau_delta29_exact=float(mt),Q=float(Q),Q_minus_2_3=float(Q-mp.mpf(2)/3),
         mtau_Q23_exact=1776.9690270830135,separation_MeV=float(mt-mp.mpf('1776.9690270830135')))
print(out); json.dump(out,open("koidephase_posthoc.json","w"),indent=1)
