"""West 23rd Street loft. Local south is the street."""
from math import sin, cos, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="155 West 23rd Street", group="building",
             at=[-73.99459837, 40.74395895], angle=-28.98,
             replace=[[0, 0, 4, 4]], frame=350, view=[0, -6, 23, 18.95, 46, 63])

X, Y = 8.865, 13.51
IVORY, BUFF, SHADOW = "efdfc3", "dac2a1", "ac9075"
IRON, SASH = metal("494343"), "352f2c"


def build(m):
    front = m.wall((-X,-Y), (X,-Y))
    back = m.wall((X,Y), (-X,Y))
    west = m.wall((-X,Y), (-X,-Y))
    east = m.wall((X,-Y), (X,Y))
    m.box(0,0,0,2*X,2*Y,46.2,brick("a87358"),top="bcb7ac",bottom=False)

    def slab(x,z,w,h,paint,projection):
        front.box(X+x,z,w,projection+.04,h,paint,(projection-.04)/2)

    def flat(x,z,w,h,paint,d):
        front.panel(X+x,z,w,h,paint,d)

    def pane(wall,s,z,w,h,arched=False):
        assert w > .25 and h > (w/2 if arched else 0)+.22
        draw = wall.arch if arched else wall.panel
        draw(s,z,w,h,SASH,.088)
        tint = ("52606a","455464","62727a")[round(5*s+3*z)%3]
        draw(s,z+.09,w-.17,h-.18,room_window(tint,*wall.pt(s,z)),.125)
        if m.detail:
            wall.panel(s,z+h*.51,w-.13,.074,IRON,.16)
            wall.box(s,z-.105,w+.19,.26,.105,BUFF,.08)

    flat(0,0,2*X,13.9,IVORY,.035)
    flat(0,13.9,2*X,20.95,brick("ceaf8e"),.035)
    flat(0,34.85,2*X,11.35,"e2caa5",.035)
    # Three storeys of iron-framed glazing between channelled end piers.
    flat(0,0,9.32,13.7,IRON,.065)
    for z,h in [(0.24,4.2),(5.28,3.92),(10.06,3.48)]:
        for i in range(6):
            x = (i-2.5)*1.52
            pane(front,X+x,z,1.49,h)
            if m.detail:
                flat(x,z+h*.78,1.43,.07,IRON,.17)
        for x in (-1.52,1.52):
            slab(x,z-.1,.14,h+.2,IRON,.24)
    for z in (4.56,9.35):
        slab(0,z,9.34,.61,IRON,.23)
        if m.detail:
            for i in range(-13,14):
                flat(i*.335,z+.13,.225,.32,metal("756457"),.263)
            slab(0,z+.49,9.43,.1,SASH,.32)
    for sign in (-1,1):
        x = sign*6.79
        for z,h in [(5.57,2.98),(10.32,2.72)]:
            pane(front,X+x,z,1.4,h)
        slab(x,0,3.08,4.65,SHADOW,.102)
        flat(x,0,2.56,4.24,SASH,.143)
        for dx in (-.56,.56):
            flat(x+dx,.21,1.02,2.95,glass("374550"),.18)
        flat(x,3.35,2.17,.69,glass("968574"),.18)
        for dx in (-1.48,1.48):
            slab(x+dx,0,.42,4.41,IVORY,.32)
            slab(x+dx,0,.58,.77,"73635a",.37)
            slab(x+dx,3.75,.53,.56,BUFF,.43)
        slab(x,4.35,3.89,.23,IVORY,.54)
        # Segmental pediments with shadowed tympana.
        for i in range(12):
            def arc(j, rise, out):
                t = pi*j/12
                return front.pt(X+x+1.91*cos(t),4.58+rise*sin(t),out)
            m.tri(front.pt(X+x,4.55,.22),arc(i,.87,.22),arc(i+1,.87,.22),BUFF)
            m.quad(arc(i,.61,.43),arc(i,.87,.43),arc(i+1,.87,.43),arc(i+1,.61,.43),IVORY)
            m.quad(arc(i,.87,.43),arc(i,.87,0),arc(i+1,.87,0),arc(i+1,.87,.43),IVORY)
        if m.detail:
            for i in range(10):
                for dx in (-1.46,1.46):
                    flat(x+dx,5.73+i*.8,1.26,.05,SHADOW,.069)

    # Six shaft floors, a transitional belt floor and the two-storey arcade.
    centers = [-6.79,-3.92,-2.46,-.73,.73,2.46,3.92,6.79]
    for level in range(9):
        z = 14.45+3.45*level
        h = [2.49]*6+[2.03,1.94,2.78]
        for j,x in enumerate(centers):
            end = j in (0,7)
            pane(front,X+x,z,1.48 if end else 1.36,h[level],level==8)
        if level<5:
            slab(0,z+2.55,9.36,.77,BUFF,.13)
            if m.detail:
                for j in range(-7,8):
                    flat(j*.609,z+2.69,.48,.47,SHADOW,.16)
                    flat(j*.609,z+2.74,.38,.36,IVORY,.19)
                slab(0,z+2.55,9.42,.11,IVORY,.21)
    for sign in (-1,1):
        for s in (5.51,8.13):
            for z,h in ((35.12,2.2),(38.6,6.46)):
                flat(sign*s,z,.74,h,SHADOW,.07)
                if m.detail:
                    flat(sign*s,z+.15,.57,h-.3,brick("c4a787"),.11)
    for z,d in [(13.68,.51),(34.35,.38),(37.86,.69)]:
        slab(0,z,17.72,.39,IVORY,d)
        if m.detail:
            slab(0,z+.32,17.71,.14,BUFF,d+.1)
            for j in range(-12,13):
                slab(.69*j,z-.24,.31,.25,BUFF,d*.77)
    slab(0,45.55,17.72,.57,IRON,.66)
    slab(0,46.12,17.73,.55,metal("38383a"),1.12)
    for x in (-8.18,-5.47,5.47,8.18):
        slab(x,44.72,.54,1.43,IRON,.84)
        if m.detail:
            slab(x,45.36,.71,.73,metal("60534a"),1.02)
    if m.detail:
        for i in range(-23,24):
            slab(i*.365,45.37,.16,.26,IRON,.49)
        slab(0,46.44,17.72,.12,"78685f",1.19)

    # The low arm of 159 abuts the rear through 7.20 m. Skip the buried row.
    for level in range(2,12):
        z = 10.31 if level==2 else 14.45+(level-3)*3.45
        for j in range(8):
            pane(back,1.55+j*2.09,z,1.28,2.19)
        if level>=4:
            for s in [2.35,5.65,10.12]:
                pane(west,s,z,1.05,1.92)
        for s in [20.55,24.54]:
            pane(east,s,z,1.13,2.04)

    # Roof and the three raised areas from the registered survey.
    for x in (-8.76,8.76):
        m.box(x,0,46.2,.21,27.02,.47,BUFF)
    m.box(0,13.4,46.2,17.52,.22,.47,BUFF)
    for x,y,w,d,h in [(7.16,-5.02,3.4,5.86,50),(-7.55,-4.96,2.62,5.58,49.2),
                      (3.84,10.45,10.04,3.36,49.1)]:
        m.box(x,y,46.2,w,d,h-46.2,brick("916757"),top="b2aba0")
        if m.detail:
            m.box(x,y,h-.19,w+.14,d+.16,.18,"716b65")
    for j in range(3):
        x = -3.75+j*3.75
        m.box(x,-.78,46.2,3.51,3.2,.5,"e3d9c6")
        m.box(x,-.78,46.7,3.15,2.84,.19,glass("425763"))
        if m.detail:
            m.box(x,-.78,46.89,.1,2.84,.07,"c4baaa")
    for x,y in [(-5.14,9.87),(-3.42,9.87),(-5.14,7.72),(-7.4,-5.1),(7,-5.1)]:
        z = 46.2 if y>0 else (49.2 if x<0 else 50)
        m.box(x,y,z,1.45,1.81,.65,"898b87")
        m.column(x,y,z+.65,.54,.13,IRON,10)
    # Closed tank base on a square bearing platform at the back.
    x,y = 6.52,10.43
    m.box(x,y,49.1,3.95,3.33,.36,IRON)
    m.column(x,y,49.46,1.91,3.78,"a48261",16)
    m.cap([(x+1.91*cos(i*pi/8),y+1.91*sin(i*pi/8)) for i in range(16)],49.46,IRON)
    m.column(x,y,53.24,2.01,.86,"a68c71",16,upper=.19)
    if m.detail:
        for z in (49.61,50.53,51.45,52.37,53.1):
            m.column(x,y,z,1.95,.084,IRON,16)
