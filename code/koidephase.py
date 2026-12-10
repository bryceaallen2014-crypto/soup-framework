"""v264 (see koidephase_predeclared.md)."""
import mpmath as mp, json
mp.mp.dps=40
me,dme=mp.mpf('0.51099895000'),mp.mpf('0.00000000015'); mm,dmm=mp.mpf('105.6583755'),mp.mpf('0.0000023')
mt,dmt=mp.mpf('1776.93'),mp.mpf('0.09'); r2=mp.sqrt(2)
def ratio(d):  # labelling (fixed after a first run with e and mu swapped, disclosed): tau k=0, e k=1 (cos(d+2pi/3)), mu k=2 (cos(d+4pi/3))
    se=1+r2*mp.cos(d+2*mp.pi/3); sm=1+r2*mp.cos(d+4*mp.pi/3); return (se/sm)**2
def delta_emu(me,mm):
    R=me/mm; return mp.findroot(lambda d: ratio(d)-R, mp.mpf('0.2222'))
d0=delta_emu(me,mm)
dd=mp.sqrt((delta_emu(me+dme,mm)-d0)**2+(delta_emu(me,mm+dmm)-d0)**2)
K1=dict(delta_emu=float(d0),sigma=float(dd),two_ninths=float(mp.mpf(2)/9),diff=float(d0-mp.mpf(2)/9),pull=float((d0-mp.mpf(2)/9)/dd))
K1["grade"]="PASS" if abs(K1["pull"])<3 else "FAIL"
print("K1",K1)
# K2: tau mass from Q=2/3 (M from mu)
def mtau(d):
    M=mp.sqrt(mm)/(1+r2*mp.cos(d+4*mp.pi/3)); return (M*(1+r2*mp.cos(d)))**2
mt_Q=mtau(d0); mt_29=mtau(mp.mpf(2)/9)
K2=dict(mtau_from_Q23=float(mt_Q),pull_PDG=float((mt_Q-mt)/dmt),pull_BelleII=float((mt_Q-mp.mpf('1777.09'))/mp.mpf('0.14')),
        mtau_from_delta29_mu=float(mt_29),pull29_PDG=float((mt_29-mt)/dmt))
# also check Q from that: m_e implied by delta=2/9 with M from mu
M=mp.sqrt(mm)/(1+r2*mp.cos(mp.mpf(2)/9+4*mp.pi/3)); me29=(M*(1+r2*mp.cos(mp.mpf(2)/9+2*mp.pi/3)))**2
K2["me_from_delta29"]=float(me29); K2["me_rel_dev"]=float(me29/me-1)
print("K2",K2)
# K3
Phi=3*d0; sPhi=3*dd; Om=2*mp.pi*(1-mp.cos(mp.pi/4))
cands={"C1 q=1/3":2*mp.pi/3,"C1 q=2/3":4*mp.pi/3,"C1 q=1":mp.mpf(0),"C2 s=1/2":Om/2,"C2 s=1":Om,"C3 Omega/3":Om/3,"C4 Phi=Q (no mechanism)":mp.mpf(2)/3}
K3={}
for k,v in cands.items():
    v=mp.fmod(v,2*mp.pi); K3[k]=dict(value=float(v),diff=float(v-Phi),pull=float((v-Phi)/sPhi))
    print("K3",k,K3[k])
out=dict(K1=K1,K2=K2,K3=dict(Phi=float(Phi),sigma=float(sPhi),cands=K3,passes=[k for k,v in K3.items() if abs(v["pull"])<3 and not k.startswith("C4")]))
json.dump(out,open("koidephase.json","w"),indent=1); print("K3 passes:",out["K3"]["passes"])
