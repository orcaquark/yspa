import matplotlib.pyplot as plt
import numpy as np


x = np.array([1.1, 1.6, 2.0, 2.1, 2.9, 3.2, 3.3, 4.4, 4.9])
y = np.array([72.61, 72.91, 73.00, 73.11, 73.52, 73.70, 76.10, 74.26, 74.51])

x_squared = x**2
xy = x*y
N = len(x)

sum_x = np.sum(x)
sum_y = np.sum(y)
sum_x_squared = np.sum(x_squared)
sum_xy = np.sum(xy)

slope = ((N*sum_xy)-(sum_x*sum_y))/((N*sum_x_squared)-sum_x**2)
intercept = (sum_y-slope*sum_x)/(N)

x_fit = x
y_fit = slope*x + intercept

residual = y - y_fit

print(f' Residuals: {residual}')

x_given = 3.5
predicted_y = slope*x_given+intercept
std = np.std(residual)
predicted_y_low = predicted_y - std
predicted_y_high = predicted_y + std
print(f'For x = {x_given}, the predicted y-value is {predicted_y} with an uncertainty estimate of 1 standard deviation (plus or minus {std}), which is {predicted_y_low} to {predicted_y_high}')
print(f'y={slope}x+{intercept}')

mask = np.abs(residual) <= 2 * std

new_x = x[mask]
new_y = y[mask]
new_residual = residual[mask]

new_x_squared = new_x**2
new_xy = new_x*new_y
new_N = len(new_x)

new_sum_x = np.sum(new_x)
new_sum_y = np.sum(new_y)
new_sum_x_squared = np.sum(new_x_squared)
new_sum_xy = np.sum(new_xy)

new_slope = ((new_N*new_sum_xy)-(new_sum_x*new_sum_y))/((new_N*new_sum_x_squared)-new_sum_x**2)
new_intercept = (new_sum_y-new_slope*new_sum_x)/(new_N)

new_x_fit = new_x
new_y_fit = new_slope*new_x + new_intercept
print(f' New Residuals: {new_residual}')
print(f'New y={new_slope}x+{new_intercept}')

new_x_given = 3.5
new_predicted_y = new_slope*new_x_given+new_intercept
new_std = np.std(new_residual)
new_predicted_y_low = new_predicted_y - new_std
new_predicted_y_high = new_predicted_y + new_std
print(f'For x = {new_x_given}, the predicted y-value is {new_predicted_y} with an uncertainty estimate of 1 standard deviation (plus or minus {new_std}), which is {new_predicted_y_low} to {new_predicted_y_high}')

plt.scatter(x, y, color = "blue")
plt.title("Some Data")
plt.xlabel("X Values")
plt.ylabel("Y Values")

plt.figure()
plt.plot(x_fit, y_fit, color = "red")
plt.scatter(x, y, color = "blue")
plt.title("Line of Best Fit")
plt.xlabel("X Values")
plt.ylabel("Y Values")

plt.figure()
plt.scatter(new_x, new_y, color = "blue")
plt.title("Normalized Data")
plt.xlabel("X Values")
plt.ylabel("Y Values")

plt.figure()
plt.plot(new_x_fit, new_y_fit, color = "red")
plt.scatter(new_x, new_y, color = "blue")
plt.title("Normalized Line of Best Fit")
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.show()
    


