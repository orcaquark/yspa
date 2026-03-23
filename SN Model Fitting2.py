from astropy.io import fits
import matplotlib.pyplot as plt
import numpy as np
from astropy.table import Table
import pandas as pd
import math
import scipy
from scipy.interpolate import interp1d
from matplotlib.colors import LogNorm

type_1a_path = '/home/student/Documents/SNe_models/TypeIa_days_abs.txt'
type_1a = np.loadtxt(type_1a_path, comments='#', delimiter=' ')
days_1a = type_1a[:, 0]
absolute_mag_1a = type_1a[:, 1]

type_1b_path = '/home/student/Documents/SNe_models/TypeIb_days_abs.txt'
type_1b = np.loadtxt(type_1b_path, comments='#', delimiter=' ')
days_1b = type_1b[:, 0]
absolute_mag_1b = type_1b[:, 1]

type_2b_path = '/home/student/Documents/SNe_models/TypeIIb_days_abs.txt'
type_2b = np.loadtxt(type_2b_path, comments='#', delimiter=' ')
days_2b = type_2b[:, 0]
absolute_mag_2b = type_2b[:, 1]

type_2l_path = '/home/student/Documents/SNe_models/TypeIIL_days_abs.txt'
type_2l = np.loadtxt(type_2l_path, comments='#', delimiter=' ')
days_2l = type_2l[:, 0]
absolute_mag_2l = type_2l[:, 1]

type_2p_path = '/home/student/Documents/SNe_models/TypeIIP_days_abs.txt'
type_2p = np.loadtxt(type_2p_path, comments='#', delimiter=' ')
days_2p = type_2p[:, 0]
absolute_mag_2p = type_2p[:, 1]

#creating models
cubic_model_1a = interp1d(days_1a, absolute_mag_1a, kind='cubic', bounds_error=True)
#giving days to models (x-values)
model_days_1a = np.linspace(days_1a.min(), days_1a.max(), 500)
#model y values
cubic_mags_1a = cubic_model_1a(model_days_1a)

#creating models
cubic_model_1b = interp1d(days_1b, absolute_mag_1b, kind='cubic', bounds_error=True)
#giving days to models (x-values)
model_days_1b = np.linspace(days_1b.min(), days_1b.max(), 500)
#model y values
cubic_mags_1b = cubic_model_1b(model_days_1b)

#creating models
cubic_model_2b = interp1d(days_2b, absolute_mag_2b, kind='cubic', bounds_error=True)
#giving days to models (x-values)
model_days_2b = np.linspace(days_2b.min(), days_2b.max(), 500)
#model y values
cubic_mags_2b = cubic_model_2b(model_days_2b)

#creating models
cubic_model_2l = interp1d(days_2l, absolute_mag_2l, kind='cubic', bounds_error=True)
#giving days to models (x-values)
model_days_2l = np.linspace(days_2l.min(), days_2l.max(), 500)
#model y values
cubic_mags_2l = cubic_model_2l(model_days_2l)

#creating models
cubic_model_2p = interp1d(days_2p, absolute_mag_2p, kind='cubic', bounds_error=True)
#giving days to models (x-values)
model_days_2p = np.linspace(days_2p.min(), days_2p.max(), 500)
#model y values
cubic_mags_2p = cubic_model_2p(model_days_2p)

#observed data
# obs_days had 24608 removed for better fitting uwu
#my data day idk color
#obs_days = np.array([69.271, 70.271, 70.890, 72.895, 75.818])#, 85.790])
#obs_app_mag = np.array([16.920, 16.970, 16.950, 16.970, 17.600])#, 18.476])
#unc = np.array([0.097, 0.125, 0.052, 0.045, 0.046])#, 0.073])

#ethan green
# obs_days = np.array([69.268, 70.269, 70.879, 72.883, 75.797])
# obs_app_mag=np.array([16.955, 16.959, 17.129, 17.167, 17.778])
# unc = np.array([0.089, 0.116, 0.060, 0.082, 0.113])

# red
obs_days = np.array([69.271, 70.271, 70.890, 72.895, 75.82])
obs_app_mag=np.array([16.841, 16.929, 17.008, 17.179, 17.682])
unc = np.array([0.119, 0.155, 0.080, 0.106, 0.144])


def find_chi_squared(days, abs_mag, x, y, interp_type):
    model = interp1d(days, abs_mag, kind=interp_type, bounds_error=True)
    shifted_days = obs_days + x
    if np.any((shifted_days < days.min()) | (shifted_days > days.max())):
        return np.inf
    f_x = model(shifted_days)
    chi_num = (obs_app_mag + y - f_x)**2
    chi_den = unc ** 2
    chi_squared = np.sum(chi_num / chi_den)
    return chi_squared

#calculate chi2 on the grid of values
#note that we always want to loop over the y's first, then the x's
x=np.linspace(-80,10,450)
# x=np.linspace(-8,3,22)
y=np.linspace(-39,-30,45)
chi_squared_list_1a = []
for j in range(len(y)):
    for i in range(len(x)):
        try:
            chi_squared_1a=find_chi_squared(days_1a, absolute_mag_1a, x[i], y[j], 'cubic')
        except ValueError:
            chi_squared_1a=np.inf
        chi_squared_list_1a.append(chi_squared_1a)
#chi2list will naturally be a 1D array, but we need it to be a 2D array to make a plot with imshow. np.reshape can handle that
chi2_1a=np.reshape(chi_squared_list_1a,(len(y), len(x)))
figm_1a, axm_1a = plt.subplots()
axm_im_1a = axm_1a.imshow(chi2_1a,origin='lower', extent=(x.min(), x.max(), y.min(), y.max()), norm=LogNorm(), aspect = 'auto') #extent tells imshow what the x and y range are
figm_1a.colorbar(axm_im_1a, ax=axm_1a)
axm_1a.set_title('Chi Squared for Type Ia')
axm_1a.set_xlabel('X-Offset')
axm_1a.set_ylabel('Y-Offset')
axm_1a.set_ylim(axm_1a.get_ylim()[::-1])
# find indices of minimum values
min_index_1a = np.unravel_index(np.argmin(chi2_1a), chi2_1a.shape)
# get the x and y values
min_y_1a = y[min_index_1a[0]]
min_x_1a = x[min_index_1a[1]]
min_chi2_1a = chi2_1a[min_index_1a]
reduced_min_chi2_1a = min_chi2_1a/3
print(f"Reduced minimum chi-squared 1a: {reduced_min_chi2_1a}")
print(f"At x = {min_x_1a}, y = {min_y_1a}")

# chi_squared_list_1b = []
# for j in range(len(y)):
#     for i in range(len(x)):
#         try:
#             chi_squared_1b=find_chi_squared(days_1b, absolute_mag_1b, x[i], y[j], 'cubic')
#         except ValueError:
#             chi_squared_1b=np.inf
#         chi_squared_list_1b.append(chi_squared_1b)
# #chi2list will naturally be a 1D array, but we need it to be a 2D array to make a plot with imshow. np.reshape can handle that
# chi2_1b=np.reshape(chi_squared_list_1b,(len(y), len(x)))
# figm_1b, axm_1b = plt.subplots()
# axm_im_1b = axm_1b.imshow(chi2_1b,origin='lower', extent=(x.min(), x.max(), y.min(), y.max()), norm=LogNorm(), aspect = 'auto') #extent tells imshow what the x and y range are
# figm_1b.colorbar(axm_im_1b, ax=axm_1b)
# axm_1b.set_title('1b chi2')
# # find indices of minimum values
# min_index_1b = np.unravel_index(np.argmin(chi2_1b), chi2_1b.shape)
# # get the x and y values
# min_y_1b = y[min_index_1b[0]]
# min_x_1b = x[min_index_1b[1]]
# min_chi2_1b = chi2_1b[min_index_1b]
# reduced_min_chi2_1b = min_chi2_1b/3
# print(f"Reduced minimum chi-squared 1b: {reduced_min_chi2_1b}")
# print(f"At x = {min_x_1b}, y = {min_y_1b}")

# chi_squared_list_2b = []
# for j in range(len(y)):
#     for i in range(len(x)):
#         try:
#             chi_squared_2b=find_chi_squared(days_2b, absolute_mag_2b, x[i], y[j], 'cubic')
#         except ValueError:
#             chi_squared_2b=np.inf
#         chi_squared_list_2b.append(chi_squared_2b)
# #chi2list will naturally be a 1D array, but we need it to be a 2D array to make a plot with imshow. np.reshape can handle that
# chi2_2b=np.reshape(chi_squared_list_2b,(len(y), len(x)))
# figm_2b, axm_2b = plt.subplots()
# axm_im_2b = axm_2b.imshow(chi2_2b,origin='lower', extent=(x.min(), x.max(), y.min(), y.max()), norm=LogNorm(), aspect = 'auto') #extent tells imshow what the x and y range are
# figm_2b.colorbar(axm_im_2b, ax=axm_2b)
# axm_2b.set_title('2b chi2')
# # find indices of minimum values
# min_index_2b = np.unravel_index(np.argmin(chi2_2b), chi2_2b.shape)
# # get the x and y values
# min_y_2b = y[min_index_2b[0]]
# min_x_2b = x[min_index_2b[1]]
# min_chi2_2b = chi2_2b[min_index_2b]
# reduced_min_chi2_2b = min_chi2_2b/3
# print(f"Reduced minimum chi-squared 2b: {reduced_min_chi2_2b}")
# print(f"At x = {min_x_2b}, y = {min_y_2b}")


# chi_squared_list_2l = []
# for j in range(len(y)):
#     for i in range(len(x)):
#         try:
#             chi_squared_2l=find_chi_squared(days_2l, absolute_mag_2l, x[i], y[j], 'cubic')
#         except ValueError:
#             chi_squared_2l=np.inf
#         chi_squared_list_2l.append(chi_squared_2l)
# #chi2list will naturally be a 1D array, but we need it to be a 2D array to make a plot with imshow. np.reshape can handle that
# chi2_2l=np.reshape(chi_squared_list_2l,(len(y), len(x)))
# figm_2l, axm_2l = plt.subplots()
# axm_im_2l = axm_2l.imshow(chi2_2l,origin='lower', extent=(x.min(), x.max(), y.min(), y.max()), norm=LogNorm(), aspect = 'auto') #extent tells imshow what the x and y range are
# figm_2l.colorbar(axm_im_2l, ax=axm_2l)
# axm_2l.set_title('2l chi2')
# # find indices of minimum values
# min_index_2l = np.unravel_index(np.argmin(chi2_2l), chi2_2l.shape)
# # get the x and y values
# min_y_2l = y[min_index_2l[0]]
# min_x_2l = x[min_index_2l[1]]
# min_chi2_2l = chi2_2l[min_index_2l]
# reduced_min_chi2_2l = min_chi2_2l/3
# print(f"Reduced minimum chi-squared 2l: {reduced_min_chi2_2l}")
# print(f"At x = {min_x_2l}, y = {min_y_2l}")

# chi_squared_list_2p = []
# for j in range(len(y)):
#     for i in range(len(x)):
#         try:
#             chi_squared_2p=find_chi_squared(days_2p, absolute_mag_2p, x[i], y[j], 'cubic')
#         except ValueError:
#             chi_squared_2p=np.inf
#         chi_squared_list_2p.append(chi_squared_2p)
# #chi2list will naturally be a 1D array, but we need it to be a 2D array to make a plot with imshow. np.reshape can handle that
# chi2_2p=np.reshape(chi_squared_list_2p,(len(y), len(x)))
# figm_2p, axm_2p = plt.subplots()
# axm_im_2p = axm_2p.imshow(chi2_2p,origin='lower', extent=(x.min(), x.max(), y.min(), y.max()), norm=LogNorm(), aspect = 'auto') #extent tells imshow what the x and y range are
# figm_2p.colorbar(axm_im_2p, ax=axm_2p)
# axm_2p.set_title('2p chi2')
# # find indices of minimum values
# min_index_2p = np.unravel_index(np.argmin(chi2_2p), chi2_2p.shape)
# # get the x and y values
# min_y_2p = y[min_index_2p[0]]
# min_x_2p = x[min_index_2p[1]]
# min_chi2_2p = chi2_2p[min_index_2p]
# reduced_min_chi2_2p = min_chi2_2p/3
# print(f"Reduced minimum chi-squared 2p: {reduced_min_chi2_2p}")
# print(f"At x = {min_x_2p}, y = {min_y_2p}")

#plotting given data and models
fig_model, ax_model = plt.subplots()
ax_model.plot(model_days_1a, cubic_mags_1a, label='1a', color='blue')
ax_model.plot(model_days_1b, cubic_mags_1b, label='1b', color='green')
ax_model.plot(model_days_2b, cubic_mags_2b, label='2b', color='red')
ax_model.plot(model_days_2l, cubic_mags_2l, label='2l', color='orange')
ax_model.plot(model_days_2p, cubic_mags_2p, label='2p', color='purple')
ax_model.set_xlabel('Days Since Peak Brightness')
ax_model.set_ylabel('Absolute Magnitude')
ax_model.set_ylim(ax_model.get_ylim()[::-1])
ax_model.set_title('Model Types')
ax_model.legend()


fig_1a, ax_1a = plt.subplots()
# ax_1a.scatter(obs_days, obs_app_mag, label='Observed Data', color='red')
ax_1a.plot(model_days_1a, cubic_mags_1a, label='Cubic Model', color='blue')
ax_1a.scatter(obs_days+min_x_1a, obs_app_mag+min_y_1a, label='Fitted Data', color = 'red')
ax_1a.errorbar(obs_days+min_x_1a, obs_app_mag+min_y_1a, yerr=unc, color = 'red', capsize=4)
ax_1a.set_xlabel('Days Since Peak Brightness')
ax_1a.set_xlim(model_days_1a.min(), model_days_1a.max()+5)
ax_1a.set_ylabel('Absolute Magnitude')
ax_1a.set_ylim(ax_1a.get_ylim()[::-1])
ax_1a.set_title('SN 1a Model')
ax_1a.legend()

# fig_1b, ax_1b = plt.subplots()
# # ax_1a.scatter(obs_days, obs_app_mag, label='Observed Data', color='red')
# ax_1b.plot(model_days_1b, cubic_mags_1b, label='Cubic Model', color='blue')
# ax_1b.scatter(obs_days+min_x_1b, obs_app_mag+min_y_1b, label='Fitted Data', color = 'green')
# ax_1b.errorbar(obs_days+min_x_1b, obs_app_mag+min_y_1b, yerr=unc, color = 'green', capsize=4)
# ax_1b.set_xlabel('Days Since Peak Brightness')
# ax_1b.set_xlim(model_days_1b.min(), model_days_1b.max())
# ax_1b.set_ylabel('Absolute Magnitude')
# ax_1b.set_ylim(ax_1b.get_ylim()[::-1])
# ax_1b.set_title('SN 1b Model')
# ax_1b.legend()

# fig_2b, ax_2b = plt.subplots()
# # ax_1a.scatter(obs_days, obs_app_mag, label='Observed Data', color='red')
# ax_2b.plot(model_days_2b, cubic_mags_2b, label='Cubic Model', color='blue')
# ax_2b.scatter(obs_days+min_x_2b, obs_app_mag+min_y_2b, label='Fitted Data', color = 'green')
# ax_2b.errorbar(obs_days+min_x_2b, obs_app_mag+min_y_2b, yerr=unc, color = 'green', capsize=4)
# ax_2b.set_xlabel('Days Since Peak Brightness')
# ax_2b.set_xlim(model_days_2b.min(), model_days_2b.max())
# ax_2b.set_ylabel('Absolute Magnitude')
# ax_2b.set_ylim(ax_2b.get_ylim()[::-1])
# ax_2b.set_title('SN 2b Model')
# ax_2b.legend()

# fig_2l, ax_2l = plt.subplots()
# # ax_1a.scatter(obs_days, obs_app_mag, label='Observed Data', color='red')
# ax_2l.plot(model_days_2l, cubic_mags_2l, label='Cubic Model', color='blue')
# ax_2l.scatter(obs_days+min_x_2l, obs_app_mag+min_y_2l, label='Fitted Data', color = 'green')
# ax_2l.errorbar(obs_days+min_x_2l, obs_app_mag+min_y_2l, yerr=unc, color = 'green', capsize=4)
# ax_2l.set_xlabel('Days Since Peak Brightness')
# ax_2l.set_xlim(model_days_2l.min(), model_days_2l.max())
# ax_2l.set_ylabel('Absolute Magnitude')
# ax_2l.set_ylim(ax_2l.get_ylim()[::-1])
# ax_2l.set_title('SN 2l Model')
# ax_2l.legend()

# fig_2p, ax_2p = plt.subplots()
# # ax_1a.scatter(obs_days, obs_app_mag, label='Observed Data', color='red')
# ax_2p.plot(model_days_2p, cubic_mags_2p, label='Cubic Model', color='blue')
# ax_2p.scatter(obs_days+min_x_2p, obs_app_mag+min_y_2p, label='Fitted Data', color = 'green')
# ax_2p.errorbar(obs_days+min_x_2p, obs_app_mag+min_y_2p, yerr=unc, color = 'green', capsize=4)
# ax_2p.set_xlabel('Days Since Peak Brightness')
# ax_2p.set_xlim(model_days_2p.min(), model_days_2p.max())
# ax_2p.set_ylabel('Absolute Magnitude')
# ax_2p.set_ylim(ax_2p.get_ylim()[::-1])
# ax_2p.set_title('SN 2p Model')
# ax_2p.legend()


plt.show()
