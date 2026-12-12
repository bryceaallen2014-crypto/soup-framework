"""v331 (see indepgrowth_predeclared.md): KiDS-Legacy S8 and ACT DR6 lensing S8_CMBL vs v330 model amplitudes."""
import json
g = json.load(open('growthtb.json'))['models']
data = dict(KiDS_S8=(0.815, 0.0185), ACT_S8CMBL=(0.818, 0.022))
rep = dict(ACTxDESI_S8=(0.772, 0.040), ACT_SPT_Planck_S8CMBL=(0.825, 0.014))
out = {}
for k, m in g.items():
    s8, S8 = m['sigma8'], m['S8']; Om = 0.3 * (S8 / s8)**2; S8L = s8 * (Om / 0.3)**0.25
    pulls = dict(KiDS=(S8 - data['KiDS_S8'][0]) / data['KiDS_S8'][1], ACT=(S8L - data['ACT_S8CMBL'][0]) / data['ACT_S8CMBL'][1])
    out[k] = dict(S8=S8, S8_CMBL=S8L, Omega_m=Om, pulls=pulls, chi2=pulls['KiDS']**2 + pulls['ACT']**2,
                  reported_pulls=dict(ACTxDESI=(S8 - rep['ACTxDESI_S8'][0]) / rep['ACTxDESI_S8'][1], ACT_SPT_Planck=(S8L - rep['ACT_SPT_Planck_S8CMBL'][0]) / rep['ACT_SPT_Planck_S8CMBL'][1]))
c0 = out['LCDM']['chi2']
for v in out.values(): v['delta_chi2_vs_LCDM'] = v['chi2'] - c0
d4 = out['dec4_drain']['delta_chi2_vs_LCDM']
verdict = 'CONFIRMED' if d4 <= 0 else ('REFUTED' if d4 >= 4 else 'INCONCLUSIVE')
res = dict(models=out, I1=verdict, dec4_delta=d4)
json.dump(res, open('indepgrowth.json', 'w'), indent=1); print(json.dumps(res, indent=1))
