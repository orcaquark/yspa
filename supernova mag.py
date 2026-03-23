from astropy.io import fits
import matplotlib.pyplot as plt
import numpy as np
from astropy.table import Table
from astropy.visualization import simple_norm, hist
from astropy.wcs import WCS
from astropy.wcs.utils import pixel_to_skycoord
from astropy.coordinates import SkyCoord
import astropy.units as u
import pandas as pd
import math

# telescope settings
# base is t72
tele = 1
m = 1

if tele == 30:
    m=0.359/0.81

if tele == 1: #new haven one its fucky ok idk if this is right kinda maybe is
    #m = 0.359/0.345
    m = 0.6


# getting file path and assigning header data
# CHANGE FILE PATH HERE, GET FOR GREEN AND RED
# data_dir_r = "/home/student/Documents/2025pao/7-12 T30/7-12 T30 plate solved R stacked.fit"
# data_dir_g = "/home/student/Documents/2025pao/7-12 T30/7-12 T30 plate solved V Stacked.fit"
# data_dir_r = "/home/student/Documents/2025pao/7-13 T30/plate solved 7_13R_stacked.fit"
# data_dir_g = "/home/student/Documents/2025pao/7-13 T30/platesolved_7_13V_stacked.fit"
# data_dir_r = "/home/student/Documents/2025pao/7-13 T72/r_713-T72-R_stacked_platesolved.fit"
# data_dir_g = "/home/student/Documents/2025pao/7-13 T72/r_713-T72-V_stacked_platesolved.fit"
# data_dir_r = "/home/student/Documents/2025pao/7-15 T72/7-15 T72 plate solved R Stacked.fit"
# data_dir_g = "/home/student/Documents/2025pao/7-15 T72/7-15 T72 plate solve V Stacked.fit"
# data_dir_r = "/home/student/Documents/2025pao/7-19 NewHaven/plate solved 7-19 New Haven R_stacked.fit"
# data_dir_g = "/home/student/Documents/2025pao/7-19 NewHaven/plate solved 7-19 New Haven G_stacked.fit"
data_dir_r = "/home/student/Documents/2025pao/7-29 NewHaven/plate solved 729 red.fits"
data_dir_g = "/home/student/Documents/2025pao/7-29 NewHaven/plate solved 729 green.fits"

hdu_r = fits.open(data_dir_r)
header_r = hdu_r[0].header
wcs_r = WCS(header_r)
hdu_g = fits.open(data_dir_g)
header_g = hdu_g[0].header
wcs_g = WCS(header_g)

# plotting data (not stretched)
data_r=(hdu_r[0].data)
data_g=(hdu_g[0].data)

# kinda works
if data_r[0, 0] < 1 and data_g[0, 0] < 1:
    data_r *= 65535
    data_g *= 65535
data_r = np.int64(data_r)
data_g = np.int64(data_g)

# create normalize for image stretchig
norm_r = simple_norm(data_r, 'log', min_cut=np.percentile(data_r, 2))
norm_g = simple_norm(data_g, 'log', min_cut=np.percentile(data_g, 2))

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

# finding flux
calib_stars_path = "/home/student/Downloads/sn_calibration_stars.csv"
df = pd.read_csv(calib_stars_path) 

# INSERT CALIBRATION STAR ROWS HERE
# testing tows (only 5 around sn)
#row_numbers = np.array([40, 34, 35])-2
# 10 close and around sn
#row_numbers = np.array([40, 34, 35, 42, 59, 19, 57, 54, 51, 44])-2
# normalize the data jeff calib stars
row_numbers = np.array([19, 28, 29, 32, 34, 35, 37, 40, 41, 42, 43, 44, 45, 46, 49, 51, 54, 57, 59, 63])-2

selected_stars = df.iloc[row_numbers]

def find_lsrl(x, y):
    x_squared = x**2
    xy = x*y
    N = len(x)

    sum_x = np.sum(x)
    sum_y = np.sum(y)
    sum_x_squared = np.sum(x_squared)
    sum_xy = np.sum(xy)
    matrix_1 = np.array([[sum_y], [sum_xy]])
    pre_inverse_matrix = np.array([[N, sum_x], [sum_x, sum_x_squared]])

    inverse_matrix = np.linalg.inv(pre_inverse_matrix)

    solution = np.dot(inverse_matrix, matrix_1)

    intercept = solution[0]
    slope = solution[1]

    y_p = slope * x + intercept

    residual_squared = (y - y_p) ** 2
    sum_residual_squaared = np.sum(residual_squared)

    n = 2 # idk why tf is this
    uncertainty = sum_residual_squaared / (N - n)
    std_dev = math.sqrt(uncertainty)
    return(slope, intercept, std_dev)

def find_inst_mag_stars():
    ras = selected_stars['radeg'].to_numpy()
    decs = selected_stars['decdeg'].to_numpy()
    sky_coords = SkyCoord(ra=ras*u.deg, dec=decs*u.deg)


    # convert ra and dec to pixel coordinates
    x_pix_r, y_pix_r = wcs_r.world_to_pixel(sky_coords)
    x_pix_g, y_pix_g = wcs_g.world_to_pixel(sky_coords)

    # aperature parameters, keep same
    radius = round(9*m)
    ring_size = round(13*m)

    # list of counts
    list_flux_r = np.array([])
    list_flux_g = np.array([])

    #print('R-Filter:')

    # loop over each star for red and green
    for i, (x, y) in enumerate(zip(np.round(x_pix_r).astype(int), np.round(y_pix_r).astype(int))):
        # gettinf star and ring images
        star_data_r = data_r[y-radius:y+radius+1, x-radius:x+radius+1]
        ring_data_r = data_r[y-radius-ring_size:y+radius+ring_size+1, x-radius-ring_size:x+radius+ring_size+1]

        # finding background 
        total_star_r = np.sum(star_data_r)
        total_ring_r = np.sum(ring_data_r)
        mean_ring_r = (total_ring_r - total_star_r) / (ring_data_r.size - star_data_r.size)

        #removing bg and finding total flux
        star_data_no_bg_r = star_data_r - mean_ring_r
        flux_r = np.sum(star_data_no_bg_r)
        # rounding bc pretty and prob uncertainty
        flux_r = np.round(flux_r).astype(int)
        mean_ring_r = np.round(mean_ring_r).astype(int)
        list_flux_r = np.append(list_flux_r, flux_r)
        #print(f'Star {row_numbers[i]} - Flux: {flux_r} - Bg: {mean_ring_r}')

        # # graphs of each star and ring - fix if needed
        # zoomed_wcs_r = wcs_r.slice((slice(y-radius, y+radius+1), slice(x-radius, x+radius+1)))
        # fig2_r, ax2_r = plt.subplots(subplot_kw={'projection': zoomed_wcs_r})
        # figr_r, axr_r = plt.subplots(subplot_kw={'projection': zoomed_wcs_r})
        # star_im_r = ax2_r.imshow(star_data_r, origin='lower', cmap='gray')
        # star_ring_im_r = axr_r.imshow(ring_data_r, origin='lower', cmap='gray')
        # fig2_r.colorbar(star_im_r, ax=ax2_r)
        # figr_r.colorbar(star_ring_im_r, ax=axr_r)
        # ax2_r.set_title(f"Star {row_numbers[i]}")
        # axr_r.set_title(f"Star {row_numbers[i]}")
        # ax2_r.set_xlabel("RA")
        # ax2_r.set_ylabel("Dec")
        # axr_r.set_xlabel("RA")
        # axr_r.set_ylabel("Dec")

    #print('V-Filter:')

    for i, (x, y) in enumerate(zip(np.round(x_pix_g).astype(int), np.round(y_pix_g).astype(int))):
        # gettinf star and ring images
        star_data_g = data_g[y-radius:y+radius+1, x-radius:x+radius+1]
        ring_data_g = data_g[y-radius-ring_size:y+radius+ring_size+1, x-radius-ring_size:x+radius+ring_size+1]

        # finding background 
        total_star_g = np.sum(star_data_g)
        total_ring = np.sum(ring_data_g)
        mean_ring_g = (total_ring - total_star_g) / (ring_data_g.size - star_data_g.size)

        #removing bg and finding total flux
        star_data_no_bg_g = star_data_g - mean_ring_g
        flux_g = np.sum(star_data_no_bg_g)
        # rounding bc pretty and prob uncertainty
        flux_g = np.round(flux_g).astype(int)
        mean_ring_g = np.round(mean_ring_g).astype(int)
        list_flux_g = np.append(list_flux_g, flux_g)
        # print(f'Star {row_numbers[i]} - Flux: {flux_g} - Bg: {mean_ring_g}')
        
        # # graphs of each star and ring - fix if needed
        # zoomed_wcs_g = wcs_g.slice((slice(y-radius, y+radius+1), slice(x-radius, x+radius+1)))
        # fig2_g, ax2_g = plt.subplots(subplot_kw={'projection': zoomed_wcs_g})
        # figr_g, axr_g = plt.subplots(subplot_kw={'projection': zoomed_wcs_g})
        # star_im_g = ax2_g.imshow(star_data_g, origin='lower', cmap='gray')
        # star_ring_im_g = axr_g.imshow(ring_data_g, origin='lower', cmap='gray')
        # fig2_g.colorbar(star_im_g, ax=ax2_g)
        # figr_g.colorbar(star_ring_im_g, ax=axr_g)
        # ax2_g.set_title(f"Star {row_numbers[i]}")
        # axr_g.set_title(f"Star {row_numbers[i]}")
        # ax2_g.set_xlabel("RA")
        # ax2_g.set_ylabel("Dec")
        # axr_g.set_xlabel("RA")
        # axr_g.set_ylabel("Dec")

    return list_flux_g, list_flux_r

def find_inst_mag_sn():
    ra_deg = 25.8417
    dec_deg = 11.9002
    sky_coords = SkyCoord(ra=ra_deg * u.deg, dec=dec_deg * u.deg)

    # convert to pixel coordinates with wcs
    x_pix_r, y_pix_r = wcs_r.world_to_pixel(sky_coords)
    x_pix_g, y_pix_g = wcs_g.world_to_pixel(sky_coords)

    x_r = np.round(x_pix_r).astype(int)
    y_r = np.round(y_pix_r).astype(int)
    x_g = np.round(x_pix_g).astype(int)
    y_g = np.round(y_pix_g).astype(int)

    # aperature parameters, keep same
    radius = round(9*m)
    ring_size = round(13*m)

    star_data_g = data_g[y_g-radius:y_g+radius+1, x_g-radius:x_g+radius+1]
    ring_data_g = data_g[y_g-radius-ring_size:y_g+radius+ring_size+1, x_g-radius-ring_size:x_g+radius+ring_size+1]
    
    total_star_g = np.sum(star_data_g)
    total_ring_g = np.sum(ring_data_g)
    mean_ring_g = (total_ring_g - total_star_g) / (ring_data_g.size - star_data_g.size)
    
    flux_g = np.sum(star_data_g - mean_ring_g)
    flux_g = int(np.round(flux_g))

    star_data_r = data_r[y_r-radius:y_r+radius+1, x_r-radius:x_r+radius+1]
    ring_data_r = data_r[y_r-radius-ring_size:y_r+radius+ring_size+1, x_r-radius-ring_size:x_r+radius+ring_size+1]

    total_star_r = np.sum(star_data_r)
    total_ring_r = np.sum(ring_data_r)
    mean_ring_r = (total_ring_r - total_star_r) / (ring_data_r.size - star_data_r.size)
    flux_r = np.sum(star_data_r - mean_ring_r)
    flux_r = int(np.round(flux_r))


    # graphs of sn and ring
    zoomed_wcs_r = wcs_r.slice((slice(y_r-radius, y_r+radius+1), slice(x_r-radius, x_r+radius+1)))
    fig_r, ax_r = plt.subplots(subplot_kw={'projection': zoomed_wcs_r})
    fig_ring_r, ax_ring_r = plt.subplots(subplot_kw={'projection': zoomed_wcs_r})
    star_im_r = ax_r.imshow(star_data_r, origin='lower', cmap='gray')
    star_ring_im_r = ax_ring_r.imshow(ring_data_r, origin='lower', cmap='gray')
    fig_r.colorbar(star_im_r, ax=ax_r)
    fig_ring_r.colorbar(star_ring_im_r, ax=ax_ring_r)
    ax_r.set_title(f"sn-r")
    ax_ring_r.set_title(f"sn-r")
    ax_r.set_xlabel("RA")
    ax_r.set_ylabel("Dec")
    ax_ring_r.set_xlabel("RA")
    ax_ring_r.set_ylabel("Dec")

    zoomed_wcs_g = wcs_g.slice((slice(y_g-radius, y_g+radius+1), slice(x_g-radius, x_g+radius+1)))
    fig_g, ax_g = plt.subplots(subplot_kw={'projection': zoomed_wcs_g})
    fig_ring_g, ax_ring_g = plt.subplots(subplot_kw={'projection': zoomed_wcs_g})
    star_im_g = ax_g.imshow(star_data_g, origin='lower', cmap='gray')
    star_ring_im_g = ax_ring_g.imshow(ring_data_g, origin='lower', cmap='gray')
    fig_g.colorbar(star_im_g, ax=ax_g)
    fig_ring_g.colorbar(star_ring_im_g, ax=ax_ring_g)
    ax_g.set_title(f"sn-g")
    ax_ring_g.set_title(f"sn-g")
    ax_g.set_xlabel("RA")
    ax_g.set_ylabel("Dec")
    ax_ring_g.set_xlabel("RA")
    ax_ring_g.set_ylabel("Dec")
    return flux_r, flux_g

# finds stand mag for stars
std_g = selected_stars['Sloan_g (SG)'].to_numpy()
std_r = selected_stars['Sloan_r (SR)'].to_numpy()

# cluster maybe idk
# std_g = selected_stars['Johnson_V (V)'].to_numpy()
# std_r = selected_stars['Johnson_B (B)'].to_numpy()
std_g_r = std_g - std_r

# gets inst mag for stars and sn
count_g, count_r = find_inst_mag_stars()
count_r_sn, count_g_sn = find_inst_mag_sn()

#fix fucky wucky logs
count_g_sn = np.where(count_g_sn < 1, 1, count_g_sn)
count_r_sn = np.where(count_r_sn < 1, 1, count_r_sn)
count_g = np.where(count_g < 1, 1, count_g)
count_r = np.where(count_r < 1, 1, count_r)

inst_g_sn = -2.5 * np.log10(count_g_sn)
inst_r_sn = -2.5 * np.log10(count_r_sn)
inst_g = -2.5 * np.log10(count_g)
inst_r = -2.5 * np.log10(count_r)
inst_g_r = inst_g - inst_r

#star clsuter shit ignore
# inst_g_r = inst_r - inst_g

std_g_inst_g = std_g - inst_g

# finds slope and intercept for the two line thingys
t_gr, c_gr, un1 = find_lsrl(inst_g_r, std_g_r)
t_g, c_g, un2 = find_lsrl(std_g_r, std_g_inst_g)
t_gr = t_gr[0]
c_gr = c_gr[0]
t_g = t_g[0]
c_g = c_g[0]

# plots the lsrl and plots for both
fig_1, ax_1 = plt.subplots()
ax_1.scatter(inst_g_r, std_g_r)
plt.plot(inst_g_r, t_gr * inst_g_r + c_gr, color = 'green')
ax_1.set_title("color index")
ax_1.set_xlabel("inst(g-r)")
ax_1.set_ylabel("std(g-r)")

fig_2, ax_2 = plt.subplots()
ax_2.scatter(std_g_r, std_g_inst_g)
plt.plot(std_g_r, t_g * std_g_r + c_g, color = 'green')
ax_2.set_title("offset thingy")
ax_2.set_xlabel("std(g-r)")
ax_2.set_ylabel("std(g) - inst(g)")


#std mag of sn calc
mag_sn_g = t_g * (t_gr * (inst_g_sn - inst_r_sn) + c_gr) + c_g + inst_g_sn
mag_sn_r = mag_sn_g - (t_gr * (inst_g_sn - inst_r_sn) + c_gr)

# find uncertainty
un_g = math.sqrt(un1**2 + un2 ** 2)
un_r = math.sqrt(un_g ** 2 + un1 ** 2)

print(f'Magnitude G: {mag_sn_g}, Magnitude R: {mag_sn_r}')

print(f'Uncertainty G: {un_g}, Uncertainty R: {un_r}')

plt.show()

