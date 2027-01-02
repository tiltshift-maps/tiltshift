"""The Stanwick, looking from West 22nd Street toward the theatre."""
from art import brick, glass, metal, room_window

PLACE = dict(name="The Stanwick Building", at=[-73.99476471, 40.74262747],
             angle=-29.1156, group="building", replace=[[0, 0, 4, 6]],
             view=[0, 13, 20, 19.7, 29, -145], detail=38)

F = 13.339
buff = brick("d8bf94")
stone = "ebd8b5"
shade = "ae946f"
iron = metal("36424b")
zinc = metal("788386")
tar = "777574"
bays = (-4.32, -2.68, -1.04, 1.04, 2.68, 4.32)


def build(m):
    m.box(0, 0, 0, 12.078, F*2, 46, brick("b4977e"), top=tar)
    # Looking out from the loft, positive X is east. Each relief starts
    # slightly inside its backing. Sheets face up the avenue grid (+Y).
    def relief(x, z, w, h, depth, paint, start=None):
        if start is None:
            start = -.03 if depth <= .07 else .01
        assert min(w, h, depth-start) > 0
        m.box(x, F+(start+depth)/2, z, w, depth-start, h, paint)

    def pane(x, z, w, h, d, paint):
        assert w > 0 and h > 0
        a, b, y = x-w/2, x+w/2, F+d
        m.quad((b,y,z), (a,y,z), (a,y,z+h), (b,y,z+h), paint)

    relief(0, 12.65, 12.04, 33.32, .045, buff)
    relief(0, 0, 10.56, 12.65, .07, iron)
    for s in (-1, 1):
        relief(s*5.64, 0, .72, 12.65, .23, stone)
        relief(s*5.64, 12.65, .72, 32.84, .22, buff)
        relief(s*5.64, 41.82, .82, 3.72, .32, stone)
    relief(0, 12.78, .55, 28.83, .14, buff)
    relief(0, 41.61, .63, 4, .29, stone)

    # Triple lights on each side of the central pier. Narrow jambs and
    # occasional sash bars leave most of the loft glass uninterrupted.
    for floor in range(2, 13):
        base = floor <= 3
        z = {2: 5.14, 3: 9.06}.get(floor, 13.36+(floor-4)*3.65)
        h = 2.86 if base else 2.47
        for i, x in enumerate(bays):
            tint = ("486271", "6c8490", "536e7a", "405565")[(i*3+floor+i*floor)%4]
            pane(x, z-.10, 1.51 if base else 1.36, h+.2, .10, "342f2d")
            pane(x, z, 1.35 if base else 1.17, h, .145, room_window(tint, x, F, z))
            if m.detail:
                for s in (-1, 1):
                    relief(x+s*(.75 if base else .68), z-.09, .085, h+.18,
                           .195, iron if base else shade, .025)
                if floor in (2, 4, 9, 11, 12):
                    pane(x, z+h*.55, 1.36 if base else 1.2, .075, .20, iron)
                if floor in (4, 8) and i in (0, 2):
                    relief(x, z+.04, .85, .44, .51, zinc, .035)
                    pane(x, z+.13, .7, .26, .54, iron)
        for s in (-1, 1):
            relief(s*2.68, z-.21, 4.85, .14, .21, iron if base else stone)
    relief(0, 4.72, .42, 7.27, .27, iron)
    for z, h, d, paint in [(4.39,.31,.28,iron), (8.01,.84,.22,iron),
                            (11.99,.84,.3,stone), (12.83,.18,.43,shade),
                            (38.38,.19,.32,stone), (41.87,.28,.42,stone),
                            (45.34,.31,.4,shade), (45.65,.39,.52,stone)]:
        relief(0, z, 11.99 if z > 13 else 10.54, h, d, paint)
    if m.detail:
        for x in bays:
            pane(x, 8.14, 1.39, .56, .25, "263238")
            for dx in (-.43, 0, .43):
                relief(x+dx, 8.24, .21, .36, .32, zinc, .19)
        for i in range(24):
            relief(-5.52+i*.48, 45.13, .23, .23, .36, stone)
    for x in (-5.59, 0, 5.59):
        relief(x, 44.98, .55, 1.37, .58, stone)
        relief(x, 46.35, .74, .22, .63, shade)
        relief(x, 46.57, .44, .32, .48, stone)

    # Glazed lobby, separate canopy and projecting unlettered banner.
    for x, w in [(-4.34,1.55), (-2.54,1.72), (-.7,1.72), (1.14,1.72),
                 (2.86,1.46), (4.49,1.49)]:
        pane(x, .28, w, 2.85, .12, glass("355463"))
        pane(x, 3.26, w, .99, .12, glass("68838b"))
        if m.detail and abs(x)>4:
            relief(x, .26, .09, 2.91, .21, iron, .05)
            relief(x+.22, 1.1, .07, .63, .29, zinc, .04)
    relief(4.19, 3.17, 2.5, .22, 1.95, iron)
    relief(-5.48, 3.86, .1, .1, 1.54, iron)
    relief(-5.48, 7.37, .1, .1, 1.54, iron)
    relief(-5.48, 3.96, .065, 3.41, 1.45, "12605e", .32)

    # Exposed west loft windows above the adjoining stepped roof.
    for floor in range(8, 13):
        z = 13.36+(floor-4)*3.65
        for y in (-11.3,-9.3,-6.1,-4.1,-2.1,1.9,3.9,5.9,9.2,11.2):
            if abs(y)<9 and floor<11:
                continue
            for x, w, low, h, color in [
                (-6.07,1.34,z-.1,2.48,"614c40"),
                (-6.11,1.12,z,2.26,room_window("506675",-6,y,z))]:
                m.quad((x,y+w/2,low),(x,y-w/2,low),(x,y-w/2,low+h),(x,y+w/2,low+h),color)
            if m.detail:
                m.box(-6.09,y,z-.18,.2,1.55,.13,stone)
    roof(m)


def roof(m):
    # Registered roof groups, including the two jogs in the east house.
    m.box(-2.06,-4.76,46,3.56,10.86,3.8,"887d73",top="615f5e")
    m.prism([(1.55,1.12),(3.28,1.12),(3.28,-1.18),(4.81,-1.18),
             (4.81,-2.02),(6,-2.02),(6,8.84),(1.55,8.84)],
            46,49.8,brick("ac886f"),cap="b2aca1")
    m.prism([(-2.43,2.61),(-.27,2.61),(-.27,3.47),(.66,3.47),
             (.66,8.91),(-2.43,8.91)],46,48.8,"8a8378",cap="99938c")
    for y in (-13.2,13.2):
        m.box(0,y,46,12.05,.23,.62,stone)
    for x in (-5.91,5.91):
        m.box(x,0,46,.2,26.14,.54,shade)
    for y in (-1,-2.63,-4.26):
        for x in (-2.86,-1.26):
            m.box(x,y,49.8,1.33,1.35,.68,"c3c0b4")
            if m.detail:
                m.column(x,y,50.48,.48,.09,iron,10)
                m.column(x,y,50.57,.15,.06,zinc,8)
    for i in range(7):
        m.box(-4.74,4.25+i*.95,46,1.36,.65,.53,zinc,top="c9c7ba")

    # Solid platforms close the undersides. Both cisterns share the rear
    # service zone, with the smaller one on its own low house.
    m.box(2.61,-7.69,46,3.93,4.27,3.22,"8c8179",top=tar)
    n = 16 if m.detail else 10
    for x, r, z, h in [(-2.04,1.86,49.8,3.44),(2.61,1.52,49.22,3.03)]:
        y = -7.68
        m.box(x,y,z,2*r+.18,2*r+.18,.36,iron)
        m.column(x,y,z+.36,r,h,"a07b58",n,cap=False)
        if m.detail:
            for t in (.1,.35,.65,.91):
                m.lathe(x,y,[(r+dr,z+.36+h*t+dz) for dr,dz in
                             ((-.01,0),(.045,.025),(.045,.1),(-.01,.125))],iron,n)
        m.column(x,y,z+.36+h,r+.09,.87,"b28e6e",n,upper=.12)
