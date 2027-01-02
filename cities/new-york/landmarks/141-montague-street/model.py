"""Montague faces local south. The rear shop wing steps in on the west."""
from math import pi, sin, cos
from art import brick, ashlar, metal, room_window, glass

L, R, F, B = -3.2175, 3.0482, -12.21, 5.0875
W, N = -2.6267, 12.724
PLACE = dict(name="141 Montague Street", group="building",
             at=[-73.99364089, 40.69484653], angle=-19.60977,
             view=[-.08, -12.1, 9.65, 20.83, 47, 13],
             replace=[[0, 0, 2, 2]])

iron = metal("343338")
zinc = metal("858481")
stone = "b38369"
lip = "d0a68a"
roof = "625e60"
wall = brick("956755")


def upper(m, f, x, arch):
    z, h = (13.04, 1.18) if arch else (9.88, 2.02)
    pane = room_window("77909a", *f.pt(x, z+(.8 if arch else 1.0)))
    f.panel(x, z, 1.26, h, iron)
    f.panel(x, z+.07, 1.09, h-.07 if arch else h-.15, pane, .069)
    f.box(x, z-.16, 1.63, .26, .16, stone, .086)
    f.panel(x, z+.84, 1.11, .06, iron, .105)
    if arch:
        # Raised semicircular hood over a continuous curved sash.
        n = 16 if m.detail else 8
        def arc(i, radius, out):
            a = pi*i/n
            return f.pt(x+radius*cos(a), z+h+radius*sin(a), out)
        for i in range(n):
            j = i+1
            m.tri(f.pt(x, z+h, .069), arc(i,.545,.069), arc(j,.545,.069), pane)
            for lo, hi, d, paint in ((.545,.63,.069,iron),(.63,.875,.124,stone)):
                m.quad(arc(i,lo,d), arc(i,hi,d), arc(j,hi,d), arc(j,lo,d), paint)
            for radius, start in ((.875,0),(.63,.069)):
                m.quad(arc(i,radius,start), arc(i,radius,.124),
                       arc(j,radius,.124), arc(j,radius,start), stone)
        for side in (-1,1):
            f.box(x+side*.7525, z+h-.17, .245, .16, .17, stone, .044)
    else:
        f.box(x, z+h, 1.66, .18, .24, stone, .045)
    if m.detail:
        f.panel(x, z-.045, 1.59, .04, lip, .23)
        if not arch:
            for offset in (-.2,.2):
                f.panel(x+offset,z+.07,.026,h-.15,"52606a",.089)
            for dz in (.43,1.23,1.62):
                f.panel(x,z+dz,1.09,.026,"52606a",.09)


def shops(m, f):
    # Recessed left entry, broad market window and two stacked shopfronts.
    f.panel(3.13, 0, 5.74, 8.72, iron, .04)
    for z, height, count, tint in ((.13,2.43,4,"445863"),(3.04,2.63,3,"4a6571"),
                                   (6.23,2.36,4,"77919b")):
        pitch = 5.48/count
        for i in range(count):
            x = .39+pitch*(i+.5)
            paint = room_window(tint,*f.pt(x,z+(.7 if z<1 else .4)))
            if z < 1 and i == 0:
                f.panel(x,z,pitch-.08,height,"743d35",.085)
                f.panel(x,z+.59,.82,1.57,glass("293842"),.13)
            else:
                f.panel(x,z,pitch-.08,height,paint,.085)
            if m.detail:
                cross = .77 if z > 6 else height-.61
                f.box(x,z+cross,pitch-.075,.084,.059,iron,.115)
                if z > 6:
                    f.panel(x,z+1.58,pitch-.08,.045,zinc,.114)
                if z < 1 and i < 2:
                    f.box(x+.42,1,.046,.14,.39,"b29a72",.137)
        for i in range(count+1):
            f.box(.39+i*pitch,z,.076,.17,height,iron,.095)
    for z, h in ((2.61,.4),(5.7,.51),(8.61,.13)):
        f.box(3.13,z,5.78,.24,h,metal("40404a"),.105)
        if m.detail:
            f.box(3.13,z+h-.08,5.82,.18,.056,zinc,.18)
    # Burgundy ridged canopy with a triangular street end and two feet.
    cloth = "80283d"
    for x in (.29,5.97):
        f.box(x,0,.074,.074,2.37,iron,1.98)
    a,b,c = (.15,2.54),(3.13,3.02),(6.11,2.54)
    for left,right in ((a,b),(b,c)):
        m.quad(f.pt(*left,.17),f.pt(*left,1.98),f.pt(*right,1.98),f.pt(*right,.17),cloth)
    m.tri(f.pt(*a,1.98),f.pt(*c,1.98),f.pt(*b,1.98),cloth)
    for x in (.15,6.11):
        f.box(x,2.31,.06,1.8,.23,cloth,1.05)
    f.box(3.13,2.31,6.02,.08,.23,cloth,1.99)
    if m.detail:
        f.box(3.13,2.32,5.98,.045,.035,"d5ae89",2.039)
        for x,z in ((1.07,7.12),(3.82,7.12),(5.19,7.12),(1.6,9.9)):
            f.box(x,z,.61,.41,.37,"c9c4b7",.21)
            for j in range(4):
                f.panel(x,z+.063+j*.071,.49,.038,"565b5e",.43)


def build(m):
    main = [(L,F),(R,F),(R,B),(L,B)]
    f = m.wall(main[0],main[1])
    m.cap(main,17.38,roof)
    for i in range(4):
        a,b = main[i],main[(i+1)%4]
        m.quad((*a,0),(*b,0),(*b,17.38),(*a,17.38),ashlar("bf9076") if i==0 else wall)
    m.prism([(W,B),(R,B),(R,N),(W,N)],0,6.2,wall,"898684")
    # Slim party-wall returns to the displaced survey surface of 143.
    # Stop at its roof break, then follow the lower wing only.
    m.prism([(R,F+.06),(3.481,F+.06),(3.493,.94),(3.446,4.24),(R,4.24)],
            0,17.34,stone,"827978")
    m.prism([(R,4.24),(3.446,4.24),(3.447,11.87),(3.455,N),(R,N)],
            0,4.58,wall,"827978")
    shops(m,f)
    for x in (1.59,4.61):
        upper(m,f,x,False)
        upper(m,f,x,True)
    f.box(3.13,15.79,6.26,.17,1.56,"b48871",.012)
    f.box(3.13,17.35,6.26,.36,.11,zinc,.013)
    if m.detail:
        f.box(3.13,15.77,6.25,.11,.065,stone,.069)
    # Narrow masonry coping and service fittings on the dark roof.
    for x in (L+.09,R-.09):
        m.box(x,-3.53,17.38,.18,17.21,.22,"947567",top=zinc,bottom=False)
    for x,y,w,d,h in ((1.9,-4.1,1.1,1.55,.85),(-1.93,-5.5,.95,1.25,.54),
                      (.32,-1.53,1.22,1.68,.44)):
        m.box(x,y,17.38,w,d,h,zinc,top="a09d96",bottom=False)
        if m.detail:
            m.column(x,y,17.38+h,.37,.07,iron,12)
            m.column(x,y,17.45+h,.12,.04,zinc,8)
    m.box(2.58,-7.4,17.38,.61,1.05,1.17,wall,top="c7b6a3",bottom=False)
    if m.detail:
        for y in (-7.63,-7.17):
            m.column(2.58,y,18.55,.17,.22,"8a5442",10,cap=iron)
    else:
        m.box(2.58,-7.4,18.55,.33,.8,.22,"8a5442",bottom=False)
    for y,z,width in ((B,17.38,6.26),(N,6.2,5.67)):
        rear = m.wall((R,y),(R-width,y))
        rear.box(width/2,z-.02,width,.19,.2,"897870",-.095)
        for sill in ([6.9,10.18,13.36] if y==B else [.94,3.81]):
            for i in range(3):
                x = width*(i+.5)/3
                rear.panel(x,sill,1.06,1.76,iron)
                rear.panel(x,sill+.08,.91,1.58,room_window("617988",*rear.pt(x,sill)),.07)
                if m.detail:
                    rear.box(x,sill-.11,1.23,.23,.11,"bd9b80",.067)
                    rear.panel(x,sill+.87,.93,.06,iron,.105)
