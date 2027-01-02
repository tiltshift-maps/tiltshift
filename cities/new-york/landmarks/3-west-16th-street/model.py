"""West Sixteenth lofts. Street is local south."""
from art import brick, glass, metal, room_window

PLACE = dict(name="3 West 16th Street", at=[-73.99324396, 40.73779817],
             angle=-29.11, group="building", view=[0, -12, 12, 20.51, 29, 26], frame=320,
             detail=65, replace=[[0, 0, 3, 4]])

stone, pale, shade = "c7baaa", "e2d7c4", "978878"
sash, iron = metal("e4e3da"), metal("302f34")
bays = (-3, 0, 3)


def build(m):
    plan = [(-5.246, -13.303), (5.254, -13.300), (5.245, 13.303), (-5.255, 13.300)]
    m.prism(plan, 0, 22.38, brick("a58570"), cap="bab6a9")
    m.box(0, -13.205, 0, 10.48, .25, 23.36, stone, bottom=False)
    front = m.wall((-5.24, -13.33), (5.24, -13.33))

    def face(x, z, w, h, color, out):
        assert min(w, h) > 0
        front.panel(x+5.24, z, w, h, color, out)

    def ledge(x, z, w, h, color, depth):
        assert min(w, h, depth) > 0
        front.box(x+5.24, z, w, depth+.04, h, color, depth/2-.02)

    def arc(x, z, w, rise, color, out):
        for i in range(8):
            a, b = i/4-1, (i+1)/4-1
            m.tri(front.pt(x+5.24, z, out),
                  front.pt(x+5.24+w*b/2, z+rise*(1-b*b), out),
                  front.pt(x+5.24+w*a/2, z+rise*(1-a*a), out), color)

    # Deep outer portals, smaller display, three individual box awnings.
    for x in bays:
        z = .08 if x else 1.46
        w = 2.18 if x else 1.88
        face(x, z, w, 3.52-z, iron, .045)
        face(x, z+.13, w-.19, 3.21-z, glass("344552"), .075)
        if x:
            face(x, z, .105, 3.3, iron, .106)
            for side in (-1, 1):
                ledge(x+side*1.21, .02, .20, 4.23, pale, .14)
                if m.detail:
                    face(x+side*1.21, .55, .055, 3.63, shade, .165)
                    face(x+side*.12, 1, .045, .43, metal("d1a367"), .135)
            ledge(x, 4.25, 2.82, .15, pale, .21)
            face(x, 3.69, 2.16, .44, shade, .05)
            face(x, 3.75, 2.04, .32, pale, .08)
        else:
            ledge(0, 3.82, 1.98, .62, pale, .125)
            face(0, 3.93, 1.7, .4, shade, .15)
            face(0, 4, 1.57, .26, stone, .18)
        ledge(x, 3.04, w+.04, .52 if x == 3 else .39, iron, .92 if x == 3 else .65)
        if x == 3:
            for level in (3.09, 3.47):
                face(x, level, w, .04, sash, .945)

    # Segmental fanlights, then four tiers of paired lights.
    for floor, z in enumerate((4.86, 8.84, 12.22, 15.60, 18.98)):
        for x in bays:
            w, h = (1.87, 1.61) if not floor else (2.42, 2.09)
            pane = room_window(("546571", "4c606c", "657681")[floor % 3], x, -13.3, z)
            face(x, z-.06, w+.16, h+.12, "695f56", .04)
            face(x, z, w, h, pane, .067)
            face(x, z, .11, h, sash, .098)
            if m.detail:
                for side in (-1, 1):
                    face(x+side*(w/2-.035), z, .07, h, sash, .102)
                face(x, z+h-.075, w, .075, sash, .125)
            ledge(x, z-.10, w+.19, .105, pale, .135)
            if not floor:
                arc(x, z+h, w+.35, .66, pale, .055)
                arc(x, z+h, w+.12, .46, shade, .08)
                arc(x, z+h, w, .37, pane, .103)
                face(x, z+h-.04, w, .09, sash, .14)

    for x in (-1.5, 1.5):
        ledge(x, 6.20, .39, .91, shade, .118)
        for z, width in ((6.3, .24), (6.6, .43), (6.96, .73)):
            ledge(x, z, width, .16, pale, .17)
    for z, w, h, depth, tint in ((7.38, 8.6, .14, .18, pale),
                                 (7.52, 8.25, .71, .08, shade),
                                 (8.23, 9.64, .15, .22, pale),
                                 (8.38, 9.82, .2, .29, shade),
                                 (8.58, 10.08, .16, .44, pale)):
        ledge(0, z, w, h, tint, depth)
    face(0, 7.60, 7.97, .53, stone, .107)
    if m.detail:
        for i in range(-30, 31):
            face(i*.156, 8.42, .079, .16, pale, .317)

    # Pier caps and recessed baluster panels. Paired swags below top lights.
    for x in (-4.5, -1.5, 1.5, 4.5):
        ledge(x, 8.75, .45, 14.85, "cec1af", .082)
        ledge(x, 22.41, .49, 1.19, stone, .175)
        ledge(x, 23.60, .53, .09, shade, .2)
        if m.detail:
            for z in (11.28, 14.66, 18.04, 21.57):
                face(x, z, .32, .5, shade, .119)
                face(x, z+.06, .24, .38, pale, .145)
    for x in bays:
        for z in (11.23, 14.61, 21.55, 23.02):
            h = .54 if z < 23 else .27
            face(x, z, 2.5, h, shade, .058)
            ledge(x, z+h, 2.52, .073, pale, .134)
            if m.detail:
                for i in range(-8, 9):
                    face(x+i*.144, z+.04, .087, h-.04, stone, .084)
        face(x, 18.01, 2.5, .63, shade, .056)
        for mid in (x-.61, x+.61):
            for i in range(6):
                def point(j, dz):
                    return front.pt(5.24+mid+(j-3)*.2, 18.16+.036*(j-3)**2+dz, .1)
                m.quad(point(i, 0), point(i+1, 0), point(i+1, .115), point(i, .115), pale)

    back = m.wall((5.245, 13.303), (-5.255, 13.3))
    for z in (4.86, 8.84, 12.22, 15.6, 18.98):
        for s in (1.33, 3.74, 6.76, 9.17):
            back.panel(s, z, 1.62, 2, iron)
            back.panel(s, z+.08, 1.46, 1.84, room_window("485966", *back.pt(s, z)), .063)
            if m.detail:
                back.panel(s, z+.97, 1.5, .07, iron, .09)
                back.box(s, z-.11, 1.8, .23, .11, stone, .04)

    # Roof terrace and east stair/elevator house.
    for x in (-5.12, 5.12):
        m.box(x, 0, 22.38, .21, 26.1, 1.06, stone, top=pale)
    m.box(0, 13.16, 22.38, 10.43, .22, 1.06, stone, top=pale)
    m.box(2.33, .74, 22.38, 5.38, 5.04, 5.63, "847e78")
    m.box(2.33, .74, 28.01, 5.52, 5.19, .19, iron, top="aaa8a0")
    m.box(.92, -1.82, 22.38, 1.28, .13, 2.39, iron)
    m.box(.92, -1.903, 23.27, 1.03, .06, 1.33, glass("59717a"))
    m.box(0, -7.51, 22.38, 9.86, 10.83, .09, "d8c9b4")
    if m.detail:
        for i in range(1, 12):
            m.box(0, -12.93+i*.9, 22.45, 9.84, .032, .042, "b4a895")
        for i in range(-4, 5):
            m.box(i, -7.51, 22.45, .032, 10.8, .065, "b4a895")
        for i in range(6):
            m.box(3.64, -1.81, 25.4+i*.15, 1.84, .13, .082, iron)
    for x, y in ((-4, -2), (-4, 6), (3.85, 10)):
        m.column(x, y, 22.38, .26, .82, iron, 8)
        m.column(x, y, 23.2, .37, .13, stone, 8)
