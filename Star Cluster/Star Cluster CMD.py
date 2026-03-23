from astropy.io import fits
import matplotlib.pyplot as plt
from matplotlib.cm import get_cmap
import numpy as np
from astropy.table import Table
from astropy.visualization import simple_norm, hist
from astropy.wcs import WCS
from astropy.wcs.utils import pixel_to_skycoord
from astropy.coordinates import SkyCoord
import astropy.units as u
import pandas as pd
import math
from astropy.table import Table
from collections import defaultdict
from matplotlib.colors import LogNorm
import scipy
from scipy.interpolate import interp1d


# telescope settings
m = 0.359/0.544


# getting file path and assigning header data
# CHANGE FILE PATH HERE, GET FOR GREEN AND RED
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

# kinda works
if data_r[0, 0] < 1 and data_g[0, 0] < 1:
    data_r *= 65535
    data_g *= 65535
data_r = np.int64(data_r)
data_g = np.int64(data_g)

# create normalize for image stretchig
norm_r = simple_norm(data_r, 'log', min_cut=np.percentile(data_r, 2))
norm_g = simple_norm(data_g, 'log', min_cut=np.percentile(data_g, 2))

# # display image
# fig_r, ax_r = plt.subplots(subplot_kw={'projection': wcs_r})
# im_r = ax_r.imshow(data_r, origin='lower', norm=norm_r, cmap='gray')
# fig_g, ax_g = plt.subplots(subplot_kw={'projection': wcs_g})
# im_g = ax_g.imshow(data_g, origin='lower', norm=norm_g, cmap='gray')
# # inverted grayscale
# # cmap='gray_r'
# ax_r.set_xlim(ax_r.get_xlim()[::-1])
# fig_r.colorbar(im_r, ax=ax_r)
# ax_r.set_xlabel("RA")
# ax_r.set_ylabel("Dec")
# ax_r.set_title("R-Filter")
# ax_g.set_xlim(ax_g.get_xlim()[::-1])
# fig_g.colorbar(im_g, ax=ax_g)
# ax_g.set_xlabel("RA")
# ax_g.set_ylabel("Dec")
# ax_g.set_title("V-Filter")

# finding flux
calib_stars_path = "/home/student/Downloads/star cluster standard.csv"
cluster_path = "/home/student/Downloads/star cluster.csv"
df = pd.read_csv(calib_stars_path)
dfs = pd.read_csv(cluster_path)

# INSERT CALIBRATION STAR ROWS HERE
# testing tows (only 5 around sn)
#row_numbers = np.array([40, 34, 35])-2
# 10 close and around sn
#row_numbers = np.array([40, 34, 35, 42, 59, 19, 57, 54, 51, 44])-2
# normalize the data jeff calib stars
#row_numbers = np.array([19, 28, 29, 32, 34, 35, 37, 40, 41, 42, 43, 44, 45, 46, 49, 51, 54, 57, 59, 63])-2
calib_list = np.arange(len(df))
cluster_list = np.arange(len(dfs))
selected_stars = df.iloc[calib_list]
cluster_stars = dfs.iloc[cluster_list]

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

def find_inst_mag_stars(stars):
    ras = stars['radeg'].to_numpy()
    decs = stars['decdeg'].to_numpy()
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

    # print('R-Filter:')

    # loop over each star for red and green
    previous_mean_ring_r = 150

    for i, (x, y) in enumerate(zip(np.round(x_pix_r).astype(int), np.round(y_pix_r).astype(int))):
        # gettinf star and ring images
        star_data_r = data_r[y-radius:y+radius+1, x-radius:x+radius+1]
        ring_data_r = data_r[y-radius-ring_size:y+radius+ring_size+1, x-radius-ring_size:x+radius+ring_size+1]

        # finding background 
        total_star_r = np.sum(star_data_r)
        total_ring_r = np.sum(ring_data_r)
        denominator_r = ring_data_r.size - star_data_r.size
        # mean_ring_r = (total_ring_r - total_star_r) / (ring_data_r.size - star_data_r.size)

        #removing bg and finding total flux
        if denominator_r != 0:
            mean_ring_r = (total_ring_r - total_star_r) / denominator_r
            if np.isfinite(mean_ring_r):
                previous_mean_ring_r = mean_ring_r  # update previous only when valid
            else:
                mean_ring_r = previous_mean_ring_r  # fallback to previous
        else:
            mean_ring_r = previous_mean_ring_r  # fallback if denominator is 0

        star_data_no_bg_r = star_data_r - mean_ring_r
        flux_r = np.sum(star_data_no_bg_r)
        # rounding bc pretty and prob uncertainty
        flux_r = np.round(flux_r).astype(int)
        mean_ring_r = np.round(mean_ring_r).astype(int)
        # if less than 0 bc idk ts wonky
        # if flux_r <= 0 or mean_ring_r <= 0:
        #     continue
        list_flux_r = np.append(list_flux_r, flux_r)
        # print(f'Star {cluster_list[i]} - Flux: {flux_r} - Bg: {mean_ring_r}')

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

    # print('V-Filter:')
    previous_mean_ring_g = 150
    for i, (x, y) in enumerate(zip(np.round(x_pix_g).astype(int), np.round(y_pix_g).astype(int))):
        # gettinf star and ring images
        star_data_g = data_g[y-radius:y+radius+1, x-radius:x+radius+1]
        ring_data_g = data_g[y-radius-ring_size:y+radius+ring_size+1, x-radius-ring_size:x+radius+ring_size+1]

        # finding background 
        total_star_g = np.sum(star_data_g)
        total_ring_g = np.sum(ring_data_g)
        denominator_g = ring_data_g.size - star_data_g.size
        #mean_ring_g = (total_ring - total_star_g) / (ring_data_g.size - star_data_g.size)

        #removing bg and finding total flux
        if denominator_g != 0:
            mean_ring_g = (total_ring_g - total_star_g) / denominator_g
            if np.isfinite(mean_ring_g):
                previous_mean_ring_g = mean_ring_g  # update previous only when valid
            else:
                mean_ring_g = previous_mean_ring_g  # fallback to previous
        else:
            mean_ring_g = previous_mean_ring_g  # fallback if denominator is 0

        star_data_no_bg_g = star_data_g - mean_ring_g
        flux_g = np.sum(star_data_no_bg_g)
        # rounding bc pretty and prob uncertainty
        flux_g = np.round(flux_g).astype(int)
        mean_ring_g = np.round(mean_ring_g).astype(int)
        # if less than 0 bc idk ts wonky
        # if flux_g <= 0 or mean_ring_g <= 0:
        #     continue
        list_flux_g = np.append(list_flux_g, flux_g)
        # print(f'Star {cluster_list[i]} - Flux: {flux_g} - Bg: {mean_ring_g}')
        
        # # graphs of each star and ring - fix if needed
        # zoomed_wcs_g = wcs_g.slice((slice(y-radius, y+radius+1), slice(x-radius, x+radius+1)))
        # fig2_g, ax2_g = plt.subplots(subplot_kw={'projection': zoomed_wcs_g})
        # figr_g, axr_g = plt.subplots(subplot_kw={'projection': zoomed_wcs_g})
        # star_im_g = ax2_g.imshow(star_data_g, origin='lower', cmap='gray')
        # star_ring_im_g = axr_g.imshow(ring_data_g, origin='lower', cmap='gray')
        # fig2_g.colorbar(star_im_g, ax=ax2_g)
        # figr_g.colorbar(star_ring_im_g, ax=axr_g)
        # ax2_g.set_title(f"Star {cluster_list[i]}")
        # axr_g.set_title(f"Star {cluster_list[i]}")
        # ax2_g.set_xlabel("RA")
        # ax2_g.set_ylabel("Dec")
        # axr_g.set_xlabel("RA")
        # axr_g.set_ylabel("Dec")

    return list_flux_g, list_flux_r



# gets inst mag for stars
count_g, count_r = find_inst_mag_stars(selected_stars)
count_g_cluster, count_r_cluster = find_inst_mag_stars(cluster_stars)
# remove entries where either count_g or count_r is 0
mask = (count_g > 0) & (count_r > 0)
mask2 = (count_g_cluster > 0) & (count_r_cluster > 0) 
count_g = count_g[mask]
count_r = count_r[mask]
count_g_cluster = count_g_cluster[mask2]
count_r_cluster = count_r_cluster[mask2]

# fix fucky wucky logs (avoid log10 of zero)
count_g = np.where(count_g < 1, 1, count_g)
count_r = np.where(count_r < 1, 1, count_r)
count_g_cluster = np.where(count_g_cluster < 1, 1, count_g_cluster)
count_r_cluster = np.where(count_r_cluster < 1, 1, count_r_cluster)


inst_g = -2.5 * np.log10(count_g)
inst_r = -2.5 * np.log10(count_r)
inst_g_r = inst_g - inst_r

inst_g_cluster = -2.5 * np.log10(count_g_cluster)
inst_r_cluster = -2.5 * np.log10(count_r_cluster)
inst_g_r_cluster = inst_g_cluster - inst_r_cluster

# finds stand mag for stars
std_g = selected_stars['Sloan_g (SG)'].to_numpy()
std_r = selected_stars['Sloan_r (SR)'].to_numpy()
std_g = std_g[mask]
std_r = std_r[mask]

std_g_r = std_g - std_r

std_g_inst_g = std_g - inst_g

# filtering shit
inst_g_r_filtered, std_g_r_filtered = zip(*[
    (xi, yi) for xi, yi in zip(inst_g_r, std_g_r)
    if np.percentile(inst_g_r, 2) < xi < np.percentile(inst_g_r, 98)
])

inst_g_r_filtered = np.array(inst_g_r_filtered)
std_g_r_filtered = np.array(std_g_r_filtered)

# finds slope and intercept for the two line thingys
t_gr, c_gr, un1 = find_lsrl(inst_g_r_filtered, std_g_r_filtered)
# t_gr = t_gr[0]
# c_gr = c_gr[0]
# t_g = t_g[0]
# c_g = c_g[0]

# # plots the lsrl and plots for both
# fig_1, ax_1 = plt.subplots()
# ax_1.scatter(inst_g_r_filtered, std_g_r_filtered)
# plt.plot(inst_g_r_filtered, t_gr * inst_g_r_filtered + c_gr, color = 'green')
# ax_1.set_title("color index")
# ax_1.set_xlabel("inst(g-r)")
# ax_1.set_ylabel("std(g-r)")

# filtering shit
filtered = [
    (xi, yi) for xi, yi in zip(std_g_r, std_g_inst_g)
    if yi >= 24
]

# filterig shit
if filtered:
    std_g_r_filtered2, std_g_inst_g_filtered = zip(*filtered)
    std_g_r_filtered2 = np.array(std_g_r_filtered2)
    std_g_inst_g_filtered = np.array(std_g_inst_g_filtered)
else:
    std_g_r_filtered2 = np.array([])
    std_g_inst_g_filtered = np.array([])
    print("all data below cutofff oopsieis")

t_g, c_g, un2 = find_lsrl(std_g_r_filtered2, std_g_inst_g_filtered)

# #plots the lsrl and plots for both
# fig_2, ax_2 = plt.subplots()
# ax_2.scatter(std_g_r_filtered2, std_g_inst_g_filtered)
# plt.plot(std_g_r_filtered2, t_g * std_g_r_filtered2 + c_g, color = 'green')
# ax_2.set_title("offset thingy")
# ax_2.set_xlabel("std(g-r)")
# ax_2.set_ylabel("std(g) - inst(g)")


# #std mag of cluster calc
mag_cluster_g = t_g * (t_gr * (inst_g_cluster - inst_r_cluster) + c_gr) + c_g + inst_g_cluster
mag_cluster_r = mag_cluster_g - (t_gr * (inst_g_cluster - inst_r_cluster) + c_gr)
mag_cluster_g_r = mag_cluster_g - mag_cluster_r

# find uncertianty
un_g = math.sqrt(un1**2 + un2 ** 2)
un_r = math.sqrt(un_g ** 2 + un1 ** 2)
un_g_r = un_g - un_r

# # cmd thingy idk
# fig_r, ax_r = plt.subplots()
# ax_r.scatter(mag_cluster_g_r, mag_cluster_r, color = "red", s = 6)
# ax_r.set_title("Color Index vs Magnitude")
# ax_r.set_xlabel("Color Index (Std(G) - Std(R))")
# ax_r.set_ylabel("Standard Magnitude (R)")
# ax_r.set_ylim(ax_r.get_ylim()[::-1])

# fig_g, ax_g = plt.subplots()
# ax_g.scatter(mag_cluster_g_r, mag_cluster_g, color = "green", s = 6)
# ax_g.set_title("Color Index vs Magnitude")
# ax_g.set_xlabel("Color Index (Std(G) - Std(R))")
# ax_g.set_ylabel("Standard Magnitude (G)")
# ax_g.set_ylim(ax_g.get_ylim()[::-1])

# fig_1, ax_1 = plt.subplots()
# ax_1.scatter(mag_cluster_g_r, mag_cluster_g, color = "green", alpha = 0.75, s = 6)
# ax_1.scatter(mag_cluster_g_r, mag_cluster_r, color = "red", alpha = 0.75, s = 6)
# ax_1.set_title("Color Index vs Magnitude")
# ax_1.set_xlabel("Color Index (Std(G) - Std(R))")
# ax_1.set_ylabel("Standard Magnitude")
# ax_1.set_ylim(ax_1.get_ylim()[::-1])

mag_cluster_b = mag_cluster_g + (0.33 * mag_cluster_g_r) + 0.20
mag_cluster_v = mag_cluster_g - (0.58 * mag_cluster_g_r) - 0.01 
mag_cluster_b_v = mag_cluster_b-mag_cluster_v

un_b = un_g + (0.33 * un_g_r) + 0.20
un_v = un_g - (0.58 * un_g_r) - 0.01 

# # cmd thingy idk
# fig_r, ax_r = plt.subplots()
# ax_r.scatter(mag_cluster_b_v, mag_cluster_b, color = "blue", s = 6)
# ax_r.set_title("Color Index vs Magnitude")
# ax_r.set_xlabel("Color Index (Std(B) - Std(V))")
# ax_r.set_ylabel("Standard Magnitude (B)")
# ax_r.set_ylim(ax_r.get_ylim()[::-1])

# fig_g, ax_g = plt.subplots()
# ax_g.scatter(mag_cluster_b_v, mag_cluster_v, color = "green", s = 6)
# ax_g.set_title("Color Index vs Magnitude")
# ax_g.set_xlabel("Color Index (Std(B) - Std(V))")
# ax_g.set_ylabel("Standard Magnitude (V)")
# ax_g.set_ylim(ax_g.get_ylim()[::-1])

# fig_1, ax_1 = plt.subplots()
# ax_1.scatter(mag_cluster_b_v, mag_cluster_v, color = "green", alpha = 0.5, s = 6)
# ax_1.scatter(mag_cluster_b_v, mag_cluster_b, color = "blue", alpha = 0.5, s = 6)
# ax_1.set_title("Color Index vs Magnitude")
# ax_1.set_xlabel("Color Index (Std(B) - Std(V))")
# ax_1.set_ylabel("Standard Magnitude")
# ax_1.set_ylim(ax_1.get_ylim()[::-1])

# isochrone shit idk
#isochrone file path
file_path = "/home/student/Downloads/Yapsi Isochrones/yapsi_w_X0p625451_Z0p004549.dat"
data = Table.read(file_path, format = 'ascii')

all_star_ages = {}

# Loop through unique col1 values
unique_age = np.unique(data['col1'])

for i in unique_age:
    # Filter rows where col1 == val
    mask = data['col1'] == i
    mini_table = data[mask]
    all_star_ages[i] = mini_table

b_v = all_star_ages[0.001]["col8"]
v = all_star_ages[0.001]['col6']

fig_2, ax_2 = plt.subplots()

cmap = get_cmap('viridis', len(unique_age))

# for all models/ages
for i in unique_age:
    b_v = all_star_ages[i]["col8"]
    v = all_star_ages[i]['col6']
    ax_2.plot(b_v, v)
    ax_2.plot(b_v, v, label=f'Age {i:.3f}',  color=cmap(i))

#code for one
# TO DO: make it so it loops through and plots one graph with data, and another plot with data and so on
# b_v = all_star_ages[0.02]["col8"]
# v = all_star_ages[0.02]['col6']
# ax_2.plot(b_v, v)
# ax_2.plot(b_v, v, label=f'Age {0.02:.3f}',  color=cmap(0.02))

mag_cluster_b_v_filtered, mag_cluster_v_filtered = zip(*[
    (xi, yi) for xi, yi in zip(mag_cluster_b_v, mag_cluster_v)
    if np.percentile(mag_cluster_v, 0) < yi < np.percentile(mag_cluster_v, 90)
])

mag_cluster_b_v_filtered = np.array(mag_cluster_b_v_filtered)
mag_cluster_v_filtered = np.array(mag_cluster_v_filtered)

ax_2.scatter(mag_cluster_b_v_filtered, mag_cluster_v_filtered, s=0.6)
ax_2.set_title("isochone thingy")
ax_2.set_xlabel("B-V")
ax_2.set_ylabel("V")
ax_2.legend(title="Star Age (Gyr)", fontsize='x-small', title_fontsize='small', loc='center left', bbox_to_anchor=(1, 0.5), borderaxespad=0.5)
ax_2.set_ylim(ax_2.get_ylim()[::-1])

from itertools import product

best_chi2 = np.inf
best_age = None
best_model_v = None
best_shift_v = 0

# Only vertical shift (distance modulus)
v_shifts = np.linspace(-20, 20, 200)
bv_shifts = [0]  # No horizontal shift

for age in unique_age:
    model = all_star_ages[age]
    b_v_model = np.array(model["col8"])  # B−V
    v_model = np.array(model["col6"])    # V

    if len(b_v_model) < 2:
        continue

    try:
        for shift_bv, shift_v in product(bv_shifts, v_shifts):
            # NOTE: shift_bv = 0 always
            interp_func = interp1d(b_v_model, v_model + shift_v,
                                   bounds_error=False, fill_value=np.nan)
            v_interp = interp_func(mag_cluster_b_v_filtered)

            valid = ~np.isnan(v_interp)
            if np.count_nonzero(valid) < 3:
                continue

            chi2 = np.sum(((mag_cluster_v_filtered[valid] - v_interp[valid]) ** 2) / (un_v ** 2))

            if chi2 < best_chi2:
                best_chi2 = chi2
                best_age = age
                best_model_v = v_interp
                best_shift_v = shift_v

    except Exception as e:
        print(f"Interpolation failed for age {age}: {e}")

# Plot best fit only
if best_age is not None:
    print(f"Best-fit age: {best_age} Gyr")
    print(f"Best chi²: {best_chi2:.2f}")
    print(f"Vertical (V-mag) shift: {best_shift_v}")

    fig, ax = plt.subplots()
    ax.scatter(mag_cluster_b_v_filtered, mag_cluster_v_filtered, s=6, color='black', label='Cluster Data')

    # Plot with only vertical shift
    b_v_shifted = all_star_ages[best_age]['col8']  # no horizontal shift
    v_shifted = all_star_ages[best_age]['col6'] + best_shift_v
    ax.plot(b_v_shifted, v_shifted, color='red', label=f'Best Fit Isochrone: {best_age} Gyr')

    ax.set_xlabel("B−V")
    ax.set_ylabel("V")
    ax.set_ylim(ax.get_ylim()[::-1])
    ax.set_title("Best-Fitting Isochrone (No Color Shift)")
    ax.legend()
    plt.show()
else:
    print("No valid fit found.")

plt.show()


# print(f'Uncertainty G: {un_g}, Uncertainty R: {un_r}')

