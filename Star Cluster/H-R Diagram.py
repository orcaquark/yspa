from astropy.io import fits
import matplotlib.pyplot as plt
from matplotlib.cm import get_cmap
import numpy as np
from astropy.table import Table
from collections import defaultdict

#insert file path here
file_path = "/home/student/Downloads/Yapsi Isochrones/yapsi_w_X0p625451_Z0p004549.dat"
data = Table.read(file_path, format = 'ascii')

# gets metal and hydrogen fraction from file name
a, metal = file_path.split('Z')

path, hydrogen = a.split('X')
if 'p' in hydrogen:
    hydrogen = hydrogen.replace('p', '.', 1)

hydrogen = hydrogen[:8]
hydrogen = float(hydrogen)

if 'p' in metal:
    metal = metal.replace('p', '.', 1)

metal = metal[:8]
metal = float(metal)

# finds metallicity
metallicity = np.log10((metal/hydrogen)/0.0230005)
print(metal, hydrogen)

print(metallicity)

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

fig_1, ax_1 = plt.subplots()

cmap = get_cmap('viridis', len(unique_age))

# for all models/ages
for i in unique_age:
    b_v = all_star_ages[i]["col8"]
    v = all_star_ages[i]['col6']
    ax_1.plot(b_v, v)
    ax_1.plot(b_v, v, label=f'Age {i:.3f}',  color=cmap(i))

#code for one
# TO DO: make it so it loops through and plots one graph with data, and another plot with data and so on
# b_v = all_star_ages[0.02]["col8"]
# v = all_star_ages[0.02]['col6']
# ax_1.plot(b_v, v)
# ax_1.plot(b_v, v, label=f'Age {0.02:.3f}',  color=cmap(0.02))


cmd_data = '/home/student/Downloads/color_corrected_CMD_data.txt'
v_cmd, bv_cmd = np.loadtxt(cmd_data)

# TO DO: AUTOMATE
ax_1.scatter(bv_cmd, v_cmd-10.5, s=0.6)
ax_1.set_title("isochone thingy")
ax_1.set_xlabel("B-V")
ax_1.set_ylabel("V")
ax_1.set_ylim(ax_1.get_ylim()[::-1])
ax_1.legend(title="Star Age (Gyr)", fontsize='x-small', title_fontsize='small', loc='center left', bbox_to_anchor=(1, 0.5), borderaxespad=0.5)

plt.show()