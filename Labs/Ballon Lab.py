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

data_1 = "/home/student/Downloads/ballon data.csv"

col_names = ['write uptime', 'Lat', 'Long', 'GPS_Elevation', 'Temp', 'humidity', 'altitude', 
             'Pressure', 'dropstat', 'cps unit', 'cps value', 'cpm unit', 'cpm value', 'rad unit', 'rad value', 'slow idk']
calib_1 = pd.read_csv(data_1, names = col_names)

time = calib_1['write uptime'].tolist()
altitude = calib_1['altitude'].tolist()
temp = calib_1['Temp'].tolist()
humidity = calib_1['humidity'].tolist()
rad_micro_thingy = calib_1['rad value'].tolist()

fig1, ax1 = plt.subplots()
ax1.scatter(time, altitude, s = 8)
ax1.set_xlabel('Altitude')
ax1.set_ylabel('Radiation (uSv/Hr)')
ax1.set_title('Radiation vs Altitude')
plt.show()




