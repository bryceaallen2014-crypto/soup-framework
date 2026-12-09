# Induced (composite) electromagnetism check: the field has no stiffness of its own; all of 1/alpha comes from the charged
# modes it is 'made of' (Zeldovich/Sakharov-type compositeness: alpha_Y^-1(Lambda) = 0). Non-blind: estimated in reasoning first.
import numpy as np, json
MZ=91.1876
aY_meas=(5/3)*59.0          # hypercharge inverse coupling at M_Z (SM normalisation)
bY=41/6                     # SM 1-loop coefficient for alpha_Y
res={}
for name,Lam in (('reduced_Planck',2.435e18),('Planck',1.221e19)):
    pred=bY/(2*np.pi)*np.log(Lam/MZ); res[name]=dict(pred_alphaY_inv_MZ=pred,meas=aY_meas,ratio_meas_over_pred=aY_meas/pred,
      missing_units=aY_meas-pred,needed_bY_from_extra_modes=aY_meas*2*np.pi/np.log(Lam/MZ)-bY)
print(json.dumps(res,indent=1)); json.dump(res,open('induced_em.json','w'),indent=1)
