import numpy as np, json, itertools
c=2.99792458e8; hbar=1.054571817e-34; G0=6.67430e-11; eV=1.602176634e-19
Mpc=3.0856775814913673e22; yr=3.15576e7
H0=67.4e3/Mpc; OL=0.685; Om=1-OL; q0=Om/2-OL
hc_eVm=1.973269804e-7
R={}
# ---- S1 horizon-set: G ∝ H^2 at fixed medium density
Gdot_S1=2*(-(1+q0))*H0*yr
H_bbn=H0*np.sqrt(Om*1e27+ 9e-5*1e36)  # z~1e9, radiation dominated (Omega_r~9e-5)
R['S1']=dict(Gdot_over_G_per_yr=Gdot_S1, LLR=7.6e-14, factor_over_bound=abs(Gdot_S1)/7.6e-14,
             G_BBN_over_G0=(H_bbn/H0)**2, verdict='FAIL')
# ---- S2 baryon count in Hubble sphere, Dirac G ∝ N^-1/2
rho_c=3*H0**2/(8*np.pi*G0); Ob=0.0493; mp=1.67262192e-27
N=Ob*rho_c*(4/3*np.pi*(c/H0)**3)/mp
dlnN=(-3*H0 + 3*(1+q0)*H0)   # n_b ~ a^-3, R_H^3 ~ H^-3
Gdot_S2=-0.5*dlnN*yr
MP2_over_mp2=hbar*c/(G0*mp**2)
R['S2']=dict(N_baryons_horizon=N, sqrtN=np.sqrt(N), MP2_over_mp2=MP2_over_mp2,
             Gdot_over_G_per_yr=Gdot_S2, factor_over_bound=abs(Gdot_S2)/7.6e-14, verdict='FAIL')
# ---- S3 exponential numerology
alpha=1/137.035999
masses={'m_e':0.51099895e-3,'m_p':0.93827209,'v':246.21965,'m1':2.28e-12}  # GeV
MPs={'Planck':1.220890e19,'reduced':2.435e18}
ks=sorted(set(p/q for p in range(1,5) for q in range(1,5)))
hits=[]
for (mn,m),(pn,MP),k in itertools.product(masses.items(),MPs.items(),ks):
    d=np.log(MP/m)-k/alpha; hits.append((abs(d),mn,pn,k,d))
hits.sort(); best=hits[0]
# look-elsewhere: random targets with same spread of ln(MP/m)
rng=np.random.default_rng(1); L=np.array([np.log(MP/m) for m in masses.values() for MP in MPs.values()])
kk=np.array(ks)/alpha
def chance(tol,n=20000):
    t=rng.uniform(L.min()-5,L.max()+5,(n,len(L)))
    return np.mean(np.min(np.abs(t[:,:,None]-kk[None,None,:]),axis=(1,2))<tol)
R['S3']=dict(best=dict(mass=best[1],MP=best[2],k=best[3],dlnMP=best[4],G_error_pct=100*(np.exp(2*abs(best[4]))-1)),
             top3=[dict(mass=h[1],MP=h[2],k=h[3],dln=h[4]) for h in hits[:3]],
             chance_at_best_tolerance=chance(best[0]), required_dln=1e-5, verdict='FAIL')
# ---- S4 bit density (Jacobson) + Padmanabhan consistency
lP=np.sqrt(hbar*G0/c**3); RH=c/H0
eta=1/(4*lP**2)                   # bits per m^2
S_H=np.pi*RH**2/lP**2             # horizon bits A/4lP^2
dSdt=2*np.pi*RH*c*(1+q0)/lP**2    # bits per second written (R=c/H, dR/dt=c(1+q))
# Padmanabhan in Planck units: dV/dt = N_sur - N_bulk  (check identity numerically)
tP=lP/c; Hp=H0*tP
lhs=4*np.pi*(1+q0)/Hp**2
rho=3*Hp**2/(8*np.pi); rp3=rho*(Om-2*OL)
rhs=4*np.pi/Hp**2 + 2*rp3*(4*np.pi/(3*Hp**3))*(2*np.pi/Hp)
R['S4']=dict(bit_spacing_m=2*lP, bits_per_m2=eta, horizon_bits=S_H, bits_written_per_sec=dSdt,
             bits_written_per_year=dSdt*yr, padmanabhan_residual=float(rhs/lhs-1),
             note='(c) is an identity once G is given: consistency, not derivation', verdict='PASS (reformulation)')
# ---- S5 neutrino link
rhoL=3*H0**2*OL*c**2/(8*np.pi*G0)/eV        # eV/m^3
m1_imp=(rhoL*hc_eVm**3)**0.25*1e3           # meV
R['S5']=dict(m1_implied_meV=m1_imp, registered=2.279, diff_pct=100*(2.279/m1_imp-1),
             G_implied_over_G=(m1_imp/2.279)**4,
             caveat='registered 2.279 meV was itself set from rho_DE (which used G): circular until m1 is measured independently',
             sum_mnu_meV=2.279+np.sqrt(2.279**2+75.0)+np.sqrt(2.279**2+2511.0),
             verdict='PASS-as-worded, NOT independent')
json.dump(R,open('strength.json','w'),indent=1,default=float)
print(json.dumps(R,indent=1,default=float))
