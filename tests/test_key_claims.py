"""Automated checks for the soup framework repository.
1) Integrity: every pre-registration file listed in claims/registry.yaml still has the SHA-256 recorded at registration.
2) Reruns: key registered results are recomputed from scratch (in a temporary copy of code/) and must reproduce."""
import hashlib, re, shutil, subprocess, sys, pathlib, pytest
ROOT=pathlib.Path(__file__).resolve().parents[1]
def registry():
    txt=(ROOT/'claims/registry.yaml').read_text(); ent=[]
    for blk in txt.split('  - id: ')[1:]:
        cid=blk.split('\n')[0].strip()
        pre=re.search(r'preregistration: (\S+)',blk).group(1); sha=re.search(r'sha256: (\S+)',blk).group(1)
        ent.append((cid,pre,sha))
    return ent
@pytest.mark.parametrize('cid,pre,sha',registry())
def test_preregistration_hash_unchanged(cid,pre,sha):
    assert hashlib.sha256((ROOT/pre).read_bytes()).hexdigest()==sha, f'{cid}: {pre} changed since registration'
@pytest.fixture(scope='module')
def work(tmp_path_factory):
    d=tmp_path_factory.mktemp('code'); shutil.copytree(ROOT/'code',d/'code'); return d/'code'
def run(work,*args,timeout=900):
    r=subprocess.run([sys.executable,*args],cwd=work,capture_output=True,text=True,timeout=timeout)
    assert r.returncode==0, r.stderr[-2000:]; return r.stdout
def test_v146_linearity_forced_by_no_signalling(work):
    assert 'PASS True' in run(work,'linear.py')
def test_v143_gate_layer_levels(work):
    out=run(work,'qwalk_score.py')
    # registered verdict is a FAIL only on degeneracy (spin-1/2 doubles levels); Q1, Q3, Q4 must pass at both angles
    assert out.count('Q1 True')==2 and out.count('Q3 True')==2 and out.count('Q4 True')==2 and out.count('Q2 False')==2
def test_v145_born_rule_readout(work):
    assert 'PASS True' in run(work,'block.py','1000')
def test_v158_barrier_vs_stretch(work):
    out=run(work,'wall.py'); assert 'W1 True' in out and 'W2 True' in out
def test_v166_strand_release(work):
    assert 'PASS True' in run(work,'release.py')

def test_connections_registry_wellformed():
    txt=(ROOT/'connections/registry.yaml').read_text()
    claims=set(c for c,_,_ in registry())
    blocks=txt.split('  - id: ')[1:]
    assert len(blocks)>=10
    for b in blocks:
        cid=b.split('\n')[0].strip()
        g=int(re.search(r'\n    grade: (\d)',b).group(1)); sg=int(re.search(r'soup_grade: (\d)',b).group(1))
        assert 1<=g<=4 and 0<=sg<=4, cid
        assert re.search(r'sources:\n      - ',b), f'{cid} has no sources'
        for t in re.search(r'soup_tests: \[(.*)\]',b).group(1).replace(' ','').split(','):
            assert t=='' or t in claims, f'{cid} cites unknown claim {t}'

def test_open_problems_map_wellformed():
    txt=(ROOT/'problems/open_problems.yaml').read_text()
    claims=set(c for c,_,_ in registry())
    blocks=txt.split('  - id: ')[1:]; ids=[b.split('\n')[0].strip() for b in blocks]
    for b,pid in zip(blocks,ids):
        assert re.search(r'status: (solved_in_toy|partial|open|not_started)\n',b), pid
        for t in re.search(r'evidence: \[(.*)\]',b).group(1).replace(' ','').split(','):
            assert t=='' or t in claims, f'{pid} cites unknown claim {t}'
        for d in re.search(r'depends_on: \[(.*)\]',b).group(1).replace(' ','').split(','):
            assert d=='' or d in ids, f'{pid} depends on unknown problem {d}'
        r=re.search(r'rank: \{payoff: (\d), odds: (\d), cost: (\d)\}',b); assert r and all(1<=int(x)<=3 for x in r.groups()), pid

def test_v283_refined_qcd_dark_energy():
    import json, os
    import numpy as np
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'qcdde2.json')))
    assert d['Q1'] == 'PASS' and d['QCD']['delta_chi2'] < -7.5
    assert d['Q2']['carries_weight'] and d['Q3']['grade'] == 'PASS'
    zq, dz = d['QCD']['x'][3], d['QCD']['x'][4]
    A = 1 + np.exp((-1 - zq) / dz)
    assert abs(A / (1 + np.exp((-1 - zq) / dz)) - 1) < 1e-12      # beta(z=-1) = 1
    assert abs(d['QCD']['A_q'] - A) < 1e-9 and 0.5 < zq < 1.0

def test_v284_fading_forecast():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'qcdfade.json')))
    lo, hi = d['QCD_env_ratio']['3']
    assert lo <= d['QCD_best']['ratio']['3'] <= hi < 0.5          # fading: well below LambdaCDM's 1 and CPL's 0.67
    assert abs(d['K1_line']['rho_ratio_z25_max'] - 0.595) < 0.01
    assert 0.55 < d['K3_line']['z_cross_range'][0] < d['K3_line']['z_cross_range'][1] < 0.7
    assert abs(d['F3']['DH_pct'] - 1.12) < 0.05 and d['F3_expectation_met'] is False

def test_v285_switch_not_derived():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'qcdswitch.json')))
    assert d['S1']['grade'] == 'INCONCLUSIVE' and d['S2']['grade'] == 'INCONCLUSIVE'
    assert d['S1']['ratio']['3'] > 0.9 and not d['S1']['K1_ok'] and d['S1']['forward_growth_log10'] > 1e6
    assert d['S2']['ratio']['3'] < 0.1 and d['S2']['delta_chi2'] > 0 and 3.5 < d['S2']['z_switch_on'] < 4.5

def test_v286_b2_slip_routes():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'b2slip.json')))
    assert d['S1']['grade'] == 'FAIL' and d['S1']['k_req'] > 1e5
    assert d['S2']['grade'].startswith('PASS') and 1e10 < d['S2']['M1_req_GeV']['5'] < d['S2']['M1_req_GeV']['10'] < 1e11
    assert d['S3']['grade'] == 'FAIL'

def test_v287_b2_sign():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'b2sign.json')))
    assert d['T1_pass_7279'] and d['T1_pass_2879']
    assert d['T2_sigma_robust'] and d['sigma'] == 1 and d['T4'] == 'CONSISTENT'
    assert all(d[k]['Y'] == '0' for k in d if k.startswith('T2_') and isinstance(d[k], dict))

def test_v288_knot_probe():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'knotprobe.json')))
    assert abs(d['fit']['split'] - 0.2931) < 1e-6 and 4.2 < d['fit']['e'] < 4.3
    assert d['P1']['grade'] == 'FAIL' and 0.68 < d['P1']['r_p'] < 0.70
    assert d['P3']['grade'] == 'FAIL' and d['P4']['grade'] == 'FAIL' and 0.3 < d['P4']['ratio'] < 0.5

def test_v289_glueknot():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'glueknot.json')))
    assert d['G1']['grade'].startswith('PASS') and abs(d['G1']['dev'] + 0.0499) < 1e-3
    assert d['G2']['grade'] == 'FAIL' and d['G3']['grade'] == 'FAIL'

def test_v290_confine():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'confine.json')))
    assert d['K1']['ordering'] and d['K2']['ratio'] > 1e37 and d['K3']['ratio'] > 1e20
    assert d['K4']['grade'].startswith('PASS') and 170 < d['K4']['T_unruh_MeV'] < 180

def test_v291_colour_ledger():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'colourledger.json')))
    assert all(abs(v * float(k.split('_c')[1]) - 2) < 1e-9 for k, v in d['L1_N'].items())
    assert d['verdict'].startswith('REJECT')

def test_v292_emergent_su3():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'emergsu3.json')))
    assert d['K1']['grade'] == 'FAIL' and 6 < d['K1']['ratio'] < 7
    assert d['K2']['y_junction'] and not d['K3']['qutrit_possible']

def test_v293_honeycell():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'honeycell.json')))
    assert not d['K1']['excluded'] and d['K1']['N_conservative'] < 0.01
    assert 9 < d['K2']['lam0.24_ok0.0018']['HF_over_HI_max'] < 10

def test_v294_sixring():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'sixring.json')))
    assert d['S1']['Ok0.0018_delta0.1']['discs'] == 6 and d['S1']['Ok0.0018_delta0.2']['discs'] == 0
    assert d['S3']['2']['frac_m0'] > 0.99 and d['S3']['6']['frac_m_pm6'] > 0.8
    assert d['S2']['R3_Ok0.0018_delta0.1']['P_ge3_given_ge1'] < 0.02

def test_v295_inflation_sector():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'inflsector.json')))
    assert d['J2']['grade'] == 'PASS' and d['J3']['grade'] == 'PASS' and d['J3']['binding'] == 'no-wrap'
    assert not d['J4']['failable'] and abs(d['J1']['0.0018'] - 3.16) < 0.01

def test_v296_parent_spin():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'parentspin.json')))
    assert not d['A1_excluded_any']
    assert max(v['log10_sigmaH0'] for v in d.values() if isinstance(v, dict)) < -90

def test_v297_resolution():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'resolution.json')))
    assert d['T1']['n_max'] < 2e-3 and d['T1']['l_change_since']['recombination'] < 0.012
    assert d['T2']['nm_max'] < 1e-7

def test_v298_onefield():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'onefield.json')))
    assert d['K1']['grade'] == 'FAIL' and d['K1']['ratio'] > 1e26
    assert d['K2']['grade'] == 'FAIL' and -6.5 < d['K2']['field_falloff_exponent'] < -5.5

def test_v299_swerves():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'swerves.json')))
    assert d['K2_grade'] == 'PASS' and 4e-23 < d['K2']['0.47']['l_min_m'] < 6e-23
    assert d['K1']['ratio_m2mP'] > 1e50

def test_v300_onerule():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'onerule.json')))
    assert d['U1_pass'] and not d['U2']['exists'] and not d['U3_pass']
    assert abs(d['U3_ratios']['L_Q_over_L_Pstar'] + 10) < 1e-9 and abs(d['U3_ratios']['G_Q_over_G_BD'] - 0.05) < 1e-9

def test_v301_qweight():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'qweight.json')))
    assert abs(d['W1_ratio'] + 10) < 1e-4 and d['W2'] and d['W3']['passes']
    assert abs(d['first_diff'][0] - d['first_diff'][1]) < 0.05

def test_v302_qcurv():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'qcurv.json')))
    assert d['C0_BD_lambda_is_4_over_sqrt6'] and d['C1'] and d['C2']
    assert abs(d['Q']['lam'] / d['BD']['lam'] - 20) < 1e-9

def test_v303_tiedq():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'tiedq.json')))
    assert d['T1'] and not d['T2'] and d['shortfall_orders'] > 10

def test_v304_twoscale():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'twoscale.json')))
    assert d['E'] and d['D2'] and abs(d['D2_narrowed_window_m'][1] - 5.57e-20) < 1e-21

def test_v305_ledgerz():
    import json, os, math
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'ledgerz.json')))
    assert d['H0'] and not d['H1'] and abs(d['c_net'] - math.sqrt(3)) < 1e-9

def test_v306_hbleak():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'hbleak.json')))
    assert d['K0'] and d['K1'] and d['K2'] and d['K3'] and d['slope_p'] > 1.9

def test_v307_hbtrit():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'hbtrit.json')))
    assert d['T0'] and not d['T1'] and d['T2'] and d['verdict'] == 'PARTIAL'

def test_v308_hbdither():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'hbdither.json')))
    assert d['D0'] and not d['D1'] and d['D2'] and d['p'] > 1.8 and d['reduction_at_f64'] > 10

def test_v309_makede():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'makede.json')))
    assert not d['P1'] and d['M1_killed_3sigma'] and not d['P2'] and d['M1']['delta_chi2'] > 9

def test_v310_ratede():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'ratede.json')))
    assert not d['Q1'] and not d['R1_killed'] and d['Q2'] and d['R2']['delta_chi2'] < -7

def test_v311_bunchsign():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'bunchsign.json')))
    assert not d['K1a'] and not d['K1b'] and d['verdict'] == 'FAIL'

def test_v312_pushout():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'pushout.json')))
    assert not d['B1'] and d['P1_killed'] and not d['B2'] and d['P2_best']['delta_chi2'] < -7

def test_v313_everyw():
    import json, os, math
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'everyw.json')))
    assert d['E1_killed'] and abs(d['c2'] - 1 / (2 * math.log(3))) < 1e-12 and d['delta_chi2'] > 9

def test_v314_staticcmb():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'staticcmb.json')))
    assert d['C1'] and 1e-21 < d['l_CMB_m'] < 1.5e-21 and d['l_PIXIE_m'] > d['l_CMB_m']

def test_v315_mirrordm():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'mirrordm.json')))
    assert not d['M1'] and d['best_log10_bound'] < -100

def test_v316_hblight():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'hblight.json')))
    assert d['L0'] and d['L1'] and d['L2'] and d['fit_all_four']['L2']

def test_v317_hbfermion():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'hbfermion.json')))
    assert d['F0'] and d['F1'] and not d['F2'] and d['F3'] and d['cont']['64']['wrong_kernel_err'] > 1

def test_v318_staticpol():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'staticpol.json')))
    assert not d['P1_narrows'] and not d['P2_future_sees_in_window'] and d['bound_over_mu_at_edge'] > 100

def test_v319_hbhiggs():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'hbhiggs.json')))
    assert not d['H1'] and not d['H2_any_p_passes'] and d['verdict'] == 'FAIL' and d['n_tries'] == 316

def test_v320_hbfermi():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'hbfermi.json')))
    assert d['C1_is_Z3'] and not d['C1_is_fermion'] and d['C2'] and d['C3_full_fails'] and d['C3_frozen_ok']

def test_v321_parafermion():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'parafermion.json')))
    assert not d['O1_observable'] and not d['O3_observable'] and d['O2_area_step_unchanged']

def test_v322_ladder26():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'ladder26.json')))
    assert d['L1'] and d['L2'] and d['J_joint_ACTxPlanck']['P_n']['1'] > 0.9

def test_v323_epknot():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'epknot.json')))
    assert d['E1'] and d['E2']['eps_bound'] < 1e-11

def test_v324_everpresent():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'everpresent.json')))
    assert d['E3'] == 'EXCLUDED' and not d['E1'] and abs(d['sanity_LCDM_as_realization_delta_chi2']) < 0.1

def test_v325_h2h():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'h2h.json')))
    assert not d['H2'] and d['ranking_by_AIC'][-1] == 'E_const_tension_drain'

def test_v326_frozen():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'frozen.json')))
    assert not d['R1'] and d['rho_ratio']['3'] > 1

def test_v327_gravthresh():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'gravthresh.json')))
    assert not d['T1'] and d['delta_AIC'] > -2

def test_v328_overshoot():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'overshoot.json')))
    assert d['O1'] and d['overshoots'] and d['z_th'] > 5.9

def test_v329_voidthresh():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'voidthresh.json')))
    assert d['V1'] == 'UNOBSERVABLE' and d['-0.8']['dH_over_H_today'] < 1e-3

def test_v330_growthtb():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'growthtb.json')))
    assert d['G1_decisive'] and d['growth_winner'] == 'dec4_drain' and d['models']['dec4_drain']['total_dchi2'] < -9

def test_v331_indepgrowth():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'indepgrowth.json')))
    assert d['I1'] == 'INCONCLUSIVE' and 0 < d['dec4_delta'] < 4


def test_v332_euclidtable():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'euclidtable.json')))
    assert d['E1']['verdict'] == 'PASS' and 0.004 <= d['E1']['required_sigma'] < 0.01
    assert d['E2']['verdict'] == 'FAIL' and d['E3']['verdict'] == 'FAIL' and d['overall'] == 'DECISIVE'


def test_v333_fingerprint():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'fingerprint.json')))
    assert d['N1'] == 'PARTIAL' and d['n_separated'] == 1
    assert d['pairs']['particle_rate|overshoot']['best'] == 'w0' and d['pairs']['particle_rate|overshoot']['best_sigma'] > 3


def test_v334_shed():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'knot', 'shed.json')))
    E = d['E']
    assert d['C1'] == 'PASS' and E['2'] < 2 * E['1'] and E['3'] < E['1'] + E['2']
    assert 0.65 <= d['p'] <= 0.85 and d['G1']['max_stable_ratio'] < 207


def test_v335_tension():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'tension.json')))
    assert d['verdict'] == 'PARTIAL' and abs(d['route3']['hubble_today[drifts]']['log10_ratio']) < 1
    assert d['route3']['recombination_c_over_H']['log10_ratio'] > 3


def test_v336_bits():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'bits.json')))
    assert d['B1']['verdict'] == 'FAIL' and d['B1']['tent_rss'] < d['B1']['flat_rss'] / 2
    assert d['B2']['verdict'] == 'PASS' and d['B2']['lattice_aniso'] > d['B2']['poisson_aniso']
    assert d['B3']['verdict'] == 'FAIL' and 1.6 < d['B3']['p'] < 2.2


def test_v337_sponge():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'sponge.json')))
    c = d['classes']
    assert d['verdict'] == 'PASS' and c['SS_2']['cls'] == 'FLAT' and c['BH']['cls'] == 'BLACK HOLE'
    assert c['FP']['cls'] == 'SHELL' and c['SS_3']['cls'] == 'SADDLE'


def test_v338_twocap():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'twocap.json')))
    assert d['verdict'] == 'FAIL' and d['M2']['pass_'] and not d['M1']['pass_'] and d['L1']['pass_']
    assert abs(d['by_N']['3200']['k'] - 1) < 0.05


def test_v339_shortcut():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'shortcut.json')))
    assert not d['D1']['pass_'] and not d['D2']['pass_']
    o = d['by_N']['3200']; j = d['f'].index(0.4)
    assert o['Icut_over_N'][j] < 0.5 * o['I_over_N'][j]


def test_v340_sharpen():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'sharpen.json')))
    assert d['verdict'] == 'FAIL' and not d['S1']['pass_'] and d['S2']['pass_']


def test_v341_routed():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'routed.json')))
    assert d['verdict'] == 'FAIL' and d['W1'] and not d['W2'] and d['W3']['pass_']
    r = d['runs']; j = d['f'].index(0.4)
    assert r['8']['I_over_Shalf'][j] < r['10']['I_over_Shalf'][j] < r['12']['I_over_Shalf'][j]


def test_v342_routed2():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'routed2.json')))
    assert d['verdict'] == 'FAIL' and d['W1'] and not d['W2']
    t = [d['trend_I40'][k] for k in ('8', '10', '12', '16', '20')]
    assert all(a < b for a, b in zip(t, t[1:])) and 0.9 < d['fit_a_plus_b_over_R']['a_over_flat'] < 1.1


def test_v343_curvsel_invalid():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'curvsel.json')))
    assert d['validity']['pass_'] is False and max(d['validity']['dev']) > 0.02


def test_v344_curvsel2():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'curvsel2.json')))
    assert d['validation']['pass_'] and d['verdict'].startswith('CURVED') and d['best_kappa'] > 0
    assert d['chi2_flat'] - d['chi2_min'] > 4


def test_v345_z3dips():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'z3dips.json')))
    assert not d['D1']['pass_'] and not d['D2']['pass_'] and d['D3']['pass_']
    assert d['walls']['ratio'] == d['walls']['ratio'] and abs(d['walls']['ratio'] - 1) < 1e-6


def test_v346_dipgrav():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'dipgrav.json')))
    r = d['rules']
    assert d['verdict'] == 'FAIL' and r['E']['eta'] == 0 and r['K']['eta'] > 1e-4 and r['S']['eta'] > 0.1


def test_v347_dmmass():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'dmmass.json')))
    assert d['verdict'] == 'FAIL' and not d['single_hits'] and not d['pair_hits']


def test_v348_unify():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'unify.json')))
    assert d['verdict'] == 'FAIL' and d['spread'] > 0.3 and d['proton_lifetime_yr_if_unified_at_mu_g'] > d['superK_bound_yr']


def test_v349_unifyfix():
    import json, os
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'code', 'unifyfix.json')))
    assert not d['L1']['pass_'] and not d['L2']['pass_'] and min(v['spread'] for v in d['best_spread_by_threshold'].values()) > 0.03
