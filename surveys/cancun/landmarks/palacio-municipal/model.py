"""Ayuntamiento de Benito Juárez and its scalloped west arcade."""
from math import sin,cos,pi
from art import glass,metal,pavers,lit

PLACE=dict(
    name="Palacio Municipal de Benito Juárez",
    at=[-86.82481813,21.16141138],angle=-2,group="building",
    view=[-1,0,4.6,19.18,64,108],detail=127,
    replace=[[-3.55,0,12.2,53.2],[8.7,-24.25,11.8,4.75],
             [7.8,-2.3,10.4,14.3],[18.3,0,12,53.3],[-10.95,-.4,2.7,7.3]],
    clear=[[5.8,0,38.5,53.6]])

W="f6f3e7"
D="d6cdbd"
G=glass("243e4a")


def arch(m,y):
    # Through openings in the upper gallery and individual dips in the parapet.
    n=10 if m.detail else 6
    for j in range(n):
        def point(i):
            a=pi*(1-i/n)
            return y+1.98*cos(a),4.69+2.54*sin(a),8.86-.78*sin(a)
        a,b,c=point(j)
        u,v,w=point(j+1)
        for x in [-9.61,-9.16]:
            m.quad((x,a,b),(x,u,v),(x,u,w),(x,a,c),W)
        m.quad((-9.61,a,c),(-9.16,a,c),(-9.16,u,w),(-9.61,u,w),W)
        m.quad((-9.61,a,b),(-9.16,a,b),(-9.16,u,v),(-9.61,u,v),D)
    m.box(-9.35,y,3.15,.52,3.99,1.54,W,bottom=False)
    for z in (.33,4.7):
        m.box(-6.89,y,z,.11,2.68,2.2,G,bottom=False)
        if m.detail:
            for j in (-1,0,1):
                m.box(-6.99,y+j*.76,z,.08,.081,2.23,"352f2c")
            m.box(-6.99,y,z+1.24,.09,2.71,.085,"352f2c")


def build(m):
    m.box(-7.91,0,0,4.74,53.2,.29,pavers("ded4c5"),bottom=False)
    m.box(-1.75,0,0,10.08,53.2,8.03,W,bottom=False,top="ad7158")
    m.box(-8.2,0,3.04,2.93,53.2,.23,W,bottom=False)
    for s in (-1,1):
        for i in range(5):
            y=s*(3.72+i*4.56)
            m.box(-8.13,y,0,2.95,.61,8.86,W,bottom=False)
            arch(m,y+s*2.28)
            if i%2==0:
                m.light(-10.44,y+s*2.28,.56,5.76,"ffcf84")
        m.box(-8.14,s*26.28,0,2.95,.63,8.86,W,bottom=False)
    # Deep central stair tower and screened balcony. No crest or lettering.
    m.box(-9.76,0,0,5.05,7.37,3.22,W,bottom=False)
    m.box(-9.69,0,3.18,5.26,7.42,1.55,W,bottom=False)
    m.box(-10.31,0,4.73,.2,7.44,1.73,"958e82",bottom=False)
    m.box(-9.6,0,6.46,5.46,7.42,4.41,W,bottom=False)
    for j in range(-5,6):
        m.box(-10.47,j*.625,4.74,.21,.11,1.73,D,bottom=False)
    m.light(-12.8,0,5.3,6.7,"ffdeb4")
    for x,y,w,d,h in [(7.8,-24.25,9.03,4.7,7.2),(7.8,-2.3,9.03,14.3,7.9),
                       (18.26,-15.4,11.9,22.8,7.3),(18.26,2.55,11.9,13.09,8.64),
                       (18.26,17.88,11.9,17.5,11.96),(7.8,25.3,9,2.6,7.85)]:
        m.box(x,y,0,w,d,h,D,bottom=False,top="c4bbae")
        m.box(x,y,h,w+.21,d+.21,.21,W,bottom=False,top="ad7158" if abs(y)>10 else "d8d1c0")
    for j in range(13):
        for z in (1.08,4.81):
            m.box(24.24,-23.8+j*4,z,.12,2.66,1.66,G,bottom=False)
    if m.detail:
        for j in range(5):
            m.box(14.52+1.74*j,15.8,12.17,1.25,3,.8,"aca59a")
        for x,y in [(3.16,-4),(15,18),(-1.5,10)]:
            m.column(x,y,8,.14,12.5,metal("73777a"),5,upper=.035)
        for i in range(6):
            m.box(-10.1+i*.69,0,10.87,.22,2.38,1.15,"636969")
        for x in (-15.5,-23,-31):
            for i in (-1,1):
                m.tree(x,i*22.3,0,6.26+(x%4)*.32,"palm")
    # Front walk and stone landing. The municipal emblems stay off the model.
    m.box(-12,0,.01,3.35,52.9,.1,pavers("d4c4ae"),bottom=False)
    for k in range(3):
        m.box(-13.6+.5*k,0,.11,.54,8,.065*(k+1),"eee4cf")
    for y in (-3.59,3.59):
        m.box(-11.06,y,4.73,2.42,.24,1.73,W)
    if m.detail:
        for s in (-1,1):
            for i in range(5):
                y=s*(6+i*4.56)
                m.box(-8.23,y,7.49,2.84,3.96,.38,"9f9385")
                m.box(-8.5,y,7.34,.19,1.94,.16,lit("ffdaa4"))
                m.box(-8.5,y,2.93,.14,1.2,.13,lit("ffdaa4"))
                m.light(-8.78,y,6.27,3.35,"ffc68a",True)
                m.box(-8.04,y,4.69,2.55,3.98,.13,"b9aa96")
                m.box(-9.64,y,4.65,.12,3.94,.1,"d0beac")
                m.box(-11.71,y,.11,3.31,.075,.02,"aa9584")
                for j in [-1,1]:
                    m.box(-9.72,y+1.96*j,.25,.32,.33,.54,D)
        for y in (-17,-13,9,15,20):
            m.tree(7.92,y,0,7.88+(y%3)*.68,"palm")
