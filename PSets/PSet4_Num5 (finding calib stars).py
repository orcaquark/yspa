from astropy.io import fits
import matplotlib.pyplot as plt
import numpy as np
from astropy.table import Table
from astropy.visualization import simple_norm, hist
from astropy.wcs import WCS
from astropy.wcs.utils import pixel_to_skycoord
from astropy.coordinates import SkyCoord
import astropy.units as u
import math

# taken from faison in file share
calib_stars_path = "/home/student/Downloads/sn_calibration_stars.csv"
calib_stars_path = "/home/student/Downloads/apass_25.8416958333333_11.9000944444444_0.2_20.csv"
#calib_stars_path = "/home/student/Downloads/star cluster.csv"
ra, dec, sg, sr = np.loadtxt(calib_stars_path, unpack=True, skiprows=1, delimiter=',')
#ra = ra/24. * 360.
size = (18 - sg) * 2
fig_rc, ax_rc = plt.subplots()
sc_rc = ax_rc.scatter(ra, dec, s=size, c='k', label='sg mag')
sc_rc = ax_rc.scatter(ra, dec, s=size, c='k', label='sr mag')
ax_rc.set_xlim(ax_rc.get_xlim()[::-1])

for i, lab in enumerate(sr):
    ax_rc.annotate("%.2f" % lab, (ra[i], dec[i]),fontsize = 6)

plt.xlabel('RA [deg]')
plt.ylabel('Dec [deg]')
plt.title('APASS Stars around 2025pao with Sloan r magnitudes')

fig_gc, ax_gc = plt.subplots()
sc_gc = ax_gc.scatter(ra, dec, s=size, c='k', label='sg mag')
ax_gc.set_xlim(ax_gc.get_xlim()[::-1])


for i, lab in enumerate(sg):
    ax_gc.annotate("%.2f" % lab, (ra[i], dec[i]),fontsize = 6)

plt.xlabel('RA [deg]')
plt.ylabel('Dec [deg]')
plt.title('APASS Stars around 2025pao with Sloan g magnitudes')

#getting file path and assigning header data"

data_dir_r = "/home/student/Documents/IC 4665/plate_solved_cluster_r_stacked.fits"
data_dir_g = "/home/student/Documents/IC 4665/plate_solved_cluster_g_stacked.fits"

hdu_r = fits.open(data_dir_r)
header_r = hdu_r[0].header
wcs_r = WCS(header_r)
hdu_g = fits.open(data_dir_g)
header_g = hdu_g[0].header
wcs_g = WCS(header_g)

# plotting data (not stretched)
data_r=(hdu_r[0].data)
data_g=(hdu_g[0].data)

if data_r[0, 0] < 1 and data_g[0, 0] < 1:
    data_r *= 65535
    data_g *= 65535
data_r = np.int64(data_r)
data_g = np.int64(data_g)

# create normalize for image stretchig
norm_r = simple_norm(data_r, 'log', min_cut=np.percentile(data_r, 0.02))
norm_g = simple_norm(data_g, 'log', min_cut=np.percentile(data_g, 0.02))

# display image
fig_r, ax_r = plt.subplots(subplot_kw={'projection': wcs_r})
im_r = ax_r.imshow(data_r, origin='lower', norm=norm_r, cmap='gray')
fig_g, ax_g = plt.subplots(subplot_kw={'projection': wcs_g})
im_g = ax_g.imshow(data_g, origin='lower', norm=norm_g, cmap='gray')
# inverted grayscale
# cmap='gray_r'
ax_r.set_xlim(ax_r.get_xlim()[::-1])
fig_r.colorbar(im_r, ax=ax_r)
ax_r.set_xlabel("RA")
ax_r.set_ylabel("Dec")
ax_r.set_title("R-Filter")
ax_g.set_xlim(ax_g.get_xlim()[::-1])
fig_g.colorbar(im_g, ax=ax_g)
ax_g.set_xlabel("RA")
ax_g.set_ylabel("Dec")
ax_g.set_title("V-Filter")

plt.show()