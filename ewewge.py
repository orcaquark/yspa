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
cubic_model_1a = interp1d(days_1a, absolute_mag_1a, kind='cubic')
#giving days to models (x-values)
model_days_1a = np.linspace(days_1a.min(), days_1a.max(), 500)
#model y values
cubic_mags_1a = cubic_model_1a(model_days_1a)

#creating models
cubic_model_1b = interp1d(days_1b, absolute_mag_1b, kind='cubic')
#giving days to models (x-values)
model_days_1b = np.linspace(days_1b.min(), days_1b.max(), 500)
#model y values
cubic_mags_1b = cubic_model_1b(model_days_1b)

#creating models
cubic_model_2b = interp1d(days_2b, absolute_mag_2b, kind='cubic')
#giving days to models (x-values)
model_days_2b = np.linspace(days_2b.min(), days_2b.max(), 500)
#model y values
cubic_mags_2b = cubic_model_2b(model_days_2b)

#creating models
cubic_model_2l = interp1d(days_2l, absolute_mag_2l, kind='cubic')
#giving days to models (x-values)
model_days_2l = np.linspace(days_2l.min(), days_2l.max(), 500)
#model y values
cubic_mags_2l = cubic_model_2l(model_days_2l)

#creating models
cubic_model_2p = interp1d(days_2p, absolute_mag_2p, kind='cubic')
#giving days to models (x-values)
model_days_2p = np.linspace(days_2p.min(), days_2p.max(), 500)
#model y values
cubic_mags_2p = cubic_model_2p(model_days_2p)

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
plt.show()