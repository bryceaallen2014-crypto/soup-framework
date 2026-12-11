"""v278 (see reflect_predeclared.md)."""
import numpy as np, json
sf=json.load(open('signflip.json')); nm=json.load(open('numass2.json'))['N1']
S=np.roll(np.eye(3),1,axis=1); P=np.array([[1,0,0],[0,0,1],[0,1,0]],float)
lam=np.array(sf['S2']['eigs']); Mc=lam.sum()/3; d=sf['S2']['delta_nu']
H=Mc*np.eye(3)+Mc/np.sqrt(2)*(np.exp(1j*d)*S+np.exp(-1j*d)*S.T)   # eigenvalues lambda (units of sqrt(eV))
target=np.sort(lam**2)
out={'sanity_PSP_equals_Sinv':float(np.abs(P@S@P-S.T).max()),'sanity_PHtP_equals_H':float(np.abs(P@H.T@P-H).max())}
J1={}
for j in range(3):
    Pj=P@np.linalg.matrix_power(S,j); mn=H@Pj@H.T
    sv=np.sort(np.linalg.svd(mn,compute_uv=False))
    J1[j]=dict(max_rel_dev=float(np.max(np.abs(sv-target)/target)),symmetric_dev=float(np.abs(mn-mn.T).max()),
               Pj_symmetric=bool(np.allclose(Pj,Pj.T)),heavy_masses=np.abs(np.linalg.eigvals(Pj)).tolist())
out['J1']=J1; out['J1_grade']='PASS' if all(v['max_rel_dev']<1e-12 for v in J1.values()) else 'FAIL'
out['J2_grade']='PASS' if all(v['symmetric_dev']<1e-12 and v['Pj_symmetric'] for v in J1.values()) else 'FAIL'
m=target; Q=m.sum()/(np.sqrt(m).sum())**2   # Koide uses signed roots: recompute with lambda signs
Qs=(lam**2).sum()/lam.sum()**2
out['J3']=dict(Q_signed=float(Qs),sum_eV=float(m.sum()),v266_sum=nm['sum'],grade='PASS' if abs(Qs-2/3)<1e-12 and abs(m.sum()-nm['sum'])<1e-12 else 'FAIL')
v=174.1e9  # eV (v/sqrt2)
out['J4']=dict(M_R_GeV_for_y1=float(v**2/m.max()/1e9))
# J5: Takagi of m_nu = H P H^T in Fourier basis
F=np.exp(2j*np.pi*np.outer(np.arange(3),np.arange(3))/3)/np.sqrt(3)
mF=F.conj().T@(H@P@H.T)@F.conj()
out['J5_mass_basis_offdiag']=float(np.abs(mF-np.diag(np.diag(mF))).max()); out['J5_diag']=[complex(x).__repr__() for x in np.diag(mF)]
ph=np.angle(np.diag(mF)); out['J5_majorana_phases_rel']=[float((p-ph[0])%(2*np.pi)) for p in ph]
s12,s13=0.3036,0.02215; c12,c13=1-s12,1-s13
mm=np.sort(m)  # NO: m1<m2<m3
# assign diag phases to sorted masses
diag=np.diag(mF); order=np.argsort(np.abs(diag)); phs=np.angle(diag[order]); phs-=phs[0]
vals=[abs(c12*c13*mm[0]+s12*c13*mm[1]*np.exp(1j*phs[1])+s13*mm[2]*np.exp(1j*(phs[2]-2*dcp))) for dcp in np.linspace(0,2*np.pi,721)]
out['J5_mbb_meV']=[float(min(vals)*1e3),float(max(vals)*1e3)]
out['J6']='same Fourier basis diagonalises charged-lepton and neutrino circulants: no mixing from this construction (PMNS unexplained, as before)'
out['overall']='PASS' if out['J1_grade']==out['J2_grade']==out['J3']['grade']=='PASS' else 'FAIL'
print(json.dumps(out,indent=1)); json.dump(out,open('reflect.json','w'),indent=1)
