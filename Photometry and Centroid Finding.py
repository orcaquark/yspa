from astropy.io import fits
import matplotlib.pyplot as plt
import numpy as np
from astropy.visualization import simple_norm, hist
from astropy.wcs import WCS
from astropy.wcs.utils import pixel_to_skycoord
from astropy.coordinates import SkyCoord
import astropy.units as u
import pandas as pd

def find_centroid(arr):
    x_arr = []
    y_arr = []
    x_cm = 0
    y_cm = 0
    total = 0

    # finds total intensity
    for i in range(len(arr)):
        for j in range(len(arr)):
            total += arr[i][j]

    # y-axis values - creates array of each vertical value in a column added up
    y_value = 0
    for i in range(len(arr)):
        for j in range(len(arr)):
            y_value += arr[i][j] * i
        y_arr.append(y_value)
        y_value = 0

    # x-axis values - creates array of each horizontal value in each row added up
    x_value = 0
    for i in range(len(arr)):
        for j in range(len(arr)):
            x_value += arr[i][j] * j
        x_arr.append(x_value)
        x_value = 0

    # sums up y values
    for i in range(len(y_arr)):
        y_cm += y_arr[i]

    # sums up x values
    for i in range(len(x_arr)):
        x_cm += x_arr[i]

    # finds center of intensity by dividing values by total intensity
    y_cm *= 1/total
    x_cm *= 1/total

    return x_cm, y_cm

# getting file path and assigning header data
data_dir = "/home/student/Documents/2025pao/7-13 T72/r_713-T72-R_stacked_platesolved.fit"
hdu = fits.open(data_dir)
header = hdu[0].header
wcs = WCS(header)

# plotting data (not stretched)
data=np.int64(hdu[0].data)
# inverted grayscale
#plt.imshow(data, origin='lower',cmap='gray_r')
# grayscale
# plt.imshow(data, origin='lower',cmap='gray')
# plt.colorbar()
# plt.show()

# taken from documentation - stretches image
# Create an ImageNormalize object
norm = simple_norm(data, 'log', min_cut=np.percentile(data, 2))

# Display the image
fig, ax = plt.subplots(subplot_kw={'projection': wcs})
im = ax.imshow(data, origin='lower', norm=norm, cmap='gray')
ax.set_xlim(ax.get_xlim()[::-1])
fig.colorbar(im, ax=ax)
ax.set_xlabel("RA")
ax.set_ylabel("Dec")
# end of doc code

# star zoom in and ring
# makes each 2d array and displays the images later
calib_stars_path = "/home/student/Downloads/sn_calibration_stars.csv"
df = pd.read_csv(calib_stars_path)
row_numbers = np.array([40, 34, 35, 42, 59, 19, 57, 54, 51, 44])-2
selected_stars = df.iloc[row_numbers]
ras = selected_stars['radeg'].to_numpy()
decs = selected_stars['decdeg'].to_numpy()

sky_coords = SkyCoord(ra=ras*u.deg, dec=decs*u.deg)

# convert ra and dec to pixel coordinates
x_pix, y_pix = wcs.world_to_pixel(sky_coords)

radius = 9
ring_size = 13

# loop over each star
for idx, (x, y) in enumerate(zip(np.round(x_pix).astype(int), np.round(y_pix).astype(int))):
    # gettinf star and ring images
    star_data = data[y-radius:y+radius+1, x-radius:x+radius+1]
    ring_data = data[y-radius-ring_size:y+radius+ring_size+1, x-radius-ring_size:x+radius+ring_size+1]

    # finding background 
    total_star = np.sum(star_data)
    total_ring = np.sum(ring_data)
    mean_ring = (total_ring - total_star) / (ring_data.size - star_data.size)

    #removing bg and finding total flux
    star_data_no_bg = star_data - mean_ring
    flux = np.sum(star_data_no_bg)
    # rounding for easy seeing
    flux = np.round(flux).astype(int)
    mean_ring = np.round(mean_ring).astype(int)
    print(f'Star {row_numbers[idx]} - Flux: {flux} - Bg: {mean_ring}')

    # graphs of each star and ring
    # zoomed_wcs = wcs.slice((slice(y-radius, y+radius+1), slice(x-radius, x+radius+1)))
    # fig2, ax2 = plt.subplots(subplot_kw={'projection': zoomed_wcs})
    # figr, axr = plt.subplots(subplot_kw={'projection': zoomed_wcs})
    # star_im = ax2.imshow(star_data, origin='lower', cmap='gray')
    # star_ring_im = axr.imshow(ring_data, origin='lower', cmap='gray')
    # fig2.colorbar(star_im, ax=ax2)
    # figr.colorbar(star_ring_im, ax=axr)
    # ax2.set_title(f"Star {row_numbers[idx]}")
    # axr.set_title(f"Star {row_numbers[idx]}")
    # ax2.set_xlabel("RA")
    # ax2.set_ylabel("Dec")
    # axr.set_xlabel("RA")
    # axr.set_ylabel("Dec")


# # histogram of data (auto bin)
# fig3, ax3 = plt.subplots(1, 2, figsize=(10, 4))


# fig3.subplots_adjust(left=0.1, right=0.95, bottom=0.15)
# for i, bins in enumerate([75, 125]):
#     #density = true is normalized frequency, false is frequency
#     hist(data.ravel(), bins=bins, ax=ax3[i], histtype='stepfilled',
#          alpha=0.5, edgecolor='black', density=False)
#     ax3[i].set_xlabel('Brightness Value')
#     ax3[i].set_ylabel('Frequency')
#     ax3[i].set_title(f'Histogram of Data Bins = {bins}',
#                     fontdict=dict(family='monospace'))
    
#     #sets upper limit on brightness size (see maj of data but hot pixels wont change scale badly)
#     #ax3[i].set_xlim(right=10000)
#     ax3[i].set_xlim(left=-100)
#     #y axis scale to see plot better
#     ax3[i].set_yscale('log')
plt.show()
