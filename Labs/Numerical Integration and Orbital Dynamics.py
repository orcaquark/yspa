from vpython import *

#radius multiplied by 800 and 2900 is to make earth and moon visible
earth=sphere(pos=vector(1*385.165,0,0), vel=vector(0,-0.01712*385.165,0), radius=0.0000426*385.165*800, make_trail=True, color=color.green)

sun=sphere(pos=vector(-0.00000301*385.165,0,0), vel=vector(0,0.0000000517*385.165,0), radius=0.00465*385.165, make_trail=True, color = color.yellow)
 
moon=sphere(pos=vector(1*385.165,1,0), vel=vector(0.000591,-0.01712*385.165, 0), radius=0.00452*2900, make_trail=True)

dt=0.25
t=0
G=0.00000000088813*385.165

while t<365*3:
    scene.camera.pos=earth.pos+vector(0,0,20)

    acc_s_on_e=vector((sun.pos-earth.pos)*(G*330000)/(sun.pos-earth.pos).mag)
    acc_e_on_s=vector((earth.pos-sun.pos)*(G)/(earth.pos-sun.pos).mag)
    acc_s_on_m=((sun.pos-moon.pos)*(G*330000)/(sun.pos-moon.pos).mag)
    acc_e_on_m=((earth.pos-moon.pos)*(G)/(earth.pos-moon.pos).mag)
    acc_m_on_s=((moon.pos-sun.pos)*(G*(1/81))/(moon.pos-sun.pos).mag)
    acc_m_on_e=((moon.pos-earth.pos)*(G*(1/81))/(moon.pos-earth.pos).mag)
    moon.vel = moon.vel + acc_e_on_m*dt + acc_s_on_m*dt
    earth.vel= earth.vel + acc_s_on_e*dt + acc_m_on_e*dt
    sun.vel= sun.vel + acc_e_on_s*dt + acc_m_on_s*dt
    moon.pos+=moon.vel*dt
    earth.pos+=earth.vel*dt
    sun.pos+=sun.vel*dt
    t+=dt
    rate(150)