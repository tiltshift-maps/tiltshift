"""No. 6, south side of West 28th. Facade stations increase westward."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="6 West 28th Street", group="building",
             at=[-73.98810293, 40.7447959], angle=-29.04,
             replace=[[0, 0, 2, 2]], view=[.24, 12.3, 8.3, 20.96, 31, -164],
             frame=320)

PLAN = [(-3.595, -15.39), (2.525, -15.39), (2.525, -4.83),
        (4.075, -4.83), (4.07, 13.92), (-3.59, 13.92)]


def build(m):
    terra, sand, edge = "d69c7d", "bd8769", "ebc29a"
    walnut, bronze, shadow = "825341", "a77358", "503832"
    sash, cream = metal("493b38"), "efe4cc"
    m.prism(PLAN, 0, 18.03, brick("a17a66"), cap="c8c4b8")
    f = m.wall(PLAN[4], PLAN[5])
    f.panel(3.83, 0, 7.66, 18.03, terra, .015)

    def relief(s, z, width, height, projection, paint):
        assert min(width, height, projection) > 0
        f.box(s, z, width, projection, height, paint, projection/2)

    def ledge(z, h, depth, paint):
        relief(3.83, z, 7.64, h, depth, paint)

    # Black stair entrance and separate, pale restaurant joinery.
    relief(1.04, 0, 2.02, 3.93, .065, metal("262329"))
    relief(4.84, 0, 5.58, 3.93, .065, cream)
    for s, z, w, h in [(1.04, .18, 1.28, 2.49), (1.04, 2.85, 1.35, .84),
                       (3.01, .52, 1.66, 2.3), (4.55, .16, .84, 2.16),
                       (5.18, .16, .23, 2.16), (4.72, 2.46, 1.31, .36),
                       (6.47, .52, 1.86, 2.3)]:
        pane = room_window("64818a", *f.pt(s, z)) if w > 1.5 else glass("344453")
        f.panel(s, z, w, h, pane, .09)
    for s in (2.62, 3.51, 6.13, 7.02):
        f.panel(s, 3.01, .77, .75, glass("736f65"), .095)
    if m.detail:
        f.panel(4.82, 3.01, 1.72, .75, "c9bca4", .09)
        for s in (1.53, 4.88):
            relief(s, .87, .05, .68, .165, metal("c49763"))
        for s in (3.01, 6.47):
            f.panel(s, .12, 1.55, .29, "d6ccb6", .1)

    # Projecting shop window with a miniature pointed arcade.
    ledge(3.93, .55, .21, walnut)
    ledge(4.48, .16, .48, bronze)
    ledge(4.64, .1, .53, sand)
    relief(3.83, 4.74, 7.42, 3.41, .25, bronze)
    for s, w, count in ((1.36, 1.75, 5), (3.83, 2.88, 9), (6.30, 1.75, 5)):
        tint = room_window("435465", *f.pt(s, 4.89))
        f.panel(s, 4.89, w, 2.23, tint, .275)
        if s < 5:
            relief(s, 4.89, .075, 2.23, .32, walnut)
        if s < 2:
            f.panel(s, 6, w, .065, bronze, .34)
        for j in range(count):
            x = s + w*((j+.5)/count-.5)
            r = w/(2*count)-.025
            tint = glass("38414a")
            f.panel(x, 7.31, 2*r, .47, tint, .28)
            m.tri(f.pt(x-r, 7.78, .28), f.pt(x+r, 7.78, .28),
                  f.pt(x, 7.92, .28), tint)
    if m.detail:
        for s in (.34, 2.31, 5.35, 7.32):
            relief(s, 4.76, .105, 3.36, .335, sand)
        relief(3.83, 7.17, 7, .075, .365, walnut)
        for j in range(49):
            f.panel(.23+.15*j, 4.04, .055, .31, shadow, .23)
    ledge(8.15, .22, .31, walnut)
    ledge(8.37, .13, .48, bronze)
    ledge(8.5, .09, .53, sand)

    # Two hooded lintels below the round heads. Each light shares its
    # room's material across the spring line.
    for s in (1.87, 5.49):
        for z in (9.12, 13.38):
            relief(s, z-.16, 2.25, .16, .33, walnut)
            relief(s, z, 2.32, .085, .38, sand)
            for side in (-1, 1):
                relief(s+side*.91, z-.31, .26, .15, .22, bronze)
        f.panel(s, 9.205, 2.02, 2.95, walnut, .045)
        f.panel(s, 9.29, 1.49, 2.55, room_window("4d606b", *f.pt(s, 9.29)), .075)
        for side in (-1, 1):
            x = s+side*.9
            relief(x, 9.21, .24, 2.94, .14, sand)
            relief(x, 11.38, .19, .77, .255, bronze)
            if m.detail:
                f.panel(x, 9.36, .125, 1.86, terra, .155)
                relief(x, 11.61, .215, .145, .315, edge)
                relief(x, 12, .23, .15, .34, sand)
        for k, paint in enumerate((walnut, bronze, sand)):
            relief(s, 12.15+k*.115, 2.34+.14*k, .115, .28+.095*k, paint)
        for r, out, paint in ((1.065, .04, bronze), (.99, .065, edge),
                              (.94, .085, sand), (.805, .11, sash),
                              (.73, .13, room_window("526876", *f.pt(s, 13.465)))):
            f.arch(s, 13.465, 2*r, 1.39+r, paint, out, 20 if m.detail else 10)
        m.quad(f.pt(s-.135, 15.61, .17), f.pt(s+.135, 15.61, .17),
               f.pt(s+.225, 16.02, .17), f.pt(s-.225, 16.02, .17), cream)
        for z, h, cross in ((9.29, 2.55, 10.51), (13.465, 2.11, 14.44)):
            f.panel(s, cross, 1.49, .07, sash, .155)
            if m.detail:
                f.panel(s, z, .055, h, sash, .18)
        if m.detail:
            for side in (-1, 1):
                relief(s+side*1.055, 14.64, .125, .31, .15, bronze)
            f.panel(s, 11.92, 1.48, .12, sand, .1)

    # Rosette frieze, small dentils and deep modillions.
    ledge(16.28, .14, .14, bronze)
    ledge(16.42, .36, .11, shadow)
    ledge(16.78, .12, .22, sand)
    ledge(16.9, .31, .16, walnut)
    ledge(17.21, .13, .285, bronze)
    ledge(17.34, .46, .19, walnut)
    ledge(17.8, .23, .62, bronze)
    ledge(18.03, .105, .68, metal("63524b"))
    for j in range(15):
        relief(.33+j*.5, 17.36, .205, .44, .51, sand)
    if m.detail:
        for j in range(63):
            relief(.11+.12*j, 16.93, .065, .25, .24, sand)
        for j in range(25):
            x = .23+.3*j
            for i in range(10):
                def point(k, r):
                    a = k*pi/5
                    return f.pt(x+r*cos(a), 16.60+r*sin(a), .14)
                m.quad(point(i, .14), point(i+1, .14),
                       point(i+1, .092), point(i, .092), bronze)
            f.panel(x, 16.56, .08, .08, sand, .15)
        for j in range(19):
            f.arch(.23+.4*j, 8.59, .29 if j in (0, 5, 13, 18) else .15,
                   .29 if j in (0, 5, 13, 18) else .16, bronze, .19)

    # Narrow rear wing and the court alongside it.
    for a, b, bays in [(0, 1, 3), (1, 2, 4)]:
        wall = m.wall(PLAN[a], PLAN[b])
        for z in (1.05, 5.23, 9.53, 13.69):
            for i in range(bays):
                s = wall.length*(i+.5)/bays
                wall.panel(s, z, 1.12, 2, room_window("485663", *wall.pt(s, z)), .04)
                if m.detail:
                    wall.box(s, z-.1, 1.31, .18, .1, "b9a088")
                    wall.panel(s, z+.97, 1.12, .07, sash, .075)
                    wall.panel(s, z+2, 1.28, .18, walnut, .06)

    # Light membrane, curbs around the dogleg, roof access and dark rooflights.
    for i, a in enumerate(PLAN):
        w = m.wall(a, PLAN[(i+1)%6])
        w.box(w.length/2, 18.03, w.length, .14, .31, "aba090", -.07)
    m.box(3.56, 11.95, 18.03, .58, 1.35, 1.24, sand)
    m.box(3.56, 11.95, 19.27, .68, 1.45, .15, edge)
    m.box(1.69, 2.7, 18.03, 2.53, 5.85, 1.96, "aba397")
    m.box(1.69, 2.7, 19.99, 2.71, 6.03, .16, "ded9c9")
    for x, y, width, depth in [(-1.58, 3.3, 3.26, 4.03), (1, -2.57, 2.51, 3.35)]:
        m.box(x, y, 18.03, width, depth, .39, "8e8c86")
        m.box(x, y, 18.42, width-.23, depth-.23, .12, glass("414d55"))
        if m.detail:
            for dx in (-.43, .43):
                m.box(x+dx, y, 18.54, .055, depth-.22, .05, "928f85")
    for y in (-8.8, -11.6):
        m.box(-1.68, y, 18.03, 1.54, 1.85, .84, metal("96948a"))
        if m.detail:
            m.column(-1.68, y, 18.87, .56, .1, metal("45474a"))
            m.column(-1.68, y, 18.97, .17, .05, metal("858785"))
