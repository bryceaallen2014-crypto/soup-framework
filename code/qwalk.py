"""v143: the 2D layer as a local reversible gate network (2D split-step quantum walk).
State psi[x,y,s], s in {0,1}. One step: U = P . S_y . C . S_x . C ; C = coin rotation by theta; S_x moves s=0 -> +x, s=1 -> -x
(same for y); P = exp(-i V(x,y)) bowl phase. Quasi-energy E: U psi = exp(-iE) psi."""
import numpy as np, scipy.sparse as sp
def coin(th): return np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]])
def Uk(kx,ky,th):
    C=coin(th); Sx=np.diag([np.exp(-1j*kx),np.exp(1j*kx)]); Sy=np.diag([np.exp(-1j*ky),np.exp(1j*ky)]); return Sy@C@Sx@C
def free_band(th,ks):
    out=[]
    for k in ks:
        ev=np.linalg.eigvals(Uk(k,0,th)); E=np.sort(-np.angle(ev)); out.append(E[1])   # upper band
    return np.array(out)
def m_eff(th):
    ks=np.linspace(0,0.06,13); E=free_band(th,ks); a=np.polyfit(ks**2,E,1); return 1/(2*a[0]), a[1]
if __name__=="__main__":
    for th in [0.15,0.25]:
        ksx=np.linspace(-0.05,0.05,5); Ex=[free_band(th,[k])[0] for k in ksx]
        Ey=[np.sort(-np.angle(np.linalg.eigvals(Uk(0,k,th))))[1] for k in ksx]
        Ed=[np.sort(-np.angle(np.linalg.eigvals(Uk(k/np.sqrt(2),k/np.sqrt(2),th))))[1] for k in ksx]
        m,E0=m_eff(th); print('theta',th,'rest quasi-energy %.4f (2theta=%.4f)  m_eff %.4f'%(E0,2*th,m))
        print('   isotropy check E(k=0.05) along x, y, diagonal:',round(Ex[-1],6),round(Ey[-1],6),round(Ed[-1],6))
