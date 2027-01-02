"""The Centurian, 1182–84 Broadway. Local axes follow the skew lot."""
from math import sin, cos, pi
from art import ashlar, brick, glass, metal, room_window

N = (-10.97139, 14.33591)
S = (-14.06360, -.92153)
E = (8.77734, -13.58587)
R = (15.97601, -.60520)
PLAN = [N, S, E, R]
PLACE = dict(name="The Centurian", at=[-73.98840477, 40.74548541], angle=0,
             group="building", view=[-6, 3, 35, 18.91, 60, 77], detail=52,
             replace=[[0, 0, 2, 2]])

cream = "eee1c8"
stone = ashlar("dccbb1")
shade = "ac927a"
bronze = metal("514641")
slate = metal("606369")
ivory = "fff1d6"


def build(m):
    front, south, rear, north = list(m.walls(PLAN))
    m.prism(PLAN, 0, 64.5, brick("cbb99f"), "656164")
    c = front.length / 2
    fine = m.detail

    def band(z, h, d, paint, extra=0):
        front.box(c, z, 2*c+extra, d+.04, h, paint, d/2-.02)

    def sash(w, x, z, width, h, depth=.06, split=False):
        tint = room_window("465666" if split else "556777", *w.pt(x, z))
        if fine:
            w.panel(x, z-.09, width+.18, h+.18, bronze, depth)
        w.panel(x, z, width, h, tint, depth+.035)
        if fine:
            w.panel(x, z+h*.46, width+.04, .085, bronze, depth+.08)
            if split:
                w.panel(x, z, .075, h, bronze, depth+.09)

    # Two-storey shopfront, three portals within a monumental colonnade.
    band(0, 9.26, .09, stone)
    for i in (-1, 0, 1):
        x = c+4.55*i
        front.panel(x, .22, 3.95, 8.7, bronze, .13)
        for j in (-1, 0, 1):
            u = x+j*1.22
            front.panel(u, .38, 1.13, 3.88, glass("354550"), .18)
            front.panel(u, 4.69, 1.13, 4.03, glass("53616a"), .18)
        if i == 1:
            front.box(x, 0, 2.65, .48, 4.13, bronze, .31)
            for dx in (-.55,.55):
                front.panel(x+dx, .12, 1, 2.72, glass("796755"), .59)
                if fine:
                    front.panel(x+dx*.28, .94, .06, 1.1, "c9a268", .64)
            front.panel(x, 3, 2.15, .7, room_window("99805b", *front.pt(x,3)), .6)
            front.box(x, 4, 2.95, 1.1, .42, bronze, .61)
            for j in range(10):
                def hood(t):
                    return front.pt(x+1.4*cos(pi*t/10),4.42+.58*sin(pi*t/10),1.15)
                m.tri(front.pt(x,4.42,1.15), hood(j), hood(j+1), bronze)
        else:
            front.box(x, 4.31, 3.69, .79, .25, bronze, .51)
    for i in range(4):
        x = c+(i-1.5)*4.55
        front.box(x, 0, 1.04, 1, .83, stone, .43)
        m.column(*front.xy(x,.45), .8, .46, 8.06, cream, 16 if fine else 8, .39)
        front.box(x, 8.83, 1.06, 1.04, .45, ivory, .5)
        if fine:
            for j in range(-3,4):
                t = j*.42
                m.column(*front.xy(x+.41*sin(t), .45+.41*cos(t)), .84, .049, 8, "dfcfb6", 5)
    band(9.26,.99,.7,stone)
    band(10.25,.34,1.04,cream)
    band(10.59,3.12,.16,cream)
    band(13.71,.29,.42,ivory)
    band(14,34.2,.07,brick("d7bc99"))
    band(48.2,.32,.45,cream)
    band(48.52,3.19,.18,stone)
    band(51.71,.53,.65,cream)
    band(52.24,10.42,.14,stone)
    band(62.66,.41,.53,cream)
    band(63.07,.93,.72,stone)
    band(64,.5,1.22,ivory,.28)
    if fine:
        for z, d, count, h in [(9.91,.89,19,.34),(51.4,.48,29,.31),(63.24,1.15,23,.76)]:
            for i in range(count):
                front.box(2*c*(i+.5)/count,z,.25,d-.21,h,cream,d/2+.105)
        for z,d in [(9.3,.81),(10.55,1.14),(48.38,.53),(52,.79),(62.9,.68),(63.94,1.29)]:
            front.box(c,z,2*c+.12,.26,.1,ivory,d-.13)

    # Paired outside bays and two separated central lights in the brick shaft.
    for dx in (-5.67,-3.91,-1.38,1.38,3.91,5.67):
        x = c+dx
        for z in (11.06,49.04):
            sash(front,x,z,1.19,2.14,.22)
        for j in range(9):
            z = 14.62+3.8*j
            sash(front,x,z,1.23,2.43,.12)
            if fine:
                front.box(x,z-.27,1.59,.39,.19,cream,.245)
                front.box(x,z+2.53,.42,.36,.35,stone,.228)
                for t in (-.51,.51):
                    front.box(x+t,z-.55,.18,.28,.28,shade,.2)
    for i in (-1,0,1):
        x = c+4.82*i
        for j in (-1,1):
            sash(front,x+j*.91,53.12,1.62,4.58,.23,True)
            sash(front,x+j*.91,59.18,1.55,2.53,.23)
        front.box(x,58.03,3.92,.42,.48,cream,.32)
        if fine:
            for z in (11,48.94,52.56):
                front.box(x,z-.19,3.84,.36,.15,ivory,.27)
    for i in (-1.5,-.5,.5,1.5):
        x = c+i*4.82
        front.box(x,52.24,.98,.47,9.74,cream,.31)
        front.box(x,61.98,1.38,.58,.68,ivory,.4)
        if fine:
            for j in range(-2,3):
                front.panel(x+j*.17,52.71,.07,8.87,"c7b297",.58)
                front.box(x+j*.22,62.09,.13,.21,.4,stone,.72)

    # Exposed side elevations. Leave the two abutting walls blind below their roofs.
    for w, bays in [(south,[2.4,5.5,8.65,10.85,12.68,15.65,17.55,20.75,22.62,24.55]),
                    (rear,[1.68,3.61,6.54,8.41,11.2,13.15]),
                    (north,[1.6,3.4,6.5,9.5,11.35,14.1,16,18,21.2,23.2,26.5,28.6])]:
        for j in range(14):
            z = 11.04+3.74*j
            for k,x in enumerate(bays):
                if w is south and z < 21 or w is north and z < 50 and (x>17.8 or x<1):
                    continue
                width = (1.68 if k<2 else .55 if k==2 else 1.17) if w is south else 1.12
                sash(w,x,z,width,2.19)
                if fine:
                    w.panel(x,z-.24,width+.2,.14,cream,.12)
        for z in (48.24,51.89,63.6):
            w.panel(w.length/2,z,w.length,.27,stone,.05)

    # Re-register the stepped survey roofs in the south wall basis.
    def xy(x,y):
        return south.xy(x,-y)

    def block(x,y,z,w,d,h,paint):
        m.box(*xy(x,y),z,w,d,h,paint,south.angle)

    high = [(9.06,0),(18,0),(18,5.1),(15.13,5.1),(15.13,10.67),
            (10.57,10.67),(10.57,4.91),(9.06,4.91)]
    low = [(18,0),(24.8,0),(24.8,13.96),(14.72,13.96),(14.72,10.67),
           (15.13,10.67),(15.13,5.1),(18,5.1)]
    for path,z in [(high,72.1),(low,69.5)]:
        ring = [xy(*p) for p in path]
        m.prism(ring,64.5,z,brick("b99f87"),slate)
        for wall in m.walls(ring):
            wall.panel(wall.length/2,z-.39,wall.length,.22,cream,.04)
    for x in (19.35,21.38,23.42):
        sash(south,x,65.5,1.28,2.68)
    for y in (2,4.15,7.9,10.08,12.22):
        sash(m.wall(xy(24.8,0),xy(24.8,13.96)),y,65.44,1.3,2.56)
    for x in (10.81,13.5,16.2):
        block(x,1.7,72.1,2.11,1.85,.36,"929697")
        m.column(*xy(x,1.7),72.46,.74,.12,bronze,10)
    block(6.61,7,64.5,2.38,6.05,1.74,"a6a6a1")
    for y in (5,7,9):
        m.column(*xy(6.61,y),66.24,.88,.16,slate,12)
    deck = [front.xy(.66,-.42), front.xy(2*c-.66,-.42), xy(4.87,.7), xy(4.87,14.14)]
    m.prism(deck,64.5,64.62,"bfaa90")
    # Roof terrace return walls, pierced Broadway balustrade and coping.
    for w in (front,south,north,rear):
        w.box(w.length/2,64.5,w.length,.24,.83,stone,-.14)
    for i in range(7):
        front.box(.36+(2*c-.72)*i/6,65.33,.64,.38,.89,stone,-.14)
    front.box(c,66.22,2*c,.44,.2,cream,-.14)
    if fine:
        for i in range(6):
            for j in range(1,6):
                front.box(.36+(2*c-.72)*(i+j/6)/6,65.33,.14,.18,.89,cream,-.14)
