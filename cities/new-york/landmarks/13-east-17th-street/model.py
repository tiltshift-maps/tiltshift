"""Douglass Building. Local X runs along 17th Street toward Broadway."""
from math import cos, sin, pi
from art import ashlar, brick, metal, brass, glass, room_window, window

W, F = 3.7433, -12.8293
PLACE = dict(name="Douglass Building", group="building",
             at=[-73.9911139, 40.73768373], angle=-28.90029,
             view=[0, -9, 21, 19.7, 32, 23],
             replace=[[0, 0, 2, 2]])

stone = ashlar("cfbca1")
trim, light, shade = "dac6a6", "f0dfbf", "a88c74"
iron, bronze = metal("39393b"), brass("bd904e")
wall, deck = brick("986451"), "cec8bc"
bays = (-1.94, 0, 1.94)


def build(m):
    # Full lower loft and shorter upper house. Heights follow roof returns.
    m.box(0, 0, 0, W*2, -2*F, 34.9, wall, top=deck)
    m.prism([(-W,F),(W,F),(W,-4.77),(.46,-4.77),(.46,.94),(-W,.94)],
            34.9, 38, brick("af7151"), cap=deck)
    m.prism([(-W,F),(W,F),(W,-4.77),(.46,-4.77),(.46,-7.37),(-W,-7.37)],
            38, 38.8, wall, cap=deck)
    m.prism([(-W,-7.37),(.46,-7.37),(.46,-4.77),(-1.18,-4.77),
             (-1.18,-2.8),(-W,-2.8)],38,40.8,brick("875748"),cap="aaa69c")

    def front(x,z,w,h,d,c):
        m.box(x,F-d/2,z,w,d,h,c)

    def pane(x,z,w,h,c,d=.075,y=F):
        a,b=x-w/2,x+w/2
        m.quad((a,y-d,z),(b,y-d,z),(b,y-d,z+h),(a,y-d,z+h),c)

    # Bronze shopfront and the splayed iron oriel above it.
    front(0,0,7.44,4.47,.09,iron)
    front(.87,.12,4.54,4.3,.42,"533930")
    pane(.87,.59,4.28,3.08,window("644e40"),.44)
    front(.87,3.72,4.56,.66,.46,bronze)
    x=-2.47
    front(x,.04,1.74,4.27,.14,"452c24")
    for u in (x-.39,x+.39):
        pane(u,1,.65,1.89,glass("766252"),.17)
        if m.detail:
            front(u,.19,.61,.66,.19,"664734")
            front(u,2.92,.69,.09,.21,bronze)
    pane(x,3.15,1.46,.92,glass("927760"),.17)
    for x in (-3.53,-1.49,3.39):
        front(x,.5,.22,3.97,.51,bronze)
        front(x,0,.34,.5,.56,iron)
    front(0,4.47,7.48,.36,.64,iron)
    front(0,4.83,7.48,.11,.88,bronze)
    outline=[(-3.42,F-.17),(-2.05,F-.86),(2.05,F-.86),(3.42,F-.17)]
    ring=outline+[(3.42,F),(-3.42,F)]
    m.prism(ring,4.94,9.09,iron)
    for i,((x,y),(u,v)) in enumerate(zip(outline,outline[1:])):
        def pt(t,z):
            return (x+(u-x)*t,y+(v-y)*t-.035,z)
        c=room_window("405461",(x+u)/2,(y+v)/2,5.31)
        for lo,hi in [(5.31,8.68)] if i==1 else [(5.31,7.86),(8,8.68)]:
            m.quad(pt(.055,lo),pt(.945,lo),pt(.945,hi),pt(.055,hi),c)
        if m.detail:
            for h in (5.22,8.78):
                m.beam(pt(0,h),pt(1,h),.052,bronze,6)
    for x,y in outline:
        m.column(x,y,4.95,.115,4.12,iron,8)
    front(0,9.09,7.48,.27,1,trim)
    front(0,9.36,7.48,.14,1.05,light)

    front(0,9.5,7.48,25.4,.05,stone)
    for i,z in enumerate((10.04,14.02,18,21.98,26.25,31.08,35.39)):
        arched = i==4
        h=2.19 if arched or i==6 else 2.69
        for j,x in enumerate(bays):
            c=room_window(("485967","53636a","354955")[(j+i)%3],x,F,z)
            front(x,z-.08,1.77,h+.2,.104,"69574b")
            pane(x,z,1.54,h,c,.134)
            front(x,z-.25,1.88,.19,.34,light)
            if m.detail:
                front(x,z+h*.48,1.56,.076,.18,iron)
                for sign in (-1,1):
                    front(x+sign*.855,z-.04,.11,h+.08,.21,trim)
            if arched:
                def arc(k,r):
                    a=k*pi/10
                    return x+r*cos(a),F-.16,z+h+.48*r*sin(a)
                for k in range(10):
                    m.tri((x,F-.16,z+h),arc(k,.77),arc(k+1,.77),c)
                    m.quad(arc(k,.77),arc(k,.95),arc(k+1,.95),arc(k+1,.77),light)
            if i in (4,5):
                front(x,z+h+(.29 if arched else .02),.41,.47,.39,light)
            if i==6:
                front(x,37.61,1.88,.21,.32,trim)
                for s in (-1,1):
                    front(x+s*.89,z-.06,.18,2.28,.29,trim)
        if i<4:
            front(0,z+h+.13,5.83,.18,.24,trim)
            for x in (-.97,.97):
                front(x,z-.04,.24,h,.25,trim)
                front(x,z+h-.34,.34,.4,.42,light)
                if m.detail:
                    front(x,z+h-.62,.27,.28,.34,shade)
                    front(x,z+h+.06,.45,.12,.47,trim)
    for x in (-3.3,3.3):
        front(x,9.5,.85,.69,.54,light)
        front(x,10.19,.69,14.17,.36,trim)
        front(x,24.36,.83,.67,.6,light)
        front(x,25.96,.62,2.79,.27,trim)
        front(x,28.75,.71,1.04,.75,trim)
        if m.detail:
            for s in (-1,1):
                front(x+.25*s,10.21,.083,14.14,.42,light)
                for z in (24.78,29.48):
                    m.beam((x+s*.22,F-.55,z),(x+s*.22,F-.85,z),.17,light,10)
            front(x,29,.57,.31,.86,shade)
    for z,h,d,c in [(25.03,.43,.48,trim),(25.46,.22,.62,light),(25.68,.16,.38,shade),
                    (29.25,.22,.39,shade),(29.79,.31,.94,trim),(30.1,.21,1.1,light),
                    (34.33,.25,.39,trim),(34.58,.32,.6,light),(38,.23,.32,trim),
                    (38.65,.15,.29,light)]:
        front(0,z,7.48,h,d,c)
    if m.detail:
        for k in range(-8,9):
            front(k*.34,29.47,.17,.32,.67,light)
        for z,r,d in [(25.48,.56,.69),(25.48,.4,.74),(25.48,.31,.8)]:
            m.beam((0,F-.47,z),(0,F-d,z),r,shade if r==.4 else light,12)
    for i in range(21):
        m.box(-3.5+.35*i,F-.89,30.31,.068,.08,.73,iron)
    m.box(0,F-.89,31.04,7.14,.12,.09,iron)

    for z in (1.2,5.75,10,14,18,22,26,30.3):
        for x in bays:
            pane(x,z,1.39,2.45,room_window("48575c",x,-F,z),-.041,-F)
            if m.detail:
                m.box(x,-F+.08,z-.13,1.62,.16,.13,shade)
                m.box(x,-F+.05,z+1.17,1.42,.1,.08,iron)
    roof(m)


def roof(m):
    # Pale deck, gabled rooflight, condensers and tank on the front roof.
    for x in (-3.64,3.64):
        m.box(x,6.89,34.9,.2,11.87,.42,wall,top=trim)
    m.box(0,12.71,34.9,7.07,.23,.42,wall,top=trim)
    m.box(.1,5.16,34.9,4.28,5.88,.28,"696564")
    for s in (-1,1):
        x=.1+2.07*s
        m.quad((x,2.3,35.18),(x,8,35.18),(.1,8,36.04),(.1,2.3,36.04),glass("889598"))
        m.tri((x,2.3,35.18),(.1,2.3,36.04),(.1,2.3,35.18),iron)
        m.tri((x,8,35.18),(.1,8,36.04),(.1,8,35.18),iron)
        for i in range(0,13,1 if m.detail else 3):
            y=2.3+i*.475
            m.beam((x,y,35.18),(.1,y,36.04),.061,trim,4)
    for i in range(5):
        x=-2.65+i*1.3
        for y in (10,11.59) if i<3 else (11.59,):
            m.box(x,y,34.9,1.05,1.2,.85,metal("807976"),top="b2aca2")
            if m.detail:
                m.column(x,y,35.75,.37,.07,iron,10)
    x,y=1.49,-9.59
    m.box(x,y,38.8,3.08,3.08,.42,iron)
    n=20 if m.detail else 12
    base=39.22
    for z in (39.31,40.45,41.65):
        m.column(x,y,base,1.49,z-base,"987052",n,cap=False)
        m.column(x,y,z,1.525,.082,iron,n)
        base=z+.082
    m.column(x,y,base,1.49,41.83-base,"987052",n,cap=False)
    m.column(x,y,41.83,1.57,.69,metal("775243"),n,upper=.09)
    m.box(-2.6,-9.25,38.8,1.29,2.37,1.21,"867f77",top="bbb6a9")
