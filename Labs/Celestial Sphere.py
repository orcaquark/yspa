from vpython import *
c= canvas(width=1200, height=800, background=color.white)
# equator
ring(pos=vec(0,0, 0), axis=vec(0, 1, 0), radius = 3, thickness = 0.01, color=color.black)
# ecliptic
ellipsoid(pos=vec(0, 0, 0), axis=vec(1, 0.434, 0), length=6, height=0.1, width=6, color=color.cyan, opacity= 0.5)
# label ecliptic
text(pos=vec(4.2, 1.7, 0), text='NEP', align='right', color=color.black, font='sans', billboard = True, height = 0.22)
# ncp and scp line
cylinder(pos=vec(0, -3.5, 0), axis=vec(0, 7, 0), color=color.black, radius = 0.02)
# ncp and scp labels
text(pos=vec(0, 3.75, 0), text='NCP', align='center', color=color.black, font='sans', billboard = True, height = 0.22)
text(pos=vec(0, -3.75, 0), text='SCP', align='center', color=color.black, font='sans', billboard = True, height = 0.22)

#ra lines
cylinder(pos=vec(-3, -1.3, 0), axis=vec(6, 2.6, 0), color=color.black, radius = 0.02)
cylinder(pos=vec(0, 0, -3.5), axis=vec(0, 0, 7), color=color.black, radius = 0.02)
# ra lines
ring(pos=vec(0,0, 0), axis=vec(0, 0, 1), radius = 3, thickness = 0.01, color=color.red)
ring(pos=vec(0,0, 0), axis=vec(1, 0, 0), radius = 3, thickness = 0.01, color=color.red)
#ra labels
text(pos=vec(3.6, 1.4, 0), text='6h', align='center', color=color.black, font='sans', billboard = True, height = 0.2)
text(pos=vec(-3.6, -1.4, 0), text='18h', align='center', color=color.black, font='sans', billboard = True, height = 0.2)
text(pos=vec(0, 0, 3.5), text='0h', align='center', color=color.black, font='sans', billboard = True, height = 0.2)
text(pos=vec(0, 0, -3.5), text='12h', align='center', color=color.black, font='sans', billboard = True, height = 0.2)
#arrow
arrow(pos=vec(0, 0, 0), axis=vec(-3, -0.58, -0.4), color=color.red, round = True, shaftwidth = 0.1)
#outside sphere
sphere(pos=vec(0, 0, 0), radius=3, opacity = 0.05)