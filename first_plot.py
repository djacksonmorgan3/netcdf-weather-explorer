"""First plot with Unidata sample data (GFS model output, netCDF).
Run from the repo root:  python first_plot.py
Install once:  pip install xarray netCDF4 matplotlib
"""
import xarray as xr
import matplotlib.pyplot as plt

# 1. Open the file. xarray reads netCDF and keeps the labels (time, lat, lon).
ds = xr.open_dataset("data/GFS_test.nc")
print(ds)  # look at dimensions, coordinates and data variables

# 2. Pick a variable and one pressure level. CHECK UNITS: ds.isobaric3.attrs says 'Pa',
#    so 500 hPa is 50000 Pa. (Using 500 would silently pick the 10 hPa level!)
temp = ds["Temperature_isobaric"].squeeze()          # drops the length-1 time dimension
t500 = temp.sel(isobaric3=50000, method="nearest") - 273.15   # Kelvin -> Celsius

# 3. Plot it. lon here runs 0-360 (210 = 150W), covering North America.
fig, ax = plt.subplots(figsize=(9, 5))
t500.plot(ax=ax, x="lon", y="lat", cmap="coolwarm", cbar_kwargs={"label": "deg C"})
ax.set_title("GFS 500 hPa temperature")

# 4. Mark Denver (39.7N, 105W = 255E) so it is about your own backyard.
ax.plot(255, 39.7, "k*", markersize=14)
ax.annotate("Denver", (255, 39.7), xytext=(5, 5), textcoords="offset points")

plt.savefig("images/gfs_500hpa_temperature.png", dpi=150, bbox_inches="tight")
print("Saved images/gfs_500hpa_temperature.png")
print("Denver 500 hPa temp:", float(t500.sel(lat=39.7, lon=255, method="nearest")), "C")
