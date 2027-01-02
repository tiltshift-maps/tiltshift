"""18 East 17th Street. Local +Y faces the street, +X toward Broadway."""
from math import pi, sin, cos
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="18 East 17th Street", at=[-73.9913149, 40.73731164],
             angle=-28.905, group="building", replace=[[0, 0, 2, 2]],
             view=[0, 11.6, 18, 19.51, 32, -130], detail=55)

F = 12.607
W = 7.568
stone = ashlar("dfd1b9")
light = "f3e8d2"
shadow = "a89880"
iron = metal("413d39")
sash = metal("60574d")
slate = metal("55595a")


def build(m):
    box = m.box
    # A continuous back wall and two skins of different masonry at the street.
    box(0, -.15, 0, W, 2*F-.30, 34.9, brick("a88876"), top=False)
    box(0, F-.15, 0, W, .30, 10.12, stone, top=False)
    box(0, F-.15, 10.12, W, .30, 24.78, brick("e2d9c6"), top=False)
    m.cap([(-W/2,-F),(W/2,-F),(W/2,F),(-W/2,F)],34.9,"d9d8cc")

    def relief(x,z,w,h,d,t,base=0):
        assert min(w,h,d)>0
        box(x,F+base+d/2,z,w,d,h,t)

    def pane(x,z,w,h,t,depth,back=False):
        assert min(w,h,depth)>0
        y = (-1 if back else 1)*(F+depth)
        box(x,y/2 + (-F if back else F)/2,z,w,depth,h,t,bottom=False)

    def window(x,z,w,h,index,back=False):
        assert w>.22 and h>.28
        color = ("435764","526570","394953","65757a")[index%4]
        paint = room_window(color,x,-F if back else F,z)
        pane(x,z,w,h,iron,.025,back)
        pane(x,z+.10,w-.16,h-.20,paint,.046,back)
        if m.detail:
            pane(x,z+h*.45,w-.06,.07,sash,.069,back)

    # Shop with west entry and a separate double door at the east jamb.
    relief(0,0,7.36,5.03,.085,iron)
    for x,w in [(-2.75,1.44),(-.15,3.52),(2.57,1.68)]:
        pane(x,.16,w,3.54,glass("344551"),.11)
        pane(x,3.79,w,.44,glass("526570"),.11)
        relief(x,.04,w,.12,.16,sash)
        if x != -.15:
            relief(x,.16,.072,3.54,.085,iron,.085)
            if m.detail:
                for dx in (-.125,.125):
                    relief(x+dx,1.02,.046,.62,.108,"c7ac73",.085)
        elif m.detail:
            for dx in (-1.1,1.1):
                relief(x+dx,.16,.05,3.54,.075,sash,.085)
    relief(0,4.28,7.29,.69,.25,metal("453b35"))
    relief(-.83,3.78,5.24,.15,.56,slate)
    relief(0,5.03,7.51,.66,.20,stone)
    relief(0,5.69,7.55,.18,.36,light)
    if m.detail:
        for i in range(31):
            relief((i-15)*.23,5.52,.13,.17,.12,light,.20)
        for i in range(5):
            x=(i-2)*1.46
            relief(x,5.15,1.21,.25,.04,shadow,.20)
            relief(x,5.19,1.11,.17,.04,stone,.24)
    for s in (-1,1):
        relief(3.36*s,5.87,.78,4.03,.16,stone)
        if m.detail:
            m.ellipsoid(3.36*s,F+.17,9.22,.29,.18,.48,light,10,6)
            relief(3.36*s,9.68,.82,.15,.27,light)
    for i,(x,w) in enumerate([(-2.13,1.62),(0,2.62),(2.13,1.62)]):
        window(x,5.91,w,3.93,i)
        relief(x,8.85,w,.13,.115,iron)
    relief(0,9.90,7.54,.22,.27,light)

    # Segmental stone pediments on the fifth and eighth floors.
    def crown(z,rise):
        n = 16 if m.detail else 8
        for i in range(n):
            a,b = pi*i/n,pi*(i+1)/n
            def pt(u):
                return (1.40*cos(u),F+.22,z+rise*sin(u))
            m.tri((0,F+.22,z),pt(b),pt(a),stone)
            m.beam(pt(a),pt(b),.094,light,6)
        relief(0,z-.13,3.02,.16,.35,light)
        if m.detail:
            m.ellipsoid(0,F+.225,z+.19,.24,.14,.18,shadow,10,5)

    for level,z in enumerate([10.12,14.38,18.94,23.01,26.91,30.81],3):
        h = 3.24 if level<=4 else (2.51 if level==5 else 2.79)
        sill = z+(.76 if level==5 else .36)
        for i,x in enumerate([-2.47,-.667,.667,2.47]):
            window(x,sill,1.28,h,i+level)
            if level<=4:
                relief(x,sill+2.36,1.28,.16 if level==3 else .09,.13,
                       stone if level==3 else sash)
        for x,w in [(-3.45,.60),(-1.58,.42),(1.58,.42),(3.45,.60)]:
            relief(x,z,w,3.79,.087,stone)
            if m.detail:
                for j in range(8):
                    relief(x,z+.08+j*.46,w+.035,.402,.064,brick("eee4cc"),.087)
        for x,w in [(-2.47,1.46),(0,2.84),(2.47,1.46)]:
            relief(x,sill-.14,w,.14,.234,light)
            head = sill+h
            relief(x,head,w,.15,.216,stone)
            if level==5 and x:
                relief(x,head-.09,.285,.375,.28,light)
            if m.detail:
                relief(x,head+.15,w+.10,.078,.29,light)
                if level in (3,8):
                    for sign in (-1,1):
                        relief(x+sign*(w/2-.08),head-.29,.14,.29,.184,stone)
        if level in (5,8):
            crown(sill+h+.21,.48 if level==5 else .41)
    relief(0,18.24,7.52,.29,.26,shadow)
    relief(0,18.53,7.54,.25,.55,light)
    relief(0,18.78,7.50,.67,.19,stone)
    relief(0,19.45,7.52,.12,.32,light)
    if m.detail:
        for i in range(13):
            relief((i-6)*.57,18.02,.21,.50,.407,stone)
        for i in range(21):
            relief((i-10)*.335,18.87,.17,.46,.038,shadow,.19)
    relief(0,34.68,7.54,.22,.15,stone)

    # Narrow court elevation. Window divisions and lintels are estimates.
    for i,z in enumerate([.8,6.3,10.7,14.9,19.6,23.6,27.5,31.4]):
        for j,x in enumerate([-2.51,-.84,.84,2.51]):
            window(x,z,1.11,2.41,i+j,True)
            if m.detail:
                box(x,-F-.09,z-.14,1.36,.18,.14,stone)
                box(x,-F-.06,z+2.41,1.31,.12,.19,brick("825e4e"))

    # Low coping, a run of roof lights, rear plant and tank on a solid curb.
    for s in (-1,1):
        box(s*3.68,0,34.9,.208,2*F,.43,"b5aa98")
        box(0,s*(F-.10),34.9,7.152,.20,.43,"b5aa98")
    box(-.60,-2.2,34.9,1.55,6.12,.32,slate)
    for i in range(5):
        box(-.60,-4.6+i*1.2,35.22,1.35,1.08,.15,glass("879594"))
    box(0,8.58,34.9,6.8,.48,.23,slate)
    for x,y in [(-2.35,5.4),(-1.83,-9.7),(1,-10.4)]:
        box(x,y,34.9,1.34,1.91,.75,"98968b")
        if m.detail:
            m.column(x,y,35.65,.49,.08,iron,12)
            m.column(x,y,35.73,.18,.06,"afaea1",8)
    x,y=1.85,.6
    n=16 if m.detail else 10
    box(x,y,34.9,3.16,3.16,1.12,brick("997866"))
    m.column(x,y,36.02,1.48,3.1,"a67a52",n,cap=False)
    m.column(x,y,39.12,1.48,.64,"c89f73",n,.105)
    if m.detail:
        for i in range(6):
            m.column(x,y,36.16+i*.55,1.51,.054,iron,n)
