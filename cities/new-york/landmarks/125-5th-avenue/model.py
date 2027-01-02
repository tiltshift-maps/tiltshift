"""Fifth Avenue frontage. Local x runs south along the avenue, y into the block."""
from art import room_window, glass, metal, brick
from math import pi, cos, sin

PLACE = dict(name="125–127 Fifth Avenue", group="building",
             at=[-73.99084563, 40.73925246], angle=-118.82,
             replace=[[0, 0, 3, 4]],
             view=[0,-14,11,20.48,41,121], frame=412)

clay, light, shade = "d4b39a", "f3dac0", "a67864"
bronze, edge = metal("364747"), metal("64807b")
roof, zinc = "827e78", metal("a6aaa7")
F = -15.28


def build(m):
    # Rear court has a low roof spanning the whole lot.
    m.box(0,(F+11.54)/2,0,13.952,11.54-F,17.4,brick("926457"),top=roof,bottom=False)
    m.box(0,13.41,0,13.952,3.74,5,brick("956c60"),top="726e68",bottom=False)

    def front(x,z,w,h,d,c,base=0):
        m.box(x,F-base-d/2,z,w,d,h,c)

    def panel(x,z,w,h,c,out):
        front(x,z,w,h,.045,c,out-.045)

    def motif(x,z,r,c,n=8):
        y = F - .183
        apex = F - .207 if n == 4 else y
        for j in range(n):
            a,b=j*2*pi/n,(j+1)*2*pi/n
            m.tri((x,apex,z),(x+r*cos(a),y,z+r*sin(a)),
                  (x+r*cos(b),y,z+r*sin(b)),c)

    m.box(0,F+.04,0,13.94,.24,18.62,clay,bottom=False)
    # Two recessed shops with inside doors beside the narrow common lobby.
    for sign in (-1,1):
        x=3.74*sign
        front(x,0,5.48,3.93,.08,bronze,.08)
        door=sign*1.94
        panel(x,.23,5.26,3.52,glass("597678"),.18)
        front(door,0,1.55,2.91,.14,edge,.15)
        panel(door,.07,1.32,2.74,glass("233e43"),.31)
        front(x,2.92,5.44,.12,.17,bronze,.15)
        front(sign*4.55,0,3.73,.24,.152,edge,.15)
        for u in (2.74,4.56):
            front(sign*u,.18,.085,3.58,.11,bronze,.15)
        if m.detail:
            front(door,0,.05,2.86,.08,edge,.28)
            for dx in (-.12,.12):
                front(door+dx,1,.035,.65,.07,light,.29)
            for u in (1.06,6.42):
                front(u*sign,0,.13,3.92,.21,shade,.06)
    front(0,0,1.42,3.88,.12,bronze,.08)
    panel(0,.08,1.18,2.78,glass("29454a"),.22)
    panel(0,3.03,1.18,.68,glass("577478"),.22)
    for x in (-.84,.84):
        front(x,0,.19,4.15,.24,light)
    for z,h,d,c in [(4,.13,.22,shade),(4.13,.28,.19,clay),(4.41,.13,.32,light),
                    (17.32,.14,.26,light),(17.46,.09,.18,shade),(18.5,.14,.25,light),
                    (18.64,.1,.29,shade)]:
        front(0,z,13.94,h,d,c)

    for center in (-3.33,3.33):
        # Each half has a double-width pivot light flanked by narrow lights.
        for floor in range(4):
            z=4.57+3.35*floor
            for dx,w in [(-2.25,1.32),(0,2.83),(2.25,1.32)]:
                x=center+dx
                front(x,z,w+.09,2.69,.062,bronze,.08)
                pane=room_window("48616b" if dx else "536f79",x,F,z)
                panel(x,z+.085,w-.08,2.52,pane,.163)
                if m.detail:
                    front(x,z-.025,w+.17,.09,.21,light)
                    front(x,z+2.68,w+.14,.065,.19,shade)
                    if dx==0:
                        front(x,z+.08,.047,2.54,.065,edge,.14)
            if floor<3:
                front(center,z+2.75,5.94,.54,.055,shade,.08)
                if m.detail:
                    for i in range(8):
                        x=center+(i-3.5)*.738
                        panel(x,z+2.77,.67,.5,clay,.155)
                        for a,b in ((0,.112),(0,-.112),(.112,0),(-.112,0)):
                            motif(x+a,z+3.02+b,.11,"926650",6)
                        motif(x,z+3.02,.072,light,4)
        for x in (center-1.497,center+1.497):
            m.prism([(x-.105,F-.06),(x,F-.34),(x+.105,F-.06)],4.54,17.32,clay)
            if m.detail:
                front(x,4.54,.052,12.78,.10,light,.26)
        # Blind pointed arcade below the copper coping.
        for i in range(10):
            x=center+(i-4.5)*.59
            panel(x,17.64,.38,.48,shade,.105)
            m.tri((x-.19,F-.105,18.12),(x+.19,F-.105,18.12),(x,F-.105,18.36),shade)
            if m.detail:
                motif(x,17.89,.127,light)
                front(x,17.67,.055,.34,.05,clay,.11)
                front(x,17.35,.11,.18,.30,light)

    for x in (-6.66,0,6.66):
        front(x,4.45,.55,14.38,.22,clay)
        for dx in (-.225,.225):
            front(x+dx,4.49,.072,14.15,.11,light,.21)
        for z,w,h in [(4.3,.59,.41),(16.91,.6,.23),(17.14,.62,.18),(18.69,.63,.15)]:
            front(x,z,w,h,.36,light)
        m.column(x,F-.14,18.84,.36,.82,clay,4,upper=.045,phase=pi/4)
        m.column(x,F-.14,19.66,.067,.19,light,6,upper=.015)

    # Head house, roof perimeter, service runs and condensers.
    m.box(1.19,-12.06,17.4,3.14,4.09,3,metal("786962"),bottom=False)
    m.box(1.19,-12.06,20.4,3.3,4.22,.1,zinc)
    for x in (-6.85,6.85):
        m.box(x,-1.87,17.4,.24,26.81,.41,shade,top=light)
        m.box(x,13.41,5,.24,3.73,.38,shade)
    m.box(0,11.4,17.4,13.45,.26,.41,shade,top=light)
    m.box(0,15.15,5,13.45,.23,.38,shade)
    for x in (-3.9,4.85):
        m.box(x,-.4,17.4,.36,15,.24,zinc)
        for y in (-5,-3,4.5):
            m.box(x,y,17.4,1.45,1.59,.86,zinc,top="c4bfb4")
            m.column(x,y,18.26,.49,.07,bronze,10)
            if m.detail:
                m.column(x,y,18.33,.15,.055,zinc,8)
    if m.detail:
        for i in range(11):
            m.box(-.26+i*.29,-14.13,17.5,.053,.07,2.82,zinc)
    # Rear windows and iron escape above the low extension.
    for floor in range(4):
        z=5.41+3.11*floor
        for x in (-5.38,-3.24,-1.08,1.08,3.24,5.38):
            m.box(x,11.57,z,1.25,.1,2.07,room_window("414e53",x,11.54,z))
            if m.detail:
                m.box(x,11.62,z-.1,1.44,.23,.1,clay)
                m.box(x,11.63,z+1.02,1.24,.08,.08,bronze)
        m.box(0,12.2,z-.17,4.2,1.4,.13,bronze)
        m.box(0,12.85,z+.81,4.2,.06,.07,bronze)
        intervals = 16 if m.detail else 4
        for i in range(intervals+1):
            m.box(-2.06+4.12*i/intervals,12.85,z-.07,.05,.05,.91,bronze)
        for sign in (-1,1):
            m.box(2.06*sign,12.18,z+.81,.055,1.35,.07,bronze)
            m.beam((2*sign,11.51,z-.9),(2*sign,12.79,z-.14),.052,bronze,4)
        if floor:
            for y in (11.84,12.54):
                m.beam((-1.55,y,z-3.22),(1.55,y,z-.09),.075,bronze,4)
            if m.detail:
                for i in range(11):
                    m.box(-1.4+.28*i,12.19,z-3.11+i*.283,.29,.75,.075,bronze)
