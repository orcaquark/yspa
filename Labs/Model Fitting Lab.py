import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
import scipy
from scipy.interpolate import interp1d


star_path = '/home/student/Downloads/Warrener_star_model.txt'
warrener_star = np.loadtxt(star_path, comments='#', delimiter=',')

# given/testing data idk
days = warrener_star[:, 0]
absolute_mag = warrener_star[:, 1]

#creating models
linear_model = interp1d(days, absolute_mag, kind='linear')
cubic_model = interp1d(days, absolute_mag, kind='cubic')

#giving days to models (x-values)
model_days = np.linspace(days.min(), days.max(), 500)
#model y values
linear_mags = linear_model(model_days)
cubic_mags = cubic_model(model_days)

#observed data
obs_days = np.array([-4, -2.5, 1, 2])
obs_app_mag = np.array([1.46, 1.87, 1.08, 1.08])
unc = np.array([0.07, 0.09, 0.05, 0.05])

def find_chi_squared(x, y, type):
    #finding chi squared
    #f_x = linear_model(obs_days)
    model = interp1d(days, absolute_mag, kind=type)
    model_days = np.linspace(-100, 100, 200)
    f_x = model(obs_days+x)
    chi_num = (obs_app_mag+y-f_x)**2
    chi_den = unc **2
    chi_squared = np.sum(chi_num/chi_den)
    return chi_squared

#calculate chi2 on the grid of values
#note that we always want to loop over the y's first, then the x's
x=np.linspace(-5,5,200)
y=np.linspace(-5,5,200)

chi_squared_list = []

for j in range(len(y)):
    for i in range(len(x)):
        try:
            chi_squared=find_chi_squared(x[i], y[j], 'cubic')
        except ValueError:
            chi_squared=np.inf
        chi_squared_list.append(chi_squared)

#chi2list will naturally be a 1D array, but we need it to be a 2D array to make a plot with imshow. np.reshape can handle that
chi2=np.reshape(chi_squared_list,(len(x),len(y)))

figm, axm = plt.subplots()
axm_im = axm.imshow(chi2,origin='lower', extent=(-5,5,-5,5), norm=LogNorm()) #extent tells imshow what the x and y range are
figm.colorbar(axm_im, ax=axm)

# find indices of minimum values
min_index = np.unravel_index(np.argmin(chi2), chi2.shape)

# get the x and y values
min_x = x[min_index[1]]
min_y = y[min_index[0]]
min_chi2 = chi2[min_index]

print(f"Minimum chi-squared: {min_chi2}")
print(f"At x = {min_x}, y = {min_y}")

#plotting given data and models
fig, axs = plt.subplots()
axs.scatter(days, absolute_mag, label='Observed Data')
axs.plot(model_days, linear_mags, label='Linear Model', color='red')
axs.plot(model_days, cubic_mags, label='Cubic Model', color='green')
axs.scatter(obs_days+min_x, obs_app_mag+min_y)
axs.legend(title='Model Types')
axs.set_xlabel('Days Since Peak Brightness')
axs.set_ylabel('Absolute Magnitude')
axs.set_title('Warrener Star Model')
axs.legend(title='Model Types')

plt.show()