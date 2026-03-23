import math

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

    # # converts decimal hours to hours, mins, secs
    # hours = int(LMST)
    # minutes = int((LMST - hours) * 60)
    # seconds = (LMST - hours - minutes/60) * 3600

    return (LMST)

print(problem3(287.0698, 2460885.750008))

def coordinate_transform(lat, long, local_time, RA, dec):
    az = 0
    alt = 0
    conversion = math.pi/180

    # local time in julian days
    local_time = 2460865.576393

    # finding lst
    LST = problem3(long, local_time)
    
    # finding HA
    HA = 0
    HA = LST - RA

    #equations wooo
    alt_placeholder = math.sin(lat*conversion) * math.sin(dec*conversion) + math.cos(lat*conversion) * math.cos(dec*conversion) * math.cos(HA*15*conversion)
    alt = math.asin(alt_placeholder)
    
    az_placeholder = ((-1 * math.cos(dec*conversion)) * math.sin(HA*15*conversion)) / math.cos(alt)
    az = math.asin(az_placeholder)


    alt *= 180/math.pi
    az *= 180/math.pi

    # math.asin only considers 90 to -90 degrees. since there are two potentual values, and it only returns one,
    # this makes it so the negative values get converted to the equivalent positive ones as az is not neg
    # if it is already positive, then theres two potential values idk which one
    if az < 0:
        az =abs(az)
        az+=180
        
    return az, alt

print(coordinate_transform(41.3186, 287.0698, 21.833, 13.0375, 3.4278))