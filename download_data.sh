#!/usr/bin/env bash
# Downloads the sample GFS netCDF file from Unidata's MetPy repository into data/.
set -euo pipefail
mkdir -p data
curl -L -o data/GFS_test.nc \
  https://raw.githubusercontent.com/Unidata/MetPy/main/staticdata/GFS_test.nc
echo "Saved data/GFS_test.nc"
