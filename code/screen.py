"""2D time-dependent Ginzburg-Landau superconductor with gauge field (link variables), cooling through Tc.
Units: lengths in coherence length xi, kappa = lambda/xi. a(T) = 1 - T/Tc.
psi_t = D^2 psi + a psi - |psi|^2 psi + noise ;  A_t = J - kappa^2 curl B ; applied field B0 at the boundary."""
import numpy as np
def run(fext=0.0,N=96,dx=0.5,dt=0.01,kappa=2.0,B0=0.02,tauQ=800,T0=1.5,T1=0.1,noise=0.01,seed=0,record=None,checks=(),halfcount=False):
    res={}; pend=sorted(checks,reverse=True)
    rng=np.random.default_rng(seed); psi=(rng.normal(0,1e-3,(N,N))+1j*rng.normal(0,1e-3,(N,N)))
    Ax=np.zeros((N,N)); Ay=np.zeros((N,N))      # Ax on link (i,j)->(i+1,j); Ay on (i,j)->(i,j+1)
    # gauge: start with A giving uniform B0 (Landau gauge Ay = B0 x)
    x=np.arange(N)*dx; Ay[:]=B0*x[:,None]
    c=N/2-0.5; ang=np.arctan2(np.arange(N)[None,:]-c, np.arange(N)[:,None]-c)
    ex_x=fext*np.angle(np.exp(1j*(ang[1:,:]-ang[:-1,:]))); ex_y=fext*np.angle(np.exp(1j*(ang[:,1:]-ang[:,:-1])))
    ttot=(T0-T1)*tauQ; nst=int(ttot/dt); out=[]
    def B_of(Ax,Ay):   # plaquette (i,j): Ax(i,j)+Ay(i+1,j)-Ax(i,j+1)-Ay(i,j), size (N-1,N-1)
        return (Ax[:-1,:-1]+Ay[1:,:-1]-Ax[:-1,1:]-Ay[:-1,:-1])/dx
    for n in range(nst+1):
        t=n*dt; T=T0-t/tauQ; a=1-T
        Ux=np.exp(-1j*(Ax[:-1,:]*dx+ex_x)); Uy=np.exp(-1j*(Ay[:,:-1]*dx+ex_y))
        lap=np.zeros_like(psi)
        fx=Ux*psi[1:,:]-psi[:-1,:]          # forward differences on x-links
        fy=Uy*psi[:,1:]-psi[:,:-1]
        lap[:-1,:]+=fx; lap[1:,:]-=(psi[1:,:]-np.conj(Ux)*psi[:-1,:])   # backward link
        lap[:,:-1]+=fy; lap[:,1:]-=(psi[:,1:]-np.conj(Uy)*psi[:,:-1])
        lap/=dx*dx                              # Neumann boundaries: missing links contribute nothing
        psi=psi+dt*(lap+a*psi-np.abs(psi)**2*psi)+np.sqrt(2*noise*max(T,0)*dt)/dx*(rng.normal(size=psi.shape)+1j*rng.normal(size=psi.shape))/np.sqrt(2)
        Jx=np.zeros((N,N)); Jy=np.zeros((N,N))
        Jx[:-1,:]=np.imag(np.conj(psi[:-1,:])*Ux*psi[1:,:])/dx; Jy[:,:-1]=np.imag(np.conj(psi[:,:-1])*Uy*psi[:,1:])/dx
        B=np.pad(B_of(Ax,Ay),1,constant_values=B0)      # ghost plaquettes outside carry the applied field
        # curl B on links: for x-link (i,j): dB/dy = (B(i,j) - B(i,j-1)) with padded indexing
        dBy=(B[1:-1,1:]-B[1:-1,:-1])/dx                 # shape (N-1, N)
        dBx=(B[1:,1:-1]-B[:-1,1:-1])/dx                 # shape (N, N-1)
        Ax[:-1,:]+=dt*(Jx[:-1,:]-kappa**2*dBy); Ay[:,:-1]+=dt*(Jy[:,:-1]+kappa**2*dBx)
        if record and (n%int(record/dt)==0): out.append((T,psi.copy(),Ax.copy(),Ay.copy()))
        if halfcount and n%20==0 and T<1.0:
            m_=measure(psi,Ax,Ay,dx=dx)
            if m_['psi']>=0.5*np.sqrt(max(1-T,1e-9)): m_['T']=T; return m_,None
        while pend and T<=pend[0]+1e-12: res[pend.pop(0)]=measure(psi,Ax,Ay,dx=dx)
    out=res if checks else out
    return out,(psi,Ax,Ay)
def measure(psi,Ax,Ay,dx=0.5,edge=16):
    N=psi.shape[0]
    Ux=np.exp(-1j*Ax[:-1,:]*dx); Uy=np.exp(-1j*Ay[:,:-1]*dx)
    gx=np.angle(np.conj(psi[:-1,:])*Ux*psi[1:,:]); gy=np.angle(np.conj(psi[:,:-1])*Uy*psi[:,1:])
    flux=(Ax[:-1,:-1]+Ay[1:,:-1]-Ax[:-1,1:]-Ay[:-1,:-1])*dx
    wind=(gx[:,:-1]+gy[1:,:]-gx[:,1:]-gy[:-1,:]+flux)/(2*np.pi)   # gauge-invariant winding per plaquette
    n=np.rint(wind).astype(int); s=slice(edge,N-1-edge)
    Bin=flux[s,s].mean()/(dx*dx)
    return dict(nv=int(np.abs(n[s,s]).sum()),net=int(n[s,s].sum()),Bin=float(Bin),flux_in=float(flux[s,s].sum()),psi=float(np.abs(psi[s,s]).mean()))
