# NetCDF Weather Explorer

> **Status: an early, simple start.** This repository is the first small step of a larger project I plan to build: an explorer for Earth-science data in netCDF format, starting with weather model output and growing toward Colorado-focused climate analysis. Right now it does one thing, and does it carefully. Expect it to change and grow.

## What it does today

`first_plot.py` opens a real weather-model file, selects one atmospheric level, and draws a map of temperature across North America with Denver marked.

![GFS 500 hPa temperature](images/gfs_500hpa_temperature.png)

In the sample file (GFS model output valid 2010-10-26 12:00 UTC), the script reports about **-23 °C at 500 hPa over Denver**.

## Quick start

```bash
git clone https://github.com/djacksonmorgan3/netcdf-weather-explorer.git
cd netcdf-weather-explorer
pip install -r requirements.txt
./download_data.sh        # fetches data/GFS_test.nc (about 2.5 MB)
python first_plot.py
```

The script prints a summary of the dataset, saves the map to `images/gfs_500hpa_temperature.png`, and prints Denver's 500 hPa temperature.

## How it works

1. **Open** the file with `xarray`, which reads netCDF and keeps the labeled dimensions (`time`, `lat`, `lon`, pressure level).
2. **Select** `Temperature_isobaric` at the 500 hPa level and convert Kelvin to Celsius.
3. **Plot** a latitude/longitude map with Matplotlib and mark Denver (39.7°N, 105°W, which is 255°E in this file's 0-360 longitude convention).

## Lesson learned: check your units

The pressure coordinate in this file (`isobaric3`) is stored in **pascals**, not hectopascals. My first attempt selected `500` and silently got the 10 hPa level (a very cold -53 °C) instead of 500 hPa. The fix is selecting `50000` Pa, and the script now has a comment explaining it. Always inspect `ds.<coord>.attrs` before selecting by value.

## Data and attribution

The sample file `GFS_test.nc` comes from the sample data in Unidata's open-source [MetPy](https://github.com/Unidata/MetPy) repository. It is not stored in this repo (see `.gitignore`); `download_data.sh` fetches it from the original source. All credit for the data goes to Unidata and the original model producers. This project is independent and is not affiliated with or endorsed by Unidata, UCAR, or NOAA.

## Roadmap (planned, not built yet)

- [ ] Plot other variables and levels (wind, humidity, geopotential height)
- [ ] Add a small function-based structure instead of one script, with docstrings
- [ ] Use [MetPy](https://unidata.github.io/MetPy/) for units handling and meteorology calculations
- [ ] Bring in Colorado-focused NOAA/NCAR data and look at trends or anomalies
- [ ] An interactive version (Streamlit or Plotly) to explore levels and variables
- [ ] Tests, and a short write-up of findings

## Tech

Python, xarray, netCDF4, Matplotlib.

## Author

Deajane D. Jackson Morgan, Computer Science and Biology student at the University of Denver. [GitHub](https://github.com/djacksonmorgan3) · [LinkedIn](https://linkedin.com/in/djm101)

## License

MIT. See [LICENSE](LICENSE).
