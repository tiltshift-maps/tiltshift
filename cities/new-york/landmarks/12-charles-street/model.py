"""The Alpha, south side of Charles Street. Local +Y points to the street."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="The Alpha · 12 Charles Street", at=[-74.0009546, 40.73505126],
             angle=10.95, group="building", replace=[[0, 0, 2, 2]],
             view=[-.5, 7.5, 11.6, 20, 48, 155])

# Clockwise starting at the eastern return of the street wing.
PLAN = [(5.45, 4.19), (3.61, 4.18), (3.61, 2.66), (4.21, 2.66),
        (4.21, -13.77), (-3.56, -13.77), (-3.57, 2.66), (-4.24, 4.40),
        (-6.44, 4.39), (-6.45, 11.43), (5.45, 11.43)]
IRON = metal("302f34")
BUFF = "dec199"
LIGHT = "f2d9b5"
SHADE = "ad8464"
SASH = "51403b"
MID = 5.95


def build(m):
    m.prism(PLAN[::-1], 0, 21.35, brick("a76d54"), cap="d4d1c3")
    front = m.wall(PLAN[10], PLAN[9])
    # Distinct face brick and channelled limestone over the common brick core.
    front.box(MID, 0, 11.88, .12, .88, brick("854839"), .05)
    for i in range(9):
        front.box(MID, .88 + i*.41, 11.88, .16, .385, "dfc5a6", .07)
    front.box(MID, 4.57, 11.88, .09, 3.28, brick("c58c66"), .04)
    front.box(MID, 7.85, 11.88, .09, 12.7, brick("d6a67e"), .04)
    for z in (4.48, 7.74, 17.53):
        front.box(MID, z, 11.9, .28, .19, BUFF, .13)
        if m.detail:
            front.box(MID, z+.19, 11.9, .36, .07, LIGHT, .17)
    for level, z in enumerate((1.48, 5.1, 8.49, 11.79, 15.09, 18.34)):
        for bay, s in enumerate((.98, 2.87, 4.96, 6.94, 9.03, 10.92)):
            if not level and bay in (2, 3):
                continue
            opening(m, front, s, z, level)
        for a, b, bays in (
            (5, 4, (1.04, 2.86, 4.91, 6.73)),
            (4, 3, (1.2, 3.2, 6.6, 8.35, 12.5, 14.75)),
            (6, 5, (1.6, 3.45, 6.55, 8.65, 13.25, 15.25)),
        ):
            wall = m.wall(PLAN[a], PLAN[b])
            for s in bays:
                if m.detail:
                    wall.box(s, z, 1.15, .08, 1.94, SASH, .03)
                else:
                    wall.panel(s, z, 1.15, 1.94, SASH, .06)
                wall.panel(s, z+.09, .99, 1.75, room_window("607481", *wall.pt(s, z)), .093)
                if m.detail:
                    wall.box(s, z-.1, 1.32, .22, .11, "c59e7c", .1)
                    wall.panel(s, z+.93, 1, .07, SASH, .12)
    portico(m, front)
    escape(m, front)
    roof(m, front)


def opening(m, w, s, z, level):
    h = 2.23 if level < 2 else 1.94
    w.box(s, z, 1.31, .21, h, SASH, .115)
    w.panel(s, z+.1, 1.11, h-.2, room_window("577181", *w.pt(s, z)), .25)
    w.panel(s, z+h*.5, 1.14, .085, SASH, .275)
    w.box(s, z-.13, 1.54, .35, .13, LIGHT, .17)
    if level:
        w.box(s, z+h, 1.55, .29, .23, BUFF, .14)
        if m.detail:
            w.box(s, z+h+.23, 1.69, .4, .09, LIGHT, .19)
            if level == 1:
                for side in (-1, 1):
                    w.box(s+side*.713, z, .115, .22, h, BUFF, .115)
            for dx in (-.42, 0, .42):
                w.box(s+dx, z+h+.04, .15, .08, .15, LIGHT, .31)
    if level == 2:
        base = z+h+.32
        w.model.tri(w.pt(s-.84, base, .28), w.pt(s+.84, base, .28),
                    w.pt(s, base+.38, .28), SHADE)
        for sign in (-1, 1):
            m.beam(w.pt(s+sign*.86, base, .31), w.pt(s, base+.38, .31), .08, LIGHT)
    if level in (0, 5):
        w.box(s, z+h-.08, .32, .38, .44, BUFF, .18)
        if m.detail:
            w.box(s, z+h+.25, .43, .44, .12, LIGHT, .215)


def portico(m, w):
    w.box(MID, .8, 2.48, .22, 3.19, "583027", .14)
    for sign in (-1, 1):
        s = MID + sign*.54
        w.panel(s, 1.58, .81, 1.72, glass("403c3b"), .28)
        w.panel(s, 3.42, .84, .42, glass("625043"), .28)
        if m.detail:
            w.box(s, 1.05, .77, .06, .41, "864631", .266)
            w.box(MID+sign*.12, 1.7, .055, .12, .47, BUFF, .31)
    for i in range(5):
        w.box(MID, i*.18, 3.71, 2.41-i*.30, .18, "c4af99", (2.41-i*.30)/2)
    for side in (-1, 1):
        s = MID+side*1.51
        w.box(s, .9, .78, .78, .75, BUFF, .98)
        w.box(s, 1.65, .85, .85, .14, LIGHT, .98)
        m.column(*w.xy(s, .98), 1.79, .282, 2.05, "ecd3ac", 12, upper=.235)
        w.box(s, 3.84, .71, .72, .19, BUFF, .98)
        if m.detail:
            for dx in (-.24, .24):
                m.beam(w.pt(s+dx, 3.88, 1.18), w.pt(s+dx, 3.88, 1.4), .119, LIGHT, 9)
            for z in (1.79, 3.73):
                m.column(*w.xy(s, .98), z, .315, .11, LIGHT)
        # Wrought iron area fence flanking the steps.
        for z in (.24, 1.43):
            m.wire(w.pt(MID+side*1.9, z, 1.55), w.pt(MID+side*5.88, z, 1.55), .043, IRON)
        n = 25 if m.detail else 9
        for k in range(n+1):
            post = MID+side*(1.9+3.98*k/n)
            m.wire(w.pt(post, 0, 1.55), w.pt(post, 1.6, 1.55), .023, IRON)
    for z, width, height, paint in ((4.03, 4.11, .15, LIGHT), (4.18, 4, .46, BUFF),
                                    (4.64, 4.24, .16, LIGHT)):
        w.box(MID, z, width, 1.55, height, paint, .775)
    if m.detail:
        for j in range(-5, 6):
            s = MID+j*.33
            m.beam(w.pt(s, 4.41, 1.53), w.pt(s, 4.41, 1.61), .12, LIGHT, 8)


def escape(m, w):
    def rod(x, y, z, u, v, h, radius=.026):
        m.wire(w.pt(MID+x, z, y), w.pt(MID+u, h, v), radius, IRON)

    for i, z in enumerate((4.8, 8.19, 11.49, 14.79, 18.04)):
        if i:
            w.box(MID, z-.12, 4.22, 1.5, .12, IRON, .75)
        rod(-2.06, 1.49, z+1, 2.06, 1.49, z+1, .046)
        n = 24 if m.detail else 8
        for j in range(n+1):
            x = -2.06+4.12*j/n
            rod(x, 1.49, z-.05, x, 1.49, z+1)
            if m.detail and j % 4 == 2:
                for d in (-1, 1):
                    rod(x, 1.49, z+.18, x+d*.32, 1.49, z+.51)
                    rod(x, 1.49, z+.85, x+d*.32, 1.49, z+.51)
        for x in (-2.06, 2.06):
            rod(x, 0, z+1, x, 1.49, z+1, .04)
            rod(x, .72, z, x, .72, z+1)
        if i < 4:
            rise = (3.39, 3.3, 3.3, 3.25)[i]
            for y in (.59, 1.28):
                m.beam(w.pt(MID+1.24, z, y), w.pt(MID-1.24, z+rise, y), .074, IRON, 4)
                rod(1.24, y, z+.83, -1.24, y, z+rise+.83, .035)
                for t in (0, .5, 1):
                    x, h = 1.24-2.48*t, z+rise*t
                    rod(x, y, h, x, y, h+.83)
            for j in range(1, 15 if m.detail else 8):
                t = j/(15 if m.detail else 8)
                rod(1.24-2.48*t, .59, z+rise*t, 1.24-2.48*t, 1.28, z+rise*t, .042)
    for x in (1.47, 1.96):
        rod(x, 1.55, 3.84, x, 1.55, 9.19, .045)
    for j in range(17):
        rod(1.47, 1.55, 3.9+j*.32, 1.96, 1.55, 3.9+j*.32)


def roof(m, w):
    bronze = metal("494444")
    for z, depth, height in ((20.55, .36, .18), (20.73, .22, .62),
                             (21.35, .62, .23), (21.58, .76, .22)):
        w.box(MID, z, 11.9, depth, height, bronze, depth/2-.03)
    for j in range(13):
        w.box(.37+.93*j, 20.8, .32, .39, .55, metal("60554e"), .375)
        if m.detail:
            w.box(.37+.93*j, 21.19, .43, .48, .16, bronze, .405)
    for wall in m.walls(PLAN[::-1]):
        wall.box(wall.length/2, 21.35, wall.length, .16, .45, "beac98", -.08)
    # Two CityGML levels, registered against the footprint's east notch.
    m.box(1.79, -.93, 21.35, 4.84, 2.70, 2.75, brick("946552"), top="625d58")
    m.prism([(-.76, .42), (4.21, .42), (4.21, 2.66), (3.61, 2.66),
             (3.61, 3.31), (-.76, 3.31)], 21.35, 25.9, brick("986c5c"), cap="88817a")
    if m.detail:
        for j in range(6):
            m.box(.45, 3.35, 23.43+j*.13, 1.34, .12, .075, bronze)
        for y in (-12.2, -9.7, -7.2, -4.7):
            m.box(.32, y, 21.35, 7.33, .045, .03, "b7b6ab")
    for y in (-10.4, -6.2, -.7):
        m.column(-2.72, y, 21.35, .14, .5, bronze, 7)
