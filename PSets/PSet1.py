import math
import numpy as np
import matplotlib.pyplot as plt


def main():
    # problem 1
    print("problem 1")
    sum_0, error_0 = problem1(10)
    sum_1, error_1 = problem1(100)
    sum_2, error_2 = problem1(1000)
    print (f"Calculated sum of π/4 for 10 terms is {sum_0} with an error of {round(error_0, 2)}%")
    print (f"Calculated sum of π/4 for 100 terms is {sum_1} with an error of {round(error_1, 2)}%")
    print (f"Calculated sum of π/4 for 1000 terms is {sum_2} with an error of {round(error_2, 2)}%")
    print (f"Real sum of π/4 is {math.pi/4}")

    # problem 2
    print("problem 2")
    sorted_b_list, b_count, sorted_c_list, c_count = problem2()
    print(f"Sorted Bubble List: {sorted_b_list}, Bubble Count: {b_count}")
    print(f"Sorted Comb List: {sorted_c_list}, Comb Count: {c_count}")

    # problem 3
    print("problem 3")
    s_angles_to_d_angles = problem3a()
    d_angles_to_s_angles = problem3b()
    print(f"Decimal angles: {s_angles_to_d_angles}")
    print(f"Sexagesimal angles: {d_angles_to_s_angles}")

    #problem 4
    print("problem 4")
    matrix_2x2 = np.array([[1, 2], [3, 4]])
    det_2x2 = problem4a(matrix_2x2)
    print(f"The determinant of the matrix \n {matrix_2x2} \nis {det_2x2}")

    matrix_3x3, det_3x3 = problem4b()
    print(f"The determinant of the matrix \n {matrix_3x3} \nis {det_3x3}")
    
    # problem 5
    problem5()

def problem1(num):
    # find pi/4 using leibtnitz formula
    total = 0
    for i in range(num):
        value = (1/(1+2*i)) * (-1)**i
        total += value

    # calculates percent error with actual value
    percent_error = abs((math.pi/4 - total) / (math.pi/4)) * 100
    return total, percent_error

def problem2():
    # sorts list using bubble sort and comb sort
    bubble_list = [5, 0, 9, 8, 7, 1, 4, 3, 2, 6] 
    comb_list = [5, 0, 9, 8, 7, 1, 4, 3, 2, 6]
    bubble_count = 0
    comb_count = 0

    # sorts list using bubble sort
    for i in range(len(bubble_list)):
        swap = False
        
        # checks if swap needs to happen
        for j in range(len(bubble_list) - 1 - i):
            # adds one to count for every comparison
            bubble_count += 1
            
            if bubble_list[j] > bubble_list[j+1]:
                bubble_list[j], bubble_list[j+1] = bubble_list[j+1], bubble_list[j]
                swap = True
        
        # if no swaps happen, the list is sorted
        if not swap:
            break

    # sorts list using comb sort
    # gap logic/math
    scaling_factor = 1.3
    gap = int(len(comb_list)/scaling_factor)

    for i in range(len(comb_list)):
        # if gap is 0, list is sorted
        if gap == 0:
            break
        
        # checks if swap needs to happen
        for j in range(len(comb_list) - int(gap) - i):
            # adds one to count for every comparison
            comb_count += 1
           
            if comb_list[j] > comb_list[j + int(gap)]:
                comb_list[j], comb_list[j + int(gap)] = comb_list[j + int(gap)], comb_list[j]
        
        # gap logic/math
        gap = int(gap / scaling_factor)
    
    return bubble_list, bubble_count, comb_list, comb_count

def sigfigs(num_str):
    # finds sigfigs of a number
    # this took me way too long
    # follows sig figs rules
    # i fear i do not fully understand what i have created but it works
    sig_figs = 0

    # gets rid of negative
    num_str = num_str.lstrip('-')

    if '.' in num_str:
        # splits number into whole and decimal parts
        whole_part, decimal_part = num_str.split('.')
        
        if whole_part != "" and int(whole_part) == 0:
            decimal_part = decimal_part.lstrip('0')
            sig_figs += len(decimal_part)
        
        else:
            whole_part = whole_part.lstrip('0')
            sig_figs += len(whole_part)
            sig_figs += len(decimal_part)

    else:
        num_str = num_str.strip('0')
        sig_figs = len(num_str)

    return sig_figs

def rounding_sigfigs(num, sig_figs):
    # rounds a number to a certain number of sig figs
    # found on stack overflow
    # https://stackoverflow.com/questions/3410976/how-to-round-a-number-to-significant-figures-in-python
    return '{:g}'.format(float('{:.{p}g}'.format(num, p=sig_figs)))


def problem3a():
    #sexagesimal angles to decimal angles
    s_angles = [[11, 54, 0],
                [-60, 31, 10],
                [-8, 45, 15.94],
                [72, 55, 41.38]]
    
    d_angles = []

    for i in range(len(s_angles)):
        value = 0
        
        # negative logic, if negative, makes all values negative for math
        if s_angles[i][0] < 0:
                s_angles[i][1], s_angles[i][2] = -s_angles[i][1], -s_angles[i][2]
        
        # converts sexagesimal to arcseconds for sigfigs
        arcseconds = s_angles[i][0] * 3600 + s_angles[i][1] * 60 + s_angles[i][2]
        arcseconds_str = str(arcseconds)
        sig_figs = sigfigs(arcseconds_str)
        
        # convert sexagesimal to decimal
        for j in range(3):
            value += s_angles[i][j]/60**j

        # applies sigfigs to decimal
        value = rounding_sigfigs(value, sig_figs)
        value = float(value) 

        # adds converted value to list
        d_angles.append(value)
    return(d_angles)

def problem3b():
    # decimal angles to sexagesimal angles
    d_angles = [60.04, 89.99999, -23.43715]
    s_angles = []

    for j in range(len(d_angles)):
        
        # negative logic; converts to positive for math and keeps track of sign
        sign = 1
        if d_angles[j] < 0:
            d_angles[j] *= -1
            sign = -1
        
        # convert decimal to sexagesimal
        degrees = int(d_angles[j])
        minutes = int((d_angles[j] - degrees) * 60)
        seconds = (d_angles[j] - degrees - minutes/60) * 3600

        # apply sign
        degrees *= sign
        
        # sigfig exception
        if seconds == 0:
            seconds = int(seconds)

        # sigfig logic
        # sigfigs of arcseonds = number of decimal places in d_angles - 1
        if '.' in str(d_angles[j]):
            d_whole_part, d_decimal_part = str(d_angles[j]).split('.')
            d_decimal_places = len(d_decimal_part)

        
            sig_figs = d_decimal_places - 1
            seconds = rounding_sigfigs(seconds, sig_figs)

            seconds = float(seconds)

            # convert seconds to int if whole number
            if seconds % 1 == 0:
                seconds = int(seconds)  

        # adds converted value to list
        s_angles.append((degrees, minutes, seconds))
    return(s_angles)

def problem4a(matrix):
    # finds determinant of a 2x2 matrix
    det = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    return det

def problem4b():
    # finds determinant of 3x3 matrix using 2x2 determinant function
    matrix = np.array([[1, 2, 3], 
                       [4, 5, 6], 
                       [7, 8, 9]])

    # submatrices for determinant math
    sub_matrix1 = matrix[1:3, 1:3]
    sub_matrix2 = matrix[1:3, [0, 2]]
    sub_matrix3 = matrix[1:3, 0:2]

    # determinant math using 2x2 determinant function
    det = matrix[0][0] * problem4a(sub_matrix1) - matrix[0][1] * problem4a(sub_matrix2) + matrix[0][2] * problem4a(sub_matrix3)
    return matrix, det

def problem5():
    # x-axis (days)
    days_of_month = np.arange(30) + 1
    
    # there has to be a faster way to input this
    # y-axis (high temp for that day in fahrenheit)
    high_temp = np.array([68, 74, 82, 88, 85, 87, 79, 
                          74, 73, 81, 84, 90, 82, 65, 
                          61, 64, 75, 84, 91, 83, 90, 
                          88, 97, 99, 96, 86, 75, 83, 
                          86, 89])

    # plot settings
    plt.scatter(days_of_month, high_temp, s = 15, color='purple')
    plt.title("High Temperatures on June 2025 in Paoli, PA")
    plt.xlabel("Days of Month")
    plt.ylabel("High Temperature (°F)")
    plt.show()

if __name__ == "__main__":
    main()