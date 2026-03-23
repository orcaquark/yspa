import os
from astropy.io import fits

# Path to your directory with FITS files
fits_dir = "/home/student/Documents/2025pao/7-29 NewHaven/green lights/2025-07-29_02_50_02Z"

# Replace with the actual filename you want to inspect
filename = "Light_2025oxy_60sec_Bin3_filter-g_-10.0C_gain100_2025-07-29_025757_frame0007.fit"

# Optional: specific keywords to extract from the header
keywords_to_extract = ["JD", "FILTER", "EXPTIME", "TELESCOP", "AIRMASS", "STACKCNT"]
file_path = os.path.join(fits_dir, filename)
with fits.open(file_path) as hdul:
    header = hdul[0].header  # Primary HDU header

    print(f"\n{filename}:")
    for key in keywords_to_extract:
        value = header.get(key, "N/A")
        print(f"  {key}: {value}")