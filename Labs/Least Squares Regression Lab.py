import numpy as np
import matplotlib.pyplot as plt
import math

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




plt.figure()
y1 = np.array([27.40992241,
27.25989744,
27.18603663,
27.54895938,
27.28995162,
27.23913486,
27.40537072,
27.22564869,
27.21777858,
27.34146439])
x1 = np.array([1.04
,0.69
,0.51
,1.46
,0.68
,0.61
,1.06
,0.63
,0.61
,1.03])
plt.scatter(x1, y1)
# y_p1 = (0.5*x1) + 3
# plt.plot(x1, y_p1, color = "red")
s1, i1, u1 = find_lsrl(x1, y1)
plt.plot(x1, s1*x1 + i1, color = 'green')
print(f'Line of Best Fit: y = {s1}x + {i1}')
print(f'Uncertainty (std dev) of Plot 1 is: {math.sqrt(u1)}')
plt.title("Offset and Color Difference")
plt.xlabel("Std(g-r)")
plt.ylabel("Std(g) - Inst(g)")

# plt.figure()
# x2 = np.array([10.0, 8.0, 13.0, 9.0, 11.0, 14.0, 6.0, 4.0, 12.0, 7.0, 5.0])
# y2 = np.array([9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74])
# plt.scatter(x2, y2)
# y_p2 = (0.75*x2) + 1
# plt.plot(x2, y_p2, color = "red")
# s2, i2, u2 = find_lsrl(x2, y2)
# plt.plot(x2, s2*x2 + i2, color = 'green')
# print(f'Line of Best Fit: y = {s2}x + {i2}')
# print(f'Uncertainty of Plot 2 is: {u2}')
# plt.title("Plot 2")
# plt.xlabel("X Values")
# plt.ylabel("Y Values")

# plt.figure()
# x3 = np.array([10.0, 8.0, 13.0, 9.0, 11.0, 14.0, 6.0, 4.0, 12.0, 7.0, 5.0])
# y3 = np.array([7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73])
# plt.scatter(x3, y3)
# y_p3 = (0.5*x3) + 3.5
# plt.plot(x3, y_p3, color = "red")
# s3, i3, u3 = find_lsrl(x3, y3)
# plt.plot(x3, s3*x3 + i3, color = 'green')
# print(f'Line of Best Fit: y = {s3}x + {i3}')
# print(f'Uncertainty of Plot 3 is: {u3}')
# plt.title("Plot 3")
# plt.xlabel("X Values")
# plt.ylabel("Y Values")

# plt.figure()
# x4 = np.array([8.0, 8.0, 8.0, 8.0, 8.0, 8.0, 8.0, 19.0, 8.0, 8.0, 8.0])
# y4 = np.array([6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89])
# plt.scatter(x4, y4)
# y_p4 = 0.55*x4+2
# plt.plot(x4, y_p4, color = "red")
# s4, i4, u4 = find_lsrl(x4, y4)
# plt.plot(x4, s4*x4 + i4, color = 'green')
# print(f'Line of Best Fit: y = {s4}x + {i4}')
# print(f'Uncertainty of Plot 4 is: {u4}')
# plt.title("Plot 4")
# plt.xlabel("X Values")
# plt.ylabel("Y Values")

plt.show()

