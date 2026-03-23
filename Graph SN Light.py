import matplotlib.pyplot as plt
import numpy as np

# Data
jd = np.array([
    2460869.268, 2460869.271,
    2460870.269, 2460870.271,
    2460870.879, 2460870.890,
    2460872.883, 2460872.895,
    2460875.797, 2460875.818
])

mag = np.array([
    16.955, 16.841,
    16.959, 16.929,
    17.129, 17.008,
    17.167, 17.179,
    17.778, 17.682
])
# 0.114, 0.03, 0.121, -0,01, 0.096

mag_err = np.array([
    0.089, 0.119,
    0.116, 0.155,
    0.060, 0.080,
    0.082, 0.106,
    0.113, 0.144
])

filters = np.array([
    'G', 'R',
    'G', 'R',
    'G', 'R',
    'G', 'R',
    'G', 'R'
])

# separate by filter
def get_filter_data(filter_name):
    mask = filters == filter_name
    return jd[mask], mag[mask], mag_err[mask]

jd_sg, mag_sg, err_sg = get_filter_data('G')
jd_sr, mag_sr, err_sr = get_filter_data('R')

# g filter
plt.errorbar(jd_sg, mag_sg, yerr=err_sg, fmt='o', color='green', label='G Filter', capsize=4)
plt.plot(jd_sg, mag_sg, color='green', linestyle='-')
plt.fill_between(jd_sg, mag_sg - err_sg, mag_sg + err_sg, color='green', alpha=0.2)

# r filter
plt.errorbar(jd_sr, mag_sr, yerr=err_sr, fmt='o', color='red', label='R Filter', capsize=4)
plt.plot(jd_sr, mag_sr, color='red', linestyle='-')
plt.fill_between(jd_sr, mag_sr - err_sr, mag_sr + err_sr, color='red', alpha=0.2)
plt.plot(2460885.790, 18, marker=r'$\downarrow$', color = 'green', alpha=0)
plt.plot(2460885.780, 18, marker=r'$\downarrow$', color = 'red', alpha=0)
plt.text(2460885.790, 18, r'$\downarrow$', color='green', fontsize=20, ha='center', va='center')
plt.text(2460885.780, 18, r'$\downarrow$', color='red', fontsize=20, ha='center', va='center')


plt.gca().invert_yaxis()

plt.title('Magnitude vs JD')
plt.xlabel('Julian Date')
plt.xlim(2460869)
plt.ylabel('Magnitude')
plt.legend()
plt.tight_layout()
plt.show()
