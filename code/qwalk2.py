import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
H2=np.array([[1,1],[1,-1]])/np.sqrt(2)
def build(N,th,wb,m):
    I=sp.identity(N,format='csr'); I2=sp.identity(2,format='csr')
    Tp=sp.csr_matrix(np.roll(np.eye(N),1,0)); Tm=Tp.T.tocsr()
    P0=sp.csr_matrix(np.diag([1,0])); P1=sp.csr_matrix(np.diag([0,1]))
    C=sp.kron(sp.kron(I,I),sp.csr_matrix([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]]))
    Sx=sp.kron(sp.kron(Tp,I),P0)+sp.kron(sp.kron(Tm,I),P1)
    Hh=sp.kron(sp.kron(I,I),sp.csr_matrix(H2)); Sy=Hh@(sp.kron(sp.kron(I,Tp),P0)+sp.kron(sp.kron(I,Tm),P1))@Hh
    x=np.arange(N)-N/2+0.5; X,Y=np.meshgrid(x,x,indexing='ij'); V=0.5*m*wb**2*(X**2+Y**2)
    P=sp.diags(np.repeat(np.exp(-1j*V.ravel()),2))
    return (P@Sy@C@Sx@C).tocsc(), X, Y
def levels(N,th,wb,m,k=12):
    U,X,Y=build(N,th,wb,m); E0=2*th+wb*1.5; sig=np.exp(-1j*E0)
    ev,vec=sla.eigs(U,k=k,sigma=sig); E=-np.angle(ev); o=np.argsort(E); return E[o],vec[:,o],X,Y
