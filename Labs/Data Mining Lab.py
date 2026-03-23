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

data_1 = "/home/student/Downloads/New Haven Weather Data/Condition_Sunrise_1.csv"
data_2 = "/home/student/Downloads/New Haven Weather Data/Condition_Sunrise_2.csv"
data_3 = "/home/student/Downloads/New Haven Weather Data/Condition_Sunrise_3 (copy).csv"

col_names = ['day', 'current_temp', 'weather', 'day_temp', 'night_temp']

calib_1 = pd.read_csv(data_1, names = col_names)
calib_2 = pd.read_csv(data_2, names = col_names)
calib_3 = pd.read_csv(data_3, names = col_names)
calib = pd.concat([calib_1, calib_2, calib_3], ignore_index=True)
calib = calib.drop_duplicates()

weather = calib_3['weather'].tolist()
day = calib_3['day'].tolist()
temp = calib_3['current_temp'].tolist()


clear_skies = 0
not_clear_skies = 0

for i in weather:
    if i == 'Fair' or i == 'Clear' or i =='Sunny' or i =="Mostly Clear" or i =="Mostly Sunny":
        clear_skies += 1
    else:
        not_clear_skies += 1

# monthly_clear_skies = {
#     'January': 0,
#     'February': 0,
#     'March': 0,
#     'April': 0,
#     'May': 0,
#     'June': 0,
#     'July': 0,
#     'August': 0,
#     'September': 0,
#     'October': 0,
#     'November': 0,
#     'December': 0
# }

# # loop through each month
# for i, row in calib.iterrows():
#     day = row['day']
#     weather = row['weather']
    
#     for month in monthly_clear_skies:
#         if month in day and weather == 'Fair':
#             monthly_clear_skies[month] += 1

# for month, count in monthly_clear_skies.items():
#     print(f"{month}: {count} fair days")


labels = 'Fair', 'Not Fair'
sizes = [clear_skies, not_clear_skies]

print(f'Clear Days: {clear_skies}, Not Clear Days: {not_clear_skies}')

fig_weather, ax_weather = plt.subplots()
ax_weather.pie(sizes, labels=labels)
plt.show()

# clear_temp = []
# notclear_temp = []


# for i, row in calib.iterrows():
#     temp = row['current_temp']
#     weather = row['weather']

#     if weather == 'Fair' or weather == 'Clear' or weather =='Sunny' or weather =="Mostly Clear" or weather =="Mostly Sunny":
#         clear_temp.append(temp)
    
#     else:
#         notclear_temp.append(temp)

# clear_temp_std = np.std(clear_temp)
# notclear_temp_std = np.std(notclear_temp)
# clear_temp_avg = np.average(clear_temp)
# notclear_temp_avg = np.average(notclear_temp)
# print(f'clear temp std: {clear_temp_std}, not clear temp std: {notclear_temp_std}')
# print(f'clear temp avg: {clear_temp_avg}, not clear temp avg: {notclear_temp_avg}')

