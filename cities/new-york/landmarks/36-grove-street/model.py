"""Grove Street looks into local +Y from the northwest."""
from math import pi, sin, cos
from art import brick, metal, glass, room_window, brass, standing_seam

PLACE = dict(name="36 Grove Street", at=[-74.00457736, 40.73256252],
             angle=-156.706, group="building", replace=[[0, 0, 2, 2]],
             clear=[[2.13, -10.87, .7, .7]], view=[0, -8.5, 6.7, 20.78, 36, 184], frame=350)

F = 8.085
W = 6.435
iron = metal("302e33")
stone = "986f61"
edge = "b28a77"
trim = "493632"


def build(m):
    def box(x, y, z, w, d, h, paint, **kwargs):
        assert min(w, d, h) > 0
        m.box(x, y, z, w, d, h, paint, **kwargs)

    box(0, 0, 0, W, 2*F, 13.68, brick("b95940"), top="76716b")
    box(0, -F-.035, 0, 6.42, .09, 2.45, stone)
    box(0, -F-.076, 2.41, 6.41, .18, .11, edge)

    def sash(x, side, z, w, h, base=False):
        # Offset the casing on the thicker basement facing.
        y = side*(F + (.08 if base else 0))
        frame = "ede1ca" if side == 1 else iron
        def part(dx, dz, width, height, depth, paint):
            box(x+dx, y+side*(depth/2-.012), z+dz, width, depth, height, paint)
        part(0, 0, w, h, .065, frame)
        part(0, .065, w-.13, h-.13, .093, room_window("496073", x, y, z))
        part(0, h*.53, w-.08, .068, .123, frame)
        if not base:
            part(0, -.115, w+.19, .124, .21, edge)
            part(0, h, w+.21, .24 if side < 0 else .14, .147, stone)
        if m.detail:
            for dx in ([-w/6, w/6] if side > 0 or z > 6 else [0]):
                part(dx, .045, .034, h-.09, .115, frame)
            for frac in (.27, .76):
                part(0, h*frac, w-.1, .029, .112, frame)
            if base:
                for i in range(-3, 4):
                    part(i*.133, 0, .031, h, .17, iron)
            if side < 0 and 2 < z < 4:
                for i in range(-3, 4):
                    part(.151*i, -.04, .034, .79, .19, iron)
                part(0, .72, w+.04, .048, .205, iron)
                for i in (-1, 1):
                    for j in range(2):
                        a, b = (.29*i, .12+.27*j), (.29*i, .66-.27*j)
                        m.beam((x+a[0], y-.16, z+a[1]),
                               (x+b[0]+.17*i, y-.16, z+b[1]), .021, iron, 4)

    for x in (-2.03, -.06, 1.98):
        for z,h in [(7.04, 2.11), (10.55, 1.7)]:
            sash(x, -1, z, 1.12, h)
        if x < 1:
            sash(x, -1, 2.67, 1.14, 2.98)
            sash(x, -1, .23, 1.09, 1.49, True)
    # Raised entrance with transom and a solid triangular pediment.
    x = 1.98
    box(x, -F-.05, 2, 1.68, .13, 3.74, "332722")
    box(x, -F-.117, 4.9, 1.39, .042, .58, glass("725645"))
    for s in (-1, 1):
        box(x+s*.906, -F-.115, 2, .263, .26, 3.78, stone)
        if m.detail:
            box(x+s*.81, -F-.21, 2, .07, .13, 3.6, edge)
            box(x+s*.26, -F-.143, 4.89, .046, .06, .61, trim)
            for z,h in [(2.29,.67),(3.14,1.61)]:
                box(x+s*.36, -F-.116, z, .6, .08, h, trim)
                box(x+s*.36, -F-.149, z+.07, .47, .056, h-.14, "241e20")
            box(x+s*.09, -F-.162, 3.14, .064, .11, .17, brass("c69351"))
    box(x,-F-.151,5.63,2.13,.31,.22,stone)
    a,b,c = (x-1.11,-F-.34,5.85),(x+1.11,-F-.34,5.85),(x,-F-.34,6.18)
    m.tri(a,b,c,edge)
    for p,q in [(a,c),(c,b)]:
        m.quad(p,q,(q[0],-F,q[2]),(p[0],-F,p[2]),stone)
        if m.detail:
            m.beam(p,q,.054,trim,5)
    # Straight flight, stone nosings and wrought iron rails.
    for i in range(10):
        d = .81 if i == 9 else .278
        y = -F-3.31+i*.278+d/2
        box(x,y,0,1.88,d,(i+1)*.2,stone)
        if m.detail:
            box(x,y-d/2-.016,i*.2+.152,1.91,.07,.046,edge)
    for s in (-1,1):
        u = x+s*.899
        for i in range(0,10,1 if m.detail else 3):
            box(u,-F-3.17+i*.278,i*.2+.17,.052,.052,.94,iron)
        m.beam((u,-F-3.17,1.08),(u,-F-.668,2.88),.045,iron,6)
        m.beam((u,-F-.668,2.88),(u,-F-.2,2.88),.045,iron,6)
    for i in range(26 if m.detail else 6):
        box(-3.09+4*i/(25 if m.detail else 5),-F-1.18,0,.044,.044,1.04,iron)
    for z in [.26,.94]:
        box(-1.09,-F-1.18,z,4.1,.061,.05,iron)
    # Block brackets under the black projecting crown.
    for z,d,h,p in [(12.77,.15,.56,trim),(13.29,.41,.17,iron),(13.46,.53,.14,"484244"),
                    (13.6,.58,.08,iron)]:
        box(0,-F-d/2+.01,z,6.43,d,h,p)
    for i in range(13):
        u = (i-6)*.505
        box(u,-F-.21,12.93,.135,.33,.36,iron)
        if m.detail:
            box(u,-F-.159,12.82,.105,.208,.12,iron)
            box(u,-F-.25,13.21,.186,.347,.072,"544844")
    # Garden elevation, pale sashes above two arched glazed openings.
    for u in (-2.04,0,2.04):
        for z,h in [(3.42,2.65),(7.18,1.91),(10.58,1.71)]:
            sash(u,1,z,1.16,h)
    for u in (-1.54,1.54):
        pane = room_window("354852",u,F,.15)
        box(u,F+.022,.12,2.68,.065,1.52,pane)
        def arc(i,r,y):
            t = pi*i/12
            return u+r*cos(t),F+y,1.64+r*sin(t)
        for i in range(12):
            m.tri((u,F+.054,1.64),arc(i+1,1.34,.054),arc(i,1.34,.054),pane)
            m.quad(arc(i,1.34,.054),arc(i+1,1.34,.054),
                   arc(i+1,1.49,.054),arc(i,1.49,.054),"93432e" if i%2 else "ad5239")
        for j in range(-2,3):
            box(u+j*.49,F+.058,.13,.049,.051,1.51+(1.34**2-(j*.49)**2)**.5,iron)
        for z in ([.64,1.15,1.63,2.15] if m.detail else [1.63]):
            box(u,F+.06,z,2.44 if z>2 else 2.69,.066,.048,iron)

    # Dark forward terrace, pale raised curb and setback grey roof.
    for s in (-1,1):
        box(s*3.11,0,13.68,.18,16.14,.32,stone,top="cdbca8")
    box(0,-3.93,13.68,6,8.2,.09,"524b49")
    for i in range(6):
        box(-2.93+i*1.17,-7.67,13.76,.06,.06,.97,iron)
    for z in [14.14,14.67]:
        box(0,-7.67,z,5.99,.08,.055,iron)
    box(.12,4.32,13.68,5.65,5.36,2.64,standing_seam("716e69"),top="908784")
    box(.12,4.32,16.32,5.81,5.52,.13,"b5aba1",top="817976")
    for s in (-1,1):
        for u in (-1.67,.12,1.91):
            box(u,4.32+s*2.68,14.05,1.54,.075,1.97,room_window("435462",u,s*2.68,14.05))
    box(-.86,.88,13.68,2.06,1.64,.65,"ccc6b6",top="eee6d3")
    box(-.86,.88,14.33,1.63,1.26,.085,glass("89989c"))
    if m.detail:
        for i in range(23):
            box(0,-7.41+i*.33,13.77,5.96,.038,.016,"6d6057")
        for i in range(8):
            box(-.86+i*.19-.665,.88,14.41,.033,1.31,.034,"d6cebe")
    for i in range(6):
        box(-2.04+i*.87,4.32,16.45,.028,5.42,.032,"998f86")
