import math
import numpy as np
import matplotlib.pyplot as plt


def main():
    print(problem3(287.067, 2460863.107))

def problem3(longitude , julian_day):
    # calculates local mean sidereal time from longitude and julian day
    # formula used from https://www.omnicalculator.com/everyday-life/sidereal-time
    # longitude must be from 0-360, going eastward

    LMST = 0
    GMST = 0

    #converts longitude to hours
    longitude_hours = longitude/15

    D = julian_day - 2451545.0 # number of days in this century
    t = D/36525.0 # fraction of the century elapsed

    GMST = 280.46061837 + 360.98564736629 * D + (0.000387933 * t**2) - ((t**3)/38710000)
    
    # finds modulos by removing full days
    GMST = GMST % 360

    # converts angles to horus
    GMST = GMST / 15

    LMST = GMST + longitude_hours

    # finds modulos in case sum is greater than one day
    LMST = LMST % 24

    # converts decimal hours to hours, mins, secs
    hours = int(LMST)
    minutes = int((LMST - hours) * 60)
    seconds = (LMST - hours - minutes/60) * 3600

    return (hours, minutes, seconds)


if __name__ == "__main__":
    main()