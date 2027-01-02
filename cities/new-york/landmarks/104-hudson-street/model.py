"""Borden House. Local X follows Franklin toward the interior of the block."""
from math import pi, sin, cos
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Borden House · 110 Hudson Street", group="building",
             at=[-74.0083821, 40.71945179], angle=-7.34,
             replace=[[0, 0, 4, 4]], frame=320, view=[-3, 0, 24, 19.01, 55, 135])

PLAN = [(-11.01, -9.34), (12.18, -9.35), (12.19, 6.75),
        (3.09, 6.75), (3.10, 10.69), (-11.02, 10.69)]
stone = ashlar("d6c5a9")
cream, sand, shade = "f0dec1", "d8c4a5", "ac927a"
iron, patina = metal("393b41"), metal("58867d")
roof = "85817a"


def sash(w, s, z, width, height, depth, split=False, *, street_side=True):
    tint = room_window("59707a", *w.pt(s, z))
    w.panel(s, z, width, height, iron, depth)
    w.panel(s, z+.12, width-.22, height-.24, tint, depth+.055)
    if w.model.detail or street_side:
        w.panel(s, z+height*.51, width-.14, .105, iron, depth+.11)
        if split:
            for side in (-1, 1):
                w.panel(s+side*width*.17, z+.08, .105, height-.16, sand, depth+.16)
        if w.model.detail:
            w.box(s, z-.12, width+.32, .36, .16, cream, depth+.04)
        else:
            # Keep the bright front and sky-facing ledge at the same projection.
            w.panel(s, z-.12, width+.32, .16, cream, depth+.22)
            ledge_top(w, s, z+.04, width+.32, max(0, depth-.14), depth+.22)


def ledge_top(w, s, z, width, back, front):
    a, b = s-width/2, s+width/2
    w.model.quad(w.pt(a, z, front), w.pt(b, z, front),
                 w.pt(b, z, back), w.pt(a, z, back), cream)


def arcade(w, s, width, entry):
    m = w.model
    r = width/2
    rise = min(r, 1.12)
    spring = 4.84-rise
    tint = room_window("384d55", *w.pt(s, .6))
    w.panel(s, .08, width, spring-.08, tint, .09)
    n = 12 if m.detail else 6
    for j in range(n):
        def point(i, f, depth):
            a = pi*i/n
            return w.pt(s+(r+f)*cos(a), spring+(rise+f)*sin(a), depth)
        m.tri(w.pt(s, spring, .09), point(j, 0, .09), point(j+1, 0, .09), tint)
        m.quad(point(j, 0, .16), point(j, .49, .16),
               point(j+1, .49, .16), point(j+1, 0, .16), sand if j%2 else cream)
    w.panel(s, spring-.12, width, .12, iron, .18)
    for side in (-1, 1):
        w.box(s+side*(r+.11), .04, .24, .27, spring-.04, sand, .09)
    w.panel(s, .08, width, .38 if entry else .87, iron, .17)
    if m.detail:
        for k in ([-.28, 0, .28] if entry else [-.22, .22]):
            w.panel(s+k*width, .48 if entry else .97, .095,
                    spring-(.62 if entry else 1.11), iron, .21)
    if entry:
        for i in range(3):
            w.box(s, .13*i, width+.29, 1.02-.3*i, .13, shade, .51-.15*i)


def portico(w):
    m = w.model
    c = w.length/2
    for x in (-5.35, -1.83, 1.83, 5.35):
        at = w.xy(c+x, 1.12)
        m.column(*at, 0, .47, .49, sand, 10 if m.detail else 6)
        m.column(*at, .49, .34, 4.48, cream, 10 if m.detail else 6)
        if m.detail:
            for j in range(7):
                m.column(*at, .63+.61*j, .4, .43, stone, 10)
        m.column(*at, 4.97, .49, .29, sand, 10 if m.detail else 6)
    for z, width, d, h, paint in [(5.26, 12, 1.65, .55, sand),
                                   (5.81, 12.5, 1.89, .23, cream),
                                   (6.04, 4.52, 2.1, .25, shade)]:
        w.box(c, z, width, d, h, paint, d/2-.04)
    for k in range(-4, 5):
        w.box(c+.47*k, 6.29, .44 if abs(k)==4 else .13,
              .42, .84, sand if abs(k)==4 else patina, 1.71)
    w.box(c, 7.13, 4.33, .5, .18, cream, 1.71)


def street(w, hudson):
    m, L = w.model, w.length
    end = 4.57
    step = (L-2*end)/3
    middle = [L/2+i*step for i in (-1, 0, 1)]
    bays = [end/2] + [s+i for s in middle for i in
                      ([0] if hudson else [-1, 1])] + [L-end/2]
    if hudson:
        for i, s in enumerate(bays):
            arcade(w, s, 2.13, i in (0, 2))
        portico(w)
    else:
        for i in range(4):
            arcade(w, (i+.5)*L/4, 4.12, i==3)

    # Projecting rusticated ends, carrying a pale frame up to the attic.
    for side in (end/2, L-end/2):
        w.box(side, 11, end, .34, 33.4, stone, .075)
        if m.detail:
            for i in range(49):
                w.panel(side, 11.2+.67*i, end-.06, .059, shade, .28)
    for i, s in enumerate(bays):
        outer = i in (0, len(bays)-1)
        width = 2 if outer else (1.86 if hudson else 1.55)
        d = .34 if outer else .08
        sash(w, s, 6.37, width, 3.21, .13)
        for j in range(5):
            z = 11.47+4.04*j
            sash(w, s, z, width, 2.65, d)
            # The flare is only two triangles. Keep it at both scales.
            a = width/2
            m.quad(w.pt(s-a, z+2.68, d+.06), w.pt(s+a, z+2.68, d+.06),
                   w.pt(s+a+.19, z+3.15, d+.06), w.pt(s-a-.19, z+3.15, d+.06), sand)
            if m.detail:
                w.box(s, z+2.67, .4, .46, .66, cream, d+.07)
                if outer and j == 0:
                    w.box(s, z+3.36, 3.46, .67, .21, cream, .46)
            else:
                w.panel(s, z+2.67, .4, .66, cream, d+.30)
        if outer:
            for z in (32, 36.04):
                sash(w, s, z, 2, 2.55, d)
                w.box(s, z+2.61, .65, .42, .5, sand, .4)

    for i, s in enumerate([end/2]+middle+[L-end/2]):
        sash(w, s, 40.59, 2.97 if hudson else 3.45, 2.56,
             .34 if i in (0, 4) else .09, True)
    # Three folded metal oriels across the double-height order.
    for s in middle:
        b = step*.35
        ring = [w.xy(s+x, d) for x, d in
                [(-b,-.06), (-b,.35), (-.63*b,.94), (.63*b,.94), (b,.35), (b,-.06)]]
        m.prism(ring, 31.49, 39.42, iron, bottom=True)
        for j in range(2):
            z = 32.06+4.01*j
            paint = room_window("66828b", *w.pt(s, z))
            for k in (1, 2, 3):
                face = m.wall(ring[k], ring[k+1])
                face.panel(face.length/2, z, face.length-.18, 2.46, paint, .055)
                face.panel(face.length/2, z+1.25, face.length-.15, .12, iron, .12)
                if m.detail:
                    face.panel(face.length/2, z-.41, face.length, .11, shade, .08)
    for i in range(4):
        at = w.xy(end+i*step, .39)
        m.column(*at, 31.43, .31, 7.68, cream, 10 if m.detail else 6, upper=.26)
        m.column(*at, 39.11, .45, .36, sand, 10 if m.detail else 6)

    # Mouldings return around the street corner.
    for z, h, proj, paint in [(9.89,.77,.31,sand), (10.66,.34,.66,cream),
                              (30.89,.6,1.04,cream), (39.42,.65,1.08,sand),
                              (40.07,.23,.81,cream), (43.54,.65,.65,shade),
                              (44.19,.48,1.36,iron), (44.67,.53,1.54,patina),
                              (45.2,.23,1.67,metal("80aaa0"))]:
        w.box(L/2+(proj/2 if hudson else 0), z, L+(proj if hudson else 0), proj+.03,
              h, paint, (proj-.03)/2)
    if m.detail:
        for j in range(15):
            w.panel(L/2, .47+.63*j, L-.06, .075, shade, .046)
        for j in range(1,5):
            w.box(L/2, 10.89+4.04*j, L-.04, .49, .15, cream, .19)
        for j in range(22):
            s = (j+.5)*L/22
            w.box(s, 10.11, .33, .2, .33, cream, .36)
            w.box(s, 43.78, .46, .86, .41, sand, .83)
        for i in range(4):
            w.box(end+i*step, 30.29, .61, .76, .6, cream, .45)
    else:
        for j in range(1, 5):
            z = 10.89+4.04*j
            w.panel(L/2, z, L-.04, .15, cream, .435)
            ledge_top(w, L/2, z+.15, L-.04, 0, .435)


def build(m):
    m.prism(PLAN, 0, 11, stone, cap=False)
    m.prism(PLAN, 11, 45.1, brick("a96152"), cap=roof)
    street(m.wall(PLAN[5], PLAN[0]), True)
    street(m.wall(PLAN[0], PLAN[1]), False)
    for k, n in [(1, 5), (2, 4), (3, 1), (4, 4)]:
        w = m.wall(PLAN[k], PLAN[k+1])
        for j in range(9):
            if k in (1, 4) and j < 5:
                continue
            for i in range(n):
                if k==1 and i==3:
                    continue
                sash(w, (i+.5)*w.length/n, 7.43+4.04*j, 1.36, 2.44, .09, street_side=False)
        w.box(w.length/2, 45.1, w.length, .32, .51, sand, -.17)

    # Roof terrace, raised core, lights and mechanical enclosure.
    m.box(-2.63, 3.09, 45.1, 8.1, 8.02, 4.1, "928679", top="c5baa6")
    m.box(4.7, -5.06, 45.1, 12.1, 6.45, 1.9, "947c67", top="ad9275")
    for x,y,z in [(-3,8.62,45.1), (7.3,-5.94,47), (-8.2,3.5,45.1)]:
        m.box(x,y,z,3.4,1.94,.46,iron,top=glass("849a9c"))
        if m.detail:
            for i in range(5):
                m.box(x+.68*(i-2),y,z+.46,.09,1.95,.08,sand)
    for x,y,z in [(9,-3.4,47), (5,3,45.1), (-8.5,8.6,45.1)]:
        m.box(x,y,z,2.42,1.73,1.27,"b4b6ac")
        m.column(x,y,z+1.27,.63,.17,iron,10)
    # Low planting beds along the west side of the terrace.
    for x in (-7.9, -4.05):
        m.box(x,-4.96,45.1,3.51,5.8,.48,"806954",top="536149")
    if m.detail:
        for x in (-7.9, -4.05):
            for i in range(4):
                m.box(x+.48*(-1)**i, -7+i*1.34, 45.58, 2, 1.26,
                      .52+.21*(i%3), ("596343","667552")[i%2])
        for i in range(17):
            m.box(4.7,-8+i*.37,47,12,.036,.035,"806347")
        m.box(-2.63,3.09,49.2,8.3,8.22,.17,"796f63",top="b8af9c")
        m.box(-1.97,2.54,49.37,3.8,3.62,.21,"918578",top="e2d6bc")
        for i in range(10):
            m.box(-6.7+i*.81,3.09,46,.1,8.12,2.95,"766458")
    x,y = 10.12, 2.46
    m.box(x,y,45.1,3.4,3.31,3.6,"806b5a")
    m.column(x,y,48.7,1.71,3.55,"977355",16)
    for z in ([48.7,49.5,50.28,51.06,52.07] if m.detail else [48.7,52.07]):
        m.column(x,y,z,1.79,.14,iron,16)
    m.cap([(x+1.91*cos(i*pi/8),y+1.91*sin(i*pi/8)) for i in reversed(range(16))],52.25,roof)
    m.column(x,y,52.25,1.91,.89,roof,16,upper=.13)
