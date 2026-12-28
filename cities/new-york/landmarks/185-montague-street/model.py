from art import ashlar, brick, glass, metal, room_window

# Street runs east-southeast. Dimensions below are in the rotated footprint frame.
PLACE = dict(name="National Title Guaranty Company Building", group="building",
             at=[-73.99181654,40.69434555], angle=-19.724,
             view=[-.24,-7,34,19.32,38,62], frame=320, replace=[[0,0,2,2]],
             buildingCut=[[(7.12,4.7),(7.321,4.7),(7.32,12.227),(7.12,12.227)],
                          [-7.774,-7.13,.05,9.98],[-7.776,8.33,.05,7.74]])

buff = brick("cbb599")
light = brick("dfcdb2")
stone = ashlar("e2d7c5")
shadow = "876e58"
trim = metal("393233")
roof = "88827c"
C = -.24
F = -12.15
L,R = -7.80,7.32


def build(m):
    # Successive horizontal sections through the eight registered roof planes.
    def shaft(back):
        return [(L,F),(R,F),(R,back),(L,back),(L,4.442),
                (-5.833,4.442),(-5.833,-2.13),(L,-2.13)]
    for bottom,top,back in [(0,22.9,12.23),(22.9,40.9,10.83),(40.9,45.4,9.33)]:
        m.prism(shaft(back),bottom,top,buff,roof)
    m.prism([(L,F),(R,F),(R,4.84),(-4.91,4.84),(-4.91,-1.61),
             (-5.833,-1.61),(-5.833,-2.13),(L,-2.13)],45.4,49.8,buff,roof)
    m.prism([(-3.76,-11.36),(4.67,-11.36),(4.67,-7.33),(R,-7.33),
             (R,2.38),(2.29,2.38),(2.29,-4.28),(-3.76,-4.28)],49.8,52.8,buff,roof)
    m.box(5.925,-2.6,52.8,2.79,4.1,2.8,buff,top=roof,bottom=False)
    m.box(.06,-7.54,52.8,7.64,6.52,6.2,buff,top=roof,bottom=False)
    m.box(-.61,-6.84,59,6.30,5.12,1.6,light,top="b6afa1",bottom=False)

    front=m.wall((C,F),(C+1,F))
    def pane(w,s,z,width=1.12,h=2.03,rich=False,divided=False):
        tint=room_window("445865",*w.pt(s,z))
        if m.detail:
            w.panel(s,z-.09,width+.16,h+.18,trim,.04)
            w.panel(s,z+h*.5-.046,width,.092,trim,.123)
            if rich:
                w.panel(s,z-.11,width+.21,.11,shadow,.105)
            if divided:
                for dx in (-.18,.18):
                    w.panel(s+dx,z,.055,h,trim,.133)
        w.panel(s,z,width,h,tint,.083)

    # Stack-bond center strips flanked by darker brick relief.
    def tablet(w,s,z,h):
        w.panel(s,z,1.22,h,shadow,.05)
        w.panel(s,z,.43,h,light,.10)
        if m.detail:
            for k in range(4):
                w.panel(s,z+k*h/4,1.17,.13,buff,.08)
            for dx in (-.45,.45):
                w.panel(s+dx,z,.08,h,buff,.095)

    pitch=1.87
    for j in range(-3,4):
        x=j*pitch
        for i in range(11):
            z=9.24+3.62*i
            pane(front,x,z,rich=True,divided=i==10)
            tablet(front,x,z+2.15,1.34 if i<10 else 1.98)
        bottom=0 if j in (-3,1) else (6.68 if j<1 else 5.3)
        front.panel(x,bottom,1.19,9.04-bottom,"706458",.11)
        # Abstract openwork, omitting the sculptural subjects.
        for dx in (-.49,0,.49):
            front.panel(x+dx,bottom,.15,9.04-bottom,stone,.18)
        if m.detail:
            for k in range(int((9.05-bottom)/.54)):
                z=bottom+k*.54
                for sign in (-1,1):
                    a,b=x+sign*.06,x+sign*.48
                    m.quad(front.pt(a,z,.195),front.pt(b,z+.23,.195),
                           front.pt(b,z+.39,.195),front.pt(a,z+.16,.195),stone)
        front.box(x,8.87,.95,.32,.23,stone,.2)
        front.box(x,9.1,.48,.24,.18,stone,.2)

    for j in range(-4,4):
        x=(j+.5)*pitch
        start=6.65 if j in (-3,-2) else (5.3 if j==2 else 0)
        front.box(x,start,.71,.42,10.2-start,stone,.245)
        front.box(x,10.2,.68,.36,1.94,stone,.19)
        front.box(x,12.14,.68,.26,37.75,light,.14)
        if m.detail:
            for z in (8.7,10.14,12):
                front.box(x,z,.52,.28,.29,stone,.37)
    for sign in (-1,1):
        front.box(sign*7.24,0,.62,.23,8,stone,.13)
        front.panel(sign*7.24,.3,.36,5,"998b7b",.26)
        front.box(sign*7.05,8,.94,.22,38.9,buff,.12)

    # Broad retail transom and narrow, double-framed office portal.
    for x,width,h in [(-pitch,4.85,6.68),(2.5*pitch,3.08,5.3)]:
        front.panel(x,0,width,h,trim,.13)
        front.panel(x,0,width-.52,h-.46,glass("293944"),.17)
        for dx in (-.76,0,.76):
            front.panel(x+dx,0,.095,2.78,metal("aa9581"),.21)
        front.panel(x,2.76,width-.52,.14,trim,.215)
    front.box(-pitch,2.91,4.93,1.1,.73,"963a32",.58)
    for width,h,t,out in [(3.66,5.3,stone,.32),(2.54,4.42,"eee7d9",.27)]:
        for sign in (-1,1):
            front.box(2.5*pitch+sign*(width-.24)/2,0,.24,.18,h,t,out)
        front.box(2.5*pitch,h-.30,width-.48,.18,.30,t,out)

    # Narrow stepped lantern above the seven-bay parapet.
    for y,z in [(-11.36,49.8),(-10.8,52.8)]:
        w=m.wall((C,y),(C+1,y))
        for j in (-1,0,1):
            pane(w,j*pitch,z+.22,1.1,1.85,True,True)
            tablet(w,j*pitch,z+2.2,.78 if z<51 else 3.77)
        for j in (-1.5,-.5,.5,1.5):
            w.box(j*pitch,z,.79,.53,3 if z<51 else 7.46,light,.27)
        for sign in (-1,1):
            w.box(sign*3.35,z,.34,.29,2.94 if z<51 else 5.55,buff,.16)

    west=m.wall((L,0),(L,-1))
    court=m.wall((-5.833,0),(-5.833,-1))
    for i in range(4,11):
        z=9.24+3.62*i
        if i<10:
            pane(court,-1.1,z,1.27,divided=True)
            for s in (-5.87,-7.88,-9.86):
                if s< -9 and i>=9: continue
                pane(west,s,z)
                tablet(west,s,z+2.16,1.32)
            pane(m.wall((L,4.442),(L+1,4.442)),1,z,.93,divided=True)
        if i>=4:
            for s in (3.38,5.46,7.54,9.62):
                pane(west,s,z)
                tablet(west,s,z+2.16,1.36)
    for s in (2.34,4.42,6.5,8.58,10.66,-4.85,-6.88,-8.89):
        west.box(s,23.82,.58,.23,26.11 if s>0 else 21.63,light,.12)

    # Stepped north wall and exposed faces above the court.
    for i in range(11):
        z=9.24+3.62*i
        y=12.23 if i<4 else 10.83 if i<9 else 9.33 if i==9 else 4.84
        back=m.wall((C,y),(C-1,y))
        for x in (-5.74,-3.77,-.99,.99,3.77,5.74):
            if i!=10 or x<4:
                pane(back,x,z,1.16)
    for i in range(2):
        for x in (-2.5,-.62,1.26):
            pane(m.wall((0,-4.28),(-1,-4.28)),-x,53.12+2.85*i,1,1.62,divided=True)
        for side,x in [(-1,-3.76),(1,3.88)]:
            w=m.wall((x,0),(x,side))
            for y in (-9.42,-7.61,-5.8):
                pane(w,y*side,53.12+2.85*i,.94,1.62,divided=True)
    # Carry the fluted corner piers around the short tower returns.
    for side,x in [(-1,-3.76),(1,3.88)]:
        w=m.wall((x,0),(x,side))
        for y in (-10.33,-8.52,-6.71,-4.9):
            w.box(y*side,52.8,.57,.22,6.55,light,.12)
        for y in (-9.42,-7.61,-5.8):
            for z in (54.89,57.74):
                tablet(w,y*side,z,1.04)
    for x in (-2.53,-.66,1.21):
        m.box(x,-4.24,52.8,.48,.22,6.55,light)
    for side,x in [(-1,-3.76),(1,4.67)]:
        pane(m.wall((x,0),(x,side)),-9.6*side,50.1)
    for y,z in [(12.23,22.9),(10.83,40.9),(9.33,45.4),(4.84,49.8)]:
        inner={12.23:10.83,10.83:9.33,9.33:4.84,4.84:2.26}[y]
        m.box(3.02,(y+inner)/2+.16,z+.39,.39,y-inner+.39,.39,metal("746859"))
        m.box(1.25 if z>46 else C,y-.1,z,12.1 if z>46 else 15.1,.2,.36,buff)
    for y,start,end in [(12.23,0,22.9),(10.83,22.9,40.9),(9.33,40.9,45.4),(4.84,45.4,49.8)]:
        m.column(3.02,y+.18,start,.19,end-start+.44,metal("746859"),8)
    if m.detail:
        for x in (5.28,6.57):
            m.box(x,-2.4,55.6,.87,2.68,.46,metal("696565"))
            for y in (-3.13,-1.7):
                m.column(x,y,56.06,.32,.1,trim,8)
