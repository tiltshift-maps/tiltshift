"""East 22nd Street loft. Local positive Y faces the street."""
from math import cos, sin, pi
from art import ashlar, brick, metal, glass, room_window

PLACE = dict(name="26 East 22nd Street", group="building",
             at=[-73.9882457, 40.73987905], angle=-29.438366,
             replace=[[0, 0, 2, 2]], view=[0, 6, 22, 19.31, 34, -169])

limestone = ashlar("dfd3ba")
buff = brick("c4ac8b")
trim = "eddfc4"
shadow = "8e7762"
iron = metal("453b37")
copper = metal("49877a")
slate = metal("536467")


def build(m):
    w, d = 4.726, 14.607
    m.box(0, 0, 0, 2*w, 2*d, 35.58, brick("a18370"), top="d1ccc0", bottom=False)
    f = m.wall((0, d), (-w, d))
    rear = m.wall((0, -d), (w, -d))
    f.panel(0, 0, 2*w, 12.95, limestone)
    f.panel(0, 12.95, 2*w, 22.63, buff)

    def ledge(z, h, out, tint, span=9.45):
        f.box(0, z, span, out, h, tint, out/2+.015)

    # Double-height portal, narrow lobby door on the viewer's left.
    for s in (-4.22, 4.22):
        f.box(s, 0, 1, .29, 8.34, limestone, .16)
        f.box(s, 0, 1.01, .44, .66, shadow, .24)
        if m.detail:
            f.box(s, .68, .72, .1, 7.23, trim, .34)
            for z in (.66, 7.92, 8.12):
                f.box(s, z, 1, .45, .14, trim, .23)
    f.panel(0, 0, 7.5, 7.98, iron, .07)
    for s in (-2.97, -1.28, .65, 2.57):
        f.panel(s, .28, 1.21 if s < -2 else 1.74, 3.06, glass("455356"), .12)
        if m.detail:
            f.box(s, 2.56, 1.4 if s < -2 else 1.9, .1, .11, iron, .18)
            f.panel(s, .1, 1.28 if s < -2 else 1.82, .39, iron, .2)
    for s in (-3.66, -2.25):
        f.box(s, 0, .17, .27, 3.55, metal("a67842"), .25)
    f.box(-2.96, 3.17, 1.57, .3, .33, metal("916537"), .26)
    f.box(.72, 2.79, 5.87, 1.08, .48, "583539", .59)
    ledge(3.58, .78, .25, metal("745644"), 7.46)
    if m.detail:
        for s in (-2.52, 0, 2.52):
            f.panel(s, 3.7, 2.32, .51, "a3845f", .29)
            f.panel(s, 3.78, 2.14, .35, iron, .32)
        ledge(4.3, .12, .39, "aa865c", 7.5)

    # Loft sashes sit behind the projecting masonry piers and sill courses.
    def sash(s, z, width, height, arch=False):
        pane = room_window("526677", *f.pt(s, z))
        opening = f.arch if arch else f.panel
        opening(s, z, width, height, iron, .085)
        opening(s, z+.11, width-.22, height-.22, pane, .125)
        if m.detail:
            f.panel(s, z+height*.52, width, .09, iron, .16)
            f.box(s, z-.12, width+.17, .29, .13, trim, .18)
            if width > 2:
                f.panel(s, z, .13, height, iron, .17)

    for z, height in ((4.45, 3.38), (8.99, 3.24)):
        for s in (-3, 0, 3):
            sash(s, z, 3.21 if not s else 1.38, height)
    for z, h, out, tint in ((8.04, .37, .37, shadow), (8.41, .26, .55, trim),
                            (8.67, .13, .32, limestone), (12.59, .24, .32, shadow),
                            (12.83, .25, .45, trim)):
        ledge(z, h, out, tint)
    bays = (-3.03, -1.01, 1.01, 3.03)
    for i, z in enumerate((13.56, 17.23, 20.9, 24.57, 28.24, 32.18)):
        for s in bays:
            sash(s, z, 1.55, 2.76 if i == 4 else 2.61, i == 4)
        if i < 4:
            ledge(z+2.88, .21, .24, limestone, 8.27)
            if m.detail:
                ledge(z+2.78, .1, .19, shadow, 8.24)
    for s in (-4.39, 4.39):
        f.box(s, 13.08, .65, .25, 18.36, limestone, .15)
        if m.detail:
            for z in (13.11, 27.57, 31.08):
                f.box(s, z, .66, .38, .24, trim, .2)

    # Voussoirs and keystones over the penultimate floor.
    if m.detail:
        for s in bays:
            def arc(j, r):
                a = j*pi/9
                return f.pt(s+r*cos(a), 30.225+r*sin(a), .215)
            for j in range(9):
                radius = 1.08 if j == 4 else .98
                m.quad(arc(j, .78), arc(j, radius), arc(j+1, radius),
                       arc(j+1, .78), trim if j % 2 == 0 else limestone)
        for s in (-4.04, -2.02, 0, 2.02, 4.04):
            f.box(s, 30.08, .48, .28, .19, trim, .17)
            f.box(s, 31.91, .39, .21, 3.05, limestone, .16)
            for j in range(5):
                f.panel(s, 32.2+j*.54, .23, .29, shadow, .29)
                f.panel(s, 32.26+j*.54, .14, .17, trim, .33)
    ledge(31.43, .32, .36, limestone)
    ledge(31.75, .15, .52, trim)
    ledge(34.96, .62, .46, copper)
    ledge(35.58, .32, 1.09, metal("32685e"))
    ledge(35.9, .16, 1.23, copper)
    if m.detail:
        for i in range(17):
            f.box((i-8)*.55, 35.2, .19, .54, .38, metal("70a697"), .68)
        ledge(34.91, .1, .54, copper)
        ledge(35.79, .08, 1.16, metal("81afa0"))

    for i, z in enumerate((.7, 4.81, 9.18, 13.56, 17.23, 20.9, 24.57, 28.24, 32.18)):
        for s in (-3.18, -1.09, 1.09, 3.18):
            rear.panel(s, z, 1.47, 2.39, room_window("465661", *rear.pt(s, z)), .06)
            if m.detail:
                rear.box(s, z-.13, 1.64, .22, .13, "c3b49f", .08)
                rear.panel(s, z+1.15, 1.48, .09, iron, .11)

    # Registered stepped east headhouse, pale coping and a hipped skylight.
    for x in (-4.62, 4.62):
        m.box(x, 0, 35.58, .21, 29.2, .25, "b7ae9f")
    m.box(0, -14.49, 35.58, 9, .23, .26, "baab97")
    m.prism([(1.12, 1), (w, 1), (w, 9.78), (1.46, 9.78),
             (1.46, 5.65), (1.12, 5.65)], 35.58, 38, brick("877466"), cap=slate)
    m.box(0, -2.64, 35.58, 3.64, 3.94, .32, slate)
    peak = (0, -2.64, 37.16)
    corners = [(-1.76,-4.55,35.9), (1.76,-4.55,35.9),
               (1.76,-.73,35.9), (-1.76,-.73,35.9)]
    for i, a in enumerate(corners):
        m.tri(a, corners[(i+1)%4], peak, glass("899699"))
        if m.detail:
            m.beam(a, peak, .065, slate)
    if m.detail:
        for y in (2.4, 4.17, 7.64):
            m.box(1.12 if y < 5 else 1.46, y, 36, .12, 1.15, 1.55, iron)
        for y in (2, 8.5):
            m.box(3.5, y, 38, 1.14, 1, .31, "969993")
            m.column(3.5, y, 38.31, .38, .1, slate)
        for y in (-12.7, -10.1):
            m.box(3.4, y, 35.58, 1.22, 1.68, .71, slate)
            m.box(3.4, y, 36.29, 1.3, 1.75, .1, "aaa99f")

    # Rear water tower on a braced frame.
    x, y = -2.59, -12.26
    for dx in (-.93, .93):
        for dy in (-.93, .93):
            m.box(x+dx, y+dy, 35.58, .18, .18, 2.08, iron)
            if m.detail:
                m.beam((x+dx, y+dy, 35.66), (x-dx, y+dy, 37.61), .06, iron)
    m.box(x, y, 37.66, 3.07, 3.07, .19, iron)
    m.column(x, y, 37.85, 1.51, 3.36, "997457", 16)
    if m.detail:
        for i in range(6):
            m.column(x, y, 38.03+.57*i, 1.55, .07, iron, 16, cap=False)
    m.column(x, y, 41.21, 1.65, .74, "b99976", 16, upper=0)
