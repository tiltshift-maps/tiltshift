"""Dilthey loft, looking across East 17th from the north."""
from math import sin, cos, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="16 East 17th Street", group="building",
             at=[-73.99139581, 40.73734219], angle=-28.905137,
             view=[0, 13.3, 17, 20.32, 28, -145], frame=320,
             replace=[[0, 0, 2, 3]])

F = 12.94
W = 3.839
iron = metal("413d39")
edge = metal("76685a")
bronze = metal("584c41")
stone = "ead9be"
buff = "d5bd99"
shadow = "9e866e"


def build(m):
    fine = m.detail
    m.box(0, 0, 0, 2*W, 2*F, 34.57, brick("a87c61"), top="696465")

    def trim(x, z, width, h, out, paint, start=-.03):
        assert width > 0 and h > 0 and out > start
        m.box(x, F+(start+out)/2, z, width, out-start, h, paint)

    def pane(x, z, width, h, out, paint):
        assert width > 0 and h > 0
        a, b, y = x+width/2, x-width/2, F+out
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), paint)

    def arc(x, z, y, rx, rz, thick, paint, n, start=0, end=pi):
        def pt(t, d):
            return x+(rx+d)*cos(t), F+y, z+(rz+d)*sin(t)
        for i in range(n):
            a = start+(end-start)*i/n
            b = start+(end-start)*(i+1)/n
            m.quad(pt(a,0), pt(b,0), pt(b,thick), pt(a,thick), paint)

    # Two-story stone portal with a recessed entry and shallow shop hood.
    trim(0, 0, 5.62, 9.35, .06, iron)
    for side in (-1, 1):
        x = side*3.30
        trim(x, 0, 1.07, 9.46, .32, stone)
        trim(x, 0, 1.075, .78, .38, shadow)
        trim(x, 8.62, 1.06, .60, .49, buff)
        if fine:
            for i in range(3):
                trim(x, 8.1+i*.17, .39+i*.17, .17, .44+i*.06, stone)
            trim(x, .78, 1.09, .12, .42, buff)
    for x, w in ((-1.98,1.32), (-.53,1.34), (1.55,2.20)):
        pane(x, .31, w, 2.87, .09, glass("39505a" if x>0 else "26353d"))
        if fine:
            trim(x, 2.52, w, .09, .15, bronze, .05)
            if x>0:
                trim(x, 1.62, .07, 1.55, .18, edge, .05)
    trim(-1.38, 2.97, 2.78, .18, 1.02, iron)
    trim(0, 3.19, 5.58, 1.15, .40, "873f35")
    trim(0, 4.34, 5.63, .20, .51, bronze)
    trim(0, 4.54, 5.58, .56, .36, iron)
    if fine:
        for j in range(10):
            x = (j-4.5)*.54
            for d in (-1,1):
                m.beam((x-.25,F+.39,4.82-.21*d),
                       (x+.25,F+.39,4.82+.21*d), .037, edge, 4)
    trim(0, 9.12, 7.66, .62, .48, buff)
    trim(0, 9.74, 7.67, .23, .68, stone)
    if fine:
        for j in range(-15,16):
            trim(j*.24, 9.59, .125, .15, .60, stone, .45)
        for x in (-2,0,2):
            arc(x, 9.37, .51, .14, .14, .065, shadow, 12, 0, 2*pi)

    # Rusticated outer strips and the deep centre of the metal oriel.
    trim(0, 9.97, 7.66, 24.60, .15, brick("dcc4a5"))
    for s in (-1,1):
        trim(s*3.35, 9.97, .96, 22.95, .31, buff)
        if fine:
            for i in range(38):
                trim(s*3.35, 10.04+i*.60, .94, .54, .355, "e5cfaf", .29)
    for level, (base, head) in enumerate(((5.1,9.12),(9.97,14.34),(14.34,18.36),
                                         (18.36,22.38),(22.38,26.4),(26.4,30.23),
                                         (30.23,34.57)), 2):
        top = level == 8
        sill = base+(.14 if level==2 else .66)
        lintel = head-(1.38 if top else .36)
        for bay in (-1,0,1):
            x = bay*2.08
            width = 1.47 if bay else 2.66
            depth = .34 if bay else .80
            if level == 2 and bay:
                # Canted returns from the shop piers to the central sash.
                a,b = (bay*2.77,F+.23),(bay*1.32,F+.76)
                ring = [(a[0],F+.02),(b[0],F+.02),b,a]
                m.prism(ring if bay<0 else ring[::-1], base, head, bronze, bottom=True)
                wall = m.wall(b,a) if bay<0 else m.wall(a,b)
                assert wall.length > .16 and lintel > sill
                wall.panel(wall.length/2, sill, wall.length-.16, lintel-sill,
                           room_window("59717a",x,F+.34,sill), .035)
                if fine:
                    for f in (.38,.76):
                        wall.box(wall.length/2, sill+f*(lintel-sill), wall.length,.09,.065,iron,.04)
                continue
            trim(x, base, width, lintel-base+.05, depth, iron)
            g = width-.20
            color = room_window(("516573","425260","65747a")[(bay+level)%3],x,F+.34,sill)
            pane(x, sill, g, lintel-sill, depth+.03, color)
            if top:
                n = 12 if fine else 6
                for i in range(n):
                    def point(j):
                        return (x+g/2*cos(j*pi/n), F+depth+.03, lintel+.76*sin(j*pi/n))
                    m.tri((x,F+depth+.03,lintel), point(i+1), point(i), color)
                arc(x, lintel, depth+.05, g/2, .76, .11, iron, n)
                arc(x, lintel, depth+.08, g/2+.11, .87, .13, stone, n)
                trim(x, lintel+.79, .32, .49, depth+.14, buff)
            if not bay:
                trim(x, sill, .105, lintel-sill+(.78 if top else 0), depth+.10, bronze, depth-.05)
            if fine:
                for sign in (-1,1):
                    trim(x+sign*(width/2-.05), base, .097, lintel-base, depth+.09, bronze, depth-.04)
                for f in ((.34,.74) if level<=3 else (.52,)):
                    trim(x, sill+f*(lintel-sill), g, .073, depth+.075, iron, depth-.04)
                if level<=3:
                    for sign in (-1,1):
                        trim(x+sign*g/4, sill, .053, lintel-sill, depth+.06, iron, depth-.03)
            trim(x, sill-.13, width+.055, .13, depth+.13, edge)
            if level>2:
                trim(x, base-.36, width+.014, .94, depth+.015, bronze)
                if fine:
                    trim(x, base-.25, width-.18, .62, depth+.04, iron, depth)
                    for s in (-1,1):
                        arc(x+s*width*.207, base+.21, depth+.085, width*.16, .27,
                            .065, edge, 8, pi, 2*pi)
                    trim(x, base-.14, .21, .43, depth+.11, edge, depth+.02)
    trim(0, 26.03, 5.81, .46, .98, bronze)
    trim(0, 26.49, 5.86, .11, 1.05, edge)
    if fine:
        for j in range(-8,9):
            arc(j*.335,26.16,1.01,.103,.17,.047,iron,6)
    trim(0, 34.48, 7.67, .29, .46, stone)

    # Service court elevation.
    for floor in range(8):
        z = 1.05+floor*4.17
        for x in (-2.49,0,2.49):
            c = room_window("46565b",x,-F,z)
            m.box(x,-F,z,1.45,.13,2.61,c)
            if fine:
                m.box(x,-F,z-.12,1.68,.35,.12,buff)
                m.box(x,-F,z+1.34,1.48,.20,.082,iron)
                m.box(x,-F,z+2.61,1.63,.23,.19,shadow)

    # Roof coping, east service run, access covers, rear plant and tank.
    for s in (-1,1):
        m.box(s*3.73,0,34.55,.21,25.88,.34,buff)
        m.box(0,s*12.84,34.55,7.25,.19,.34,stone)
    m.box(2,6.8,34.55,2.77,4.2,2.49,brick("927563"),top="625b59")
    m.box(2.35,1.4,34.55,1.96,6.58,1.04,metal("777573"))
    for x in (-2.61,-1.46,-.31):
        m.box(x,3,34.55,.86,.83,.20,edge,top=glass("96a4a3"))
    m.box(.66,-4.41,34.55,4.05,4.25,1.92,"716965")
    m.column(.66,-4.41,36.47,1.63,.31,edge,16,cap="aba9a0")
    if fine:
        for i in range(7):
            m.box(2.36,-1.4+i*.91,35.58,2.03,.085,.07,iron)
        for i in range(-4,5):
            m.box(.66,-4.41+i*.3,36.77,2.84-.21*abs(i),.091,.05,bronze)
    y = -10.19
    for x in (-.94,1.26):
        for d in (-1.1,1.1):
            m.box(x,y+d,34.54,.24,.24,2.04,iron)
    m.box(.16,y,36.56,3.62,3.62,.24,bronze)
    n = 20 if fine else 12
    m.column(.16,y,36.8,1.73,3.17,"976b4f",n,cap=False)
    for z in (36.8,37.62,38.5,39.86):
        m.column(.16,y,z,1.78,.10,iron,n,cap=False)
    m.column(.16,y,39.97,1.87,.88,"b99975",n,upper=.09)
