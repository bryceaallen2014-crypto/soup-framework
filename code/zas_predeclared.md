# v220 pre-registration: the held dark-energy variant - Zwane-Afshordi-Sorkin everpresent Lambda (model 2) vs LambdaCDM (numerics)
Date 2026-12-09 20:40. Claude, own intuition. Spends DE1's last variant (3 of 3) on the published prior-art model, replacing the
orphaned ever2 runs (no baseline, unknown provenance) with a clean comparison on one likelihood.
Data (fetched 2026-12-09): DESI DR2 BAO (CobayaSampler/bao_data, desi_gaussian_bao_ALL_GCcomb, 13 numbers), Planck 2018 distance
priors (cosmo.py), Pantheon+ (PantheonPlusSH0ES/DataRelease, STAT+SYS, z > 0.01, M marginalised).
Models: LambdaCDM (h, wb, wc fitted, Nelder-Mead as run_fits.py). ZAS model 2 = code/ever2.py: Omega_DE(ln a) = tanh(G), G a Gaussian
process, alpha = 0.8824, mu = 0.9804 (the values in the orphaned runs). 4000 histories (seed 1), the best 10 refit in (wb, wc), as ever2_run.py.
Z1 PASS if the best ZAS history has chi2 <= chi2_LCDM + 6 (generous: picking the best of 4000 random histories already favours ZAS).
   FAIL if chi2_ZAS,best - chi2_LCDM > 6.
Z2 Record per-dataset chi2 (BAO, CMB, SN) for both, and the BAO chi2 of LambdaCDM (to check the orphaned runs' 146+ against a baseline).
Z3 Record CPL (w0, wa) on the same likelihood as a sanity check against DESI's published direction (w0 > -1, wa < 0).
If Z1 FAILS, DE1 is closed with all 3 variants spent.
