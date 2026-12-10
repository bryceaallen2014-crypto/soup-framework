#!/bin/sh
# Restore the cosmology data that code/cosmo.py reads (not stored in the repo: the Pantheon+ covariance is ~33 MB).
# Added 2026-12-09 (v220). Run from anywhere; files go to /tmp where cosmo.py expects them.
set -e
cd /tmp
[ -d /tmp/bao_data ] || git clone -q --depth 1 https://github.com/CobayaSampler/bao_data /tmp/bao_data
if [ ! -d /tmp/DataRelease ]; then
  git clone -q --depth 1 --filter=blob:none --sparse https://github.com/PantheonPlusSH0ES/DataRelease /tmp/DataRelease
  (cd /tmp/DataRelease && git sparse-checkout set "Pantheon+_Data/4_DISTANCES_AND_COVAR")
fi
ls /tmp/bao_data/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt "/tmp/DataRelease/Pantheon+_Data/4_DISTANCES_AND_COVAR/Pantheon+SH0ES.dat"
