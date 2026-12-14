"""SEA-T7 nukoide (pre-registered in sea/nukoide_predeclared.md). Rule: r_k = M (1 + sqrt2 cos(delta + 2 pi k/3)), m_k = r_k^2."""
import math
s2=math.sqrt(2)
def masses(dl): return sorted((1+s2*math.cos(dl+2*math.pi*k/3))**2 for k in range(3))
def signs(dl): return [1+s2*math.cos(dl+2*math.pi*k/3) for k in range(3)]
inputs={"NuFIT 6.0 (with SK-atm, global)":dict(d21=7.49e-5,NO=2.534e-3,IO=2.510e-3),
        "NuFIT 6.0 (IC19 w/o SK-atm)":dict(d21=7.49e-5,NO=2.513e-3,IO=2.484e-3)}
s12,s13=0.308,0.0222
def solve(target,ordering):
    sols=[];N=200000;prev=None
    for i in range(N+1):
        dl=math.pi/3*i/N    # delta and delta+2pi/3, -delta give the same set; [0, pi/3] covers all
        a,b,c=masses(dl)
        if c-a<=0: prev=None; continue
        R=(b*b-a*a)/(c*c-a*a) if ordering=="NO" else (c*c-b*b)/(c*c-a*a)
        f=R-target
        if prev is not None and prev[1]*f<0: sols.append(dl)
        prev=(dl,f)
    return sols
for name,v in inputs.items():
    print("==",name)
    for o in ("NO","IO"):
        target=v["d21"]/v[o]; sols=solve(target,o)
        if not sols: print(f"  {o}: no solution"); continue
        for dl in sols:
            a,b,c=masses(dl); scale=math.sqrt(v[o]/(c*c-a*a))   # mass units: eV per (normalized M^2 * value)
            # masses here are M^2*(...)^2; choose M^2 = scale so that splittings match
            ma,mb,mc=a*scale,b*scale,c*scale
            if o=="NO": m1,m2,m3=ma,mb,mc
            else: m3,m1,m2=ma,mb,mc
            tot=m1+m2+m3; mbeta=math.sqrt((1-s13)*(1-s12)*m1*m1+(1-s13)*s12*m2*m2+s13*m3*m3)
            neg=sum(1 for r in signs(dl) if r<0)
            print(f"  {o}: delta={dl:.4f} rad  negative roots={neg}  m1={m1*1e3:.3f} m2={m2*1e3:.3f} m3={m3*1e3:.3f} meV  sum={tot:.5f} eV  m_beta={mbeta*1e3:.2f} meV")
print("cosmology: DESI DR2 + CMB (LambdaCDM) sum < 0.064 eV (95%); oscillation floor NO ~0.0587-0.059, IO ~0.10 eV")
