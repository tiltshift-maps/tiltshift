"""The middle house of the former Moran's row. Local +Y goes into the lot."""
from art import brick, glass, metal, room_window

PLACE = dict(name="148 Tenth Avenue", group="building",
             at=[-74.00557795, 40.74529102], angle=-119,
             replace=[[0, 0, 2, 2]], frame=320, view=[0, -10, 8.2, 20.8, 49, 88])

IRON = metal("303036")
TRIM = "a59f98"
CROWN = metal("674c43")
EDGE = metal("957468")


def escape(m, f):
    def bar(x, z, d, u, v, e, r=.022):
        m.beam(f.pt(x, z, d), f.pt(u, v, e), r, IRON, 4)

    for level in range(4):
        z = 4.18 + 3.02 * level
        f.box(3.05, z, 4.49, 1.25, .11, IRON, .67)
        f.box(3.05, z+1.09, 4.49, .065, .065, IRON, 1.26)
        for x in (.84, 5.26):
            f.box(x, z+1.09, .065, 1.22, .065, IRON, .67)
            bar(x, z-.77, .04, x, z, 1.21, .049)
            if m.detail:
                for i in range(7):
                    d = .11 + .16*i
                    bar(x, z+.1, d, x, z+1.1, d)
        count = 28 if m.detail else 8
        for i in range(count+1):
            x = .84 + 4.42*i/count
            bar(x, z+.1, 1.26, x, z+1.1, 1.26, .018 if m.detail else .03)
        if level:
            for d in (.39, 1.03):
                bar(2.2, z, d, 3.94, z-2.94, d, .067)
                if m.detail:
                    bar(2.2, z+.76, d, 3.94, z-2.18, d)
            if m.detail:
                for i in range(1, 14):
                    f.box(2.2+.124*i, z-.21*i, .2, .68, .046, IRON, .71)
    for x in (5.32, 5.83):
        bar(x, 3.45, .65, x, 6.7, .65, .037)
    for i in range(11):
        bar(5.32, 3.57+i*.29, .65, 5.83, 3.57+i*.29, .65)


def build(m):
    w, d = 7.656, 21.59
    ring = [(-w/2, -d/2), (w/2, -d/2), (w/2, d/2), (-w/2, d/2)]
    f, back = m.wall(*ring[:2]), m.wall(*ring[2:])
    m.prism(ring, 0, 3.85, brick("323236"), cap=False)
    m.prism(ring, 3.85, 16.48, brick("cecac6"), cap="d5cfc4")

    # Display glass, narrow glazed leaf and dark vestibule below the fascia.
    f.box(w/2, 3.45, w, .27, .26, IRON, .1)
    f.box(w/2, 3.77, w, .46, .13, metal("494244"), .18)
    for x, width, z in ((1.53, 2.68, .39), (3.84, 1.41, .12), (6.42, 1.94, .06)):
        f.panel(x, z, width, 2.94-z, "15171c")
        f.panel(x, z+.12, width-.23, 2.66-z, glass("546065" if x < 5 else "283036"), .07)
        f.box(x, z-.055, width+.12, .24, .09, "68615c", .09)
        if m.detail:
            for edge in (-1, 1):
                f.box(x+edge*width/2, z, .082, .12, 2.94-z, IRON, .09)
            if x > 3:
                f.box(x, z, .083, .11, 2.8-z, IRON, .1)
                f.box(x+.14, .93, .038, .085, .53, metal("ceaf7a"), .19)
                f.panel(x, 2.31, width, .09, IRON, .14)

    for wall in (f, back):
        for floor in range(4):
            z = 4.51 + 3.02*floor
            if wall is f:
                wall.panel(w/2, z+1.57, w, .21, TRIM, .024)
            for index, x in enumerate((1.02, 2.87, 4.79, 6.64)):
                pane = room_window("53616b", *wall.pt(x, z))
                wall.panel(x, z-.04, 1.14, 1.94, "564e49", .055)
                wall.panel(x, z+.035, 1, 1.76, pane, .081)
                wall.box(x, z-.13, 1.26, .22, .105, TRIM, .075)
                wall.box(x, z+1.85, 1.26, .17, .25, TRIM, .065)
                if m.detail:
                    wall.panel(x, z+.86, 1.04, .067, "d8d4cd", .116)
                    for side in (-.49, .49):
                        wall.panel(x+side, z, .04, 1.83, "dbd7cf", .113)
                    if wall is f and (index == 3 or (index == 0 and floor > 0)):
                        wall.box(x, z, .76, .39, .39, "e1ded6", .24)
                        wall.panel(x, z+.048, .63, .27, "585959", .45)
                        for k in range(3):
                            wall.panel(x, z+.09+k*.075, .62, .018, TRIM, .46)
    escape(m, f)
    for z, depth, h, paint in ((15.75,.28,.1,EDGE), (15.85,.2,.74,CROWN),
                               (16.54,.61,.15,EDGE), (16.69,.78,.12,CROWN)):
        f.box(w/2, z, w, depth, h, paint, depth/2)
    for i in range(9):
        x = .17+i*.914
        f.box(x, 15.85, .17, .39, .71, CROWN, .23)
        if m.detail:
            f.box(x, 16.31, .24, .57, .21, EDGE, .31)
            f.box(x, 16.04, .21, .16, .19, EDGE, .45)
            if i < 8:
                m.beam(f.pt(x+.457, 16.16, .21), f.pt(x+.457, 16.16, .29), .116, EDGE, 8)

    # Pale membrane, low copings and a dark raised roof light.
    for x in (-3.74, 3.74):
        m.box(x, 0, 16.48, .17, d, .24, "beb5a9")
    back.box(w/2, 16.48, w-.36, .18, .24, "b5afa8", -.09)
    m.box(.12, 4.85, 16.48, 2.78, 3.21, .27, IRON)
    m.box(.12, 4.85, 16.75, 2.56, 3, .06, glass("625e57"))
    if m.detail:
        for x in (-.54, .12, .78):
            m.box(x, 4.85, 16.81, .05, 3, .045, IRON)
    for x,y in ((-3.14,-7.68), (-3.14,.56), (3.12, 6.44), (3.12, 8.1)):
        m.box(x,y,16.48, .74,1.19,.74, brick("978576"))
        m.box(x,y,17.22, .85,1.28,.11, "dbd3c5")
    m.box(-.83,.26,16.48,1.52,1.25,.65,metal("998f80"))
    m.box(-.83,.26,17.13,1.68,1.36,.1,metal("bbb6ae"))
