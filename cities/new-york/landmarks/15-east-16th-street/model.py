"""Schwartz & Gross lofts on East 16th. Local +Y runs into the block."""
from math import pi, sin, cos
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="15–17 East 16th Street", at=[-73.99144547, 40.73705296],
             group="building", angle=-28.9, replace=[[0, 0, 2, 2]],
             view=[0, -10, 19, 19.17, 29, 35], frame=340)

X, Y = 7.556, 12.316
cream, sand, clay = "efdab4", "c9af8e", brick("d0b28b")
iron, bronze = metal("403c39"), metal("87725f")
roof, lead = "827c78", metal("666568")


def build(m):
    fine = m.detail
    m.box(0, 0, 0, X*2, Y*2, 46.54, brick("a87e66"), top=roof, bottom=False)
    front = m.wall((0, -Y), (X, -Y))
    back = m.wall((0, Y), (-X, Y))
    front.panel(0, 0, X*2, 8.95, ashlar("ddc6a7"), .04)
    front.panel(0, 8.95, X*2, 37.59, clay, .04)

    def trim(x, z, w, h, color=cream, depth=.27):
        assert min(w, h, depth) > 0
        front.box(x, z, w, depth, h, color, depth/2-.015)

    def pane(wall, x, z, w, h, arch=False, split=False):
        assert w > .3 and h > (w/2 if arch else .24)
        tint = room_window(("577181", "496373", "6b808c")[int(z+x*2)%3], *wall.pt(x,z))
        if arch:
            wall.arch(x, z, w, h, tint, .13, 12 if fine else 6)
        else:
            wall.panel(x, z, w, h, tint, .13)
        if fine:
            wall.panel(x, z+h*.48, w, .075, iron, .17)
            for side in (-1, 1):
                wall.panel(x+side*(w/2-.04), z, .08, h-(w/2 if arch else 0), iron, .16)
            if split:
                wall.panel(x, z, .085, h, bronze, .19)

    def arc(x, z, radius, rise, rim, broken=False):
        n = 16 if fine else 8
        def point(i, d):
            t = pi*i/n
            return front.pt(x+(radius+d)*cos(t), z+(rise+d)*sin(t), .34)
        for i in range(n):
            if broken and abs(i+.5-n/2) < n/8:
                continue
            m.quad(point(i,0), point(i,rim), point(i+1,rim), point(i+1,0),
                   cream if i%3 else sand)

    # Paired portals and the shallow segmental head across the shop transom.
    for s in (-1, 1):
        x = s*5.65
        front.panel(x, 0, 2.34, 3.76, iron, .1)
        for dx in (-.46,.46):
            front.panel(x+dx, .24, .84, 2.45, glass("37505b"), .15)
        front.panel(x, 2.84, 1.82, .63, glass("526673"), .15)
        for dx in (-1.25,1.25):
            trim(x+dx, 0, .35, 3.68)
        trim(x, 3.68, 3.06, .24, cream, .44)
        arc(x, 3.92, 1.28, .79, .24, True)
        trim(x, 4.26, .36, .55, sand)
        pane(front, x, 5.27, 1.34, 2.76)
        trim(x, 5.12, 1.72, .15)
    front.panel(0, .23, 7.92, 7.11, iron, .085)
    for i in range(-2,3):
        x = i*1.54
        front.panel(x, .41, 1.43, 3.75, glass("395865"), .13)
        front.panel(x, 4.62, 1.43, 2.72, glass("678494"), .13)
    for i in range(12):
        def edge(j):
            t = pi*j/12
            return front.pt(3.96*cos(t), 7.34+.88*sin(t), .13)
        m.tri(front.pt(0,7.34,.13), edge(i), edge(i+1), glass("678494"))
    arc(0, 7.34, 3.96, .88, .18)
    trim(0, 7.94, .52, .56)
    trim(0, 4.18, 8, .39, bronze)
    if fine:
        for s in (-1,1):
            for i in range(1,12):
                front.panel(5.77*s, i*.73, 3.55, .046, "997860", .07)
        for i in (-2,-1,1,2):
            front.panel(i*1.54, 4.61, .07, 3.59-.1*i*i, iron, .18)

    # Five closely grouped lights between isolated end windows.
    front.panel(0, 12.81, 9.97, 21.32, "917c69", .077)
    for k in range(7):
        z = 9.52+3.6*k
        for i in range(-3,4):
            end = abs(i)==3
            x = i*2.04 if end else i*1.98
            w = 1.31 if end else 1.59
            pane(front, x, z, w, 2.47)
            if end or k == 0:
                trim(x, z-.14, w+.31, .14)
            elif fine:
                front.panel(x, z-.83, 1.68, .62, sand, .115)
                for dx in (-.53,0,.53):
                    m.ellipsoid(x+dx, -Y-.13, z-.68, .155,.06,.155, cream, 8, 4)
        if k:
            for i in range(-3,3):
                trim((i+.5)*1.98, z-.86, .29, 3.57, sand, .22)
        if fine:
            for s in (-1,1):
                trim(s*6.31, z-.27, 2.46, .09, sand, .18)

    # Banded transition to the two-storey pilaster order.
    for i in range(-2,3):
        x = i*2.91
        for k,z in enumerate((34.92,38.64,42.29)):
            pane(front, x, z, 1.93, 3.13 if k==2 else 2.48, k==2, True)
            trim(x, z-.15, 2.19, .15)
            if k==2:
                arc(x, z+2.165, .965, .965, .21)
            elif fine:
                trim(x, z+2.5, 2.15, .19, sand)
                trim(x, z+2.43, .36, .38, cream, .37)
    for i in range(-3,3):
        x = (i+.5)*2.91
        trim(x, 38.38, .43, 6.67, cream, .31)
        trim(x, 45.05, .56, .36, sand, .39)
        if fine:
            trim(x, 38.69, .15, 6.15, sand, .36)
    for z in (8.66,12.38,33.97,37.94,46.17):
        trim(0,z,15.1,.28,cream,.49)
        if fine:
            trim(0,z-.38,15.07,.38,sand,.21)
            for j in range(-16,17):
                trim(j*.45,z-.31,.16,.27,cream,.34)

    # Service elevations. High side lights clear the lower neighboring roofs.
    for k in range(11):
        z = 5.91+3.6*k
        for i in range(-3,4):
            pane(back, 2*i, z, 1.25, 2.29)
        for s in (-1,1):
            if z < (31 if s<0 else 18):
                continue
            wall = m.wall((s*X,0),(s*X,s))
            for y in (-7.7, 2.8, 5, 9.1):
                pane(wall, s*y, z, 1.12, 2.12)

    # Three raised roofs registered to the footprint, with a walkable central deck.
    for x,y,w,d,h in ((-6.32,-4.89,2.47,5.5,2.96),(5.77,-6.15,3.55,3.02,2.96),
                      (5.35,4.67,4.41,9.92,3.46)):
        m.box(x,y,46.54,w,d,h,brick("997864"),top="c2bbb0",bottom=False)
        if fine:
            for i in (-1,0,1):
                m.box(x+i*w*.26,y,46.54+h,.055,d,.05,lead)
    for s in (-1,1):
        m.box(0,s*(Y-.1),46.54,15.11,.19,.57,sand,bottom=False)
        m.box(s*(X-.1),0,46.54,.18,24.23,.57,roof,bottom=False)
    m.box(-1,4,46.54,7.7,14.5,.15,"998574",bottom=False)
    for x,y in ((-3.4,5),(.7,1)):
        m.box(x,y,46.69,2,3,.39,lead,top=glass("667b85"),bottom=False)
        if fine:
            for j in range(-2,3):
                m.box(x,y+j*.55,47.08,2,.07,.07,bronze)
    for x,y in ((-6.32,-4.89),(5.77,-6.15)):
        m.box(x,y,49.5,2.12,2.48,.09,glass("485765"),bottom=False)
        if fine:
            for j in range(-2,3):
                m.box(x,y+.46*j,49.59,2.12,.06,.055,lead)
    # Timber cistern with a solid bearing plate and exposed underside.
    for x in (-1,1):
        for y in (-7.7,-5.7):
            m.box(x,y,46.54,.24,.24,2.16,iron,bottom=False)
    m.box(0,-6.7,48.7,3.65,3.65,.26,lead)
    m.column(0,-6.7,48.96,1.78,3.43,"a88263",16,cap=False)
    m.column(0,-6.7,52.39,1.87,.84,"94735a",16,upper=.09)
    if fine:
        for z in (49.08,49.72,50.56,51.47,52.22):
            m.column(0,-6.7,z,1.82,.08,iron,16,cap=False)
