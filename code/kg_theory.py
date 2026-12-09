"""Steady circular orbits of the discrete KG-wake map (kgwake.py). x_n = R e^{i n th}.
Balance: C*sum_j S_j (1 - e^{-i j th}) = (1 - e^{-i th})(e^{i th} - 1 + gam) + kappa,
S_j = sin(a_j d_j^2) 2 a_j w_j, d_j = 2R|sin(j th/2)|, a_j = pi/(c2 j), w_j = e^{-j/Me}/j.
Imag part fixes th(R); real part gives kappa(R). Speed u = chord = 2R sin(th/2)."""
import numpy as np
def resid(R,th,C,Me=10,c2=0.14,gam=0.2):
    j=np.arange(1,6*Me+1.); d=2*R*np.abs(np.sin(j*th/2)); a=np.pi/(c2*j); S=np.sin(a*d*d)*2*a*np.exp(-j/Me)/j
    return C*(S*(1-np.exp(-1j*j*th))).sum()-(1-np.exp(-1j*th))*(np.exp(1j*th)-1+gam)
def theory(C,Rs,u_free):
    rows=[]
    for R in Rs:
        ths=np.linspace(0.005,min(1.5,2*np.arcsin(min(0.999,0.6/(2*R)))),400); im=np.array([resid(R,t,C).imag for t in ths])
        roots=[]
        for i in range(len(ths)-1):
            if np.sign(im[i])!=np.sign(im[i+1]):
                t=ths[i]-im[i]*(ths[i+1]-ths[i])/(im[i+1]-im[i]); roots.append(t)
        if not roots: continue
        t=min(roots,key=lambda t:abs(2*R*np.sin(t/2)-u_free)); u=2*R*np.sin(t/2)
        if abs(u-u_free)>0.5*u_free: continue
        rows.append((R,u,resid(R,t,C).real))
    return np.array(rows)
def bands(t):
    R,u,k=t.T; ok=(np.gradient(k,R)<0)&(k>0); out=[];i=0
    while i<len(R):
        if ok[i]:
            j=i
            while j<len(R) and ok[j]: j+=1
            if j-i>=3: out.append(t[i:j])
            i=j
        else: i+=1
    return out
if __name__=="__main__":
    Rs=np.arange(0.2,3.0,0.005)
    for C,uf in [(0.0045,0.21),(0.008,0.296)]:
        t=theory(C,Rs,uf); np.save(f'kgth_{C}.npy',t); print('C',C,'rows',len(t))
        for b in bands(t): print('   R %.2f-%.2f  u %.3f-%.3f  uR %.4f-%.4f'%(b[0,0],b[-1,0],b[0,1],b[-1,1],b[0,0]*b[0,1],b[-1,0]*b[-1,1]))
