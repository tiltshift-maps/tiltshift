"""West Broadway store and three lofts. Local +y runs into the block."""
from math import cos, sin, pi
from art import brick, glass, metal, window

PLAN = [(-3.674, -7.103), (3.670, -7.103), (3.673, 7.102), (-3.670, 7.102)]
PLACE = dict(name="138 West Broadway", group="building",
             at=[-74.00831756, 40.71703325], angle=59.06982,
             view=[0, -6.6, 9.2, 20.96, 61, -55],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(2.94, -7.102), (3.669, -7.102),
                           (3.672, 7.101), (2.94, 7.101)]])


def build(m):
    iron, porcelain, shade = "e8e4d9", "fff9ed", "bdbab3"
    black, steel = metal("29292c"), metal("48464a")
    mid = 3.672
    m.prism(PLAN, 0, 17.29, brick("876258"), cap="524f52")
    front = m.wall(*PLAN[:2])
    # Outward relief is measured from the survey street plane.
    def band(x, z, w, h, color, depth):
        front.box(mid+x, z, w, depth, h, color, depth/2)

    def face(x, z, w, h, color, out):
        front.panel(mid+x, z, w, h, color, out)

    band(0, 0, 7.34, 4.85, black, .055)
    band(0, 4.85, 7.34, 12.44, iron, .06)
    # Separate residential door and sidelight, shop display, paired entry doors.
    for x, w in [(-2.34, 2.04), (0, 2.02), (2.34, 2.04)]:
        face(x, 3.15, w, .89, glass("526067"), .085)
        if m.detail:
            face(x, 4.31, w, .39, steel, .145)
            face(x, 4.345, w-.08, .32, black, .16)
    band(0, 4.2, 7.34, .57, black, .13)
    for z in (3.02, 4.1, 4.77):
        band(0, z, 7.34, .1, steel, .22)
    for x in (-3.51, -1.17, 1.17, 3.51):
        band(x, .06, .28, 4.06, black, .28)
        if m.detail:
            for z, h in [(.26, 1.68), (2.34, 1.50)]:
                face(x, z, .2, h, steel, .3)
                face(x, z+.04, .145, h-.08, black, .32)
            for z in (.09, 2, 2.21, 3.91):
                band(x, z, .32, .085, steel, .34)
    for x,w in [(-1.69,.60),(0,2.03)]:
        face(x, .55, w, 2.44, glass("516169"), .09)
        if m.detail:
            band(x,.47,w,.075,steel,.17)
            face(x,.60,w*.88,.37,"b9bcb1",.11)
            for i in range(3 if x else 7):
                dx = (i - (1 if x else 3)) * (.13 if x else .22)
                face(x+dx,.97,.09,.16+.055*(i%3),("b99874","c3d9d4","879892")[i%3],.12)
    for x,w in [(-2.74,1.03),(1.87,.77),(2.8,.77)]:
        face(x,.28,w,1.93,glass("354851"),.105)
        if m.detail:
            band(x + (.31 if x < 2 else -.31), .91, .047, .52, "be9966", .155)
    face(2.34,2.37,1.86,.59,glass("594853"),.09)
    face(-2.74,2.37,1.03,.59,glass("435057"),.09)
    band(0,0,7.34,.08,steel,.39)

    # A stepped iron reveal around each two-over-two sash.
    for row,(sill,h) in enumerate(((5.21,3.07),(9.29,2.86),(13.14,2.62))):
        head = sill+h
        for bay,x in enumerate((-2.32,0,2.32)):
            occupied = (row,bay) in ((0,1), (2,0))
            pane = (window if occupied else glass)(("445864","526774","405564")[row])
            face(x,sill-.06,1.91,h+.18,shade,.08)
            face(x,sill,1.72,h,"605d59",.102)
            face(x,sill+.065,1.60,h-.13,pane,.125)
            face(x,sill+h*.49,1.66,.085,iron,.16)
            face(x,sill,.052,h,iron,.16)
            band(x,sill-.15,2.06,.13,porcelain,.29)
            band(x,head+.06,2.02,.14,porcelain,.24)
            if m.detail:
                for side in (-1,1):
                    band(x+side*.907,sill,.095,h,porcelain,.18)
                    # Short diagonal shoulders lead into the flat lintel.
                    m.tri(front.pt(mid+x+side*.80,head-.23,.17),
                          front.pt(mid+x+side*.80,head,.17),
                          front.pt(mid+x+side*.62,head,.17),iron)
                for j in range(3):
                    band(x,head-.08+j*.11,.23+.052*j,.11,iron,.31+j*.03)
        for x in (-3.48,-1.16,1.16,3.48):
            band(x,sill-.03,.29,h+.23,iron,.19)
            band(x,head-.24,.37,.11,porcelain,.27)
            if m.detail:
                face(x,sill+.12,.12,h-.52,shade,.212)
                band(x,sill-.08,.36,.17,porcelain,.24)
        for z,t,d,col in [(head+.29,.10,.24,shade),(head+.39,.135,.33,porcelain)]:
            band(0,z,7.34,t,col,d)

    # Segmental crown raised over the centre of the frieze.
    band(0,16.30,7.34,.86,iron,.22)
    band(0,16.98,7.34,.12,shade,.39)
    band(0,17.10,7.34,.19,porcelain,.52)
    if m.detail:
        for i in range(-11,12):
            band(i*.303,16.77,.15,.21,porcelain,.335)
    for x in (-3.44,-1.49,1.49,3.44):
        band(x,16.36,.32,.80,porcelain,.42)
        band(x,17.16,.40,.24,iron,.54)
    n = 20 if m.detail else 10
    for i in range(n):
        def arc(j,r,out):
            a = pi*j/n
            return front.pt(mid+1.49*r*cos(a),17.28+.77*r*sin(a),out)
        m.quad(arc(i,1,.58),arc(i+1,1,.58),arc(i+1,.79,.58),arc(i,.79,.58),porcelain)
        m.quad(arc(i,1,.58),arc(i+1,1,.58),arc(i+1,1,0),arc(i,1,0),iron)
        m.quad(arc(i,.79,.29),arc(i+1,.79,.29),arc(i+1,.79,.58),arc(i,.79,.58),shade)
        m.tri(front.pt(mid,17.28,.29),arc(i,.79,.29),arc(i+1,.79,.29),iron)
        m.tri(front.pt(mid,17.28,0),arc(i+1,1,0),arc(i,1,0),shade)

    # Low deck, dark rear strip and a pale dogleg roof enclosure.
    for x in (-3.57,3.57):
        m.box(x,0,17.29,.19,14.2,.33,shade)
    m.box(0,6.99,17.29,6.95,.21,.33,shade)
    m.box(0,-3.66,17.29,6.9,6.81,.09,"936e5d")
    if m.detail:
        for i in range(16):
            m.box(0,-6.83+i*.41,17.38,6.85,.028,.02,"715348")
    hood = [(-1.21,-2.4),(.92,-2.4),(.92,.36),(-.23,.36),(-.23,2.15),(-1.21,2.15)]
    m.prism(hood,17.29,18.84,"a29b8e",cap="e3dfd3")
    m.box(-.15,-1.08,18.84,1.26,1.48,.12,steel)
    m.box(-.15,-1.08,18.96,1.07,1.29,.06,glass("80969e"))
    for x in (-2.4,0,2.4):
        m.box(x,5.86,17.29,1.32,1.28,.44,metal("878681"))
        m.column(x,5.86,17.73,.45,.07,black,10)
        if m.detail:
            for i in range(-2,3):
                m.box(x+i*.14,5.86,17.8,.03,.76,.025,shade)
