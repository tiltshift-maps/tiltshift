"""Seven-bay iron front under a silver extension, East 13th Street."""
from art import brick, glass, metal, room_window

X, Y = 5.661, 8.147
PLACE = dict(name="39 East 13th Street", group="building",
             at=[-73.99185084, 40.73454706], angle=-29.77568,
             replace=[[0, 0, 1, 1]],
             frame=354, view=[0, -6, 13.5, 19.97, 50, 81])

iron = metal("413d3c")
edge = metal("655d56")
silver = metal("c5d2d6")
slate = metal("657580")
roof = "827f79"


def build(m):
    # Registered roof boundaries, snapped to the four photogrammetric edges.
    front = [(-X, -Y), (X, -Y)]
    rear = [(X, Y), (-X, Y)]
    well = [(-X, 6.06), (-.92, 6.06), (-.92, 3.14)]
    m.prism(front + rear, 0, 14, brick("876254"), cap=roof)
    m.prism(front + rear + well + [(-X, 3.14)], 14, 22.2, "958c81", cap="655c53")
    m.prism(front + rear + well + [(-3.33, 3.14), (-3.33, -6.61),
                                  (-X, -6.61)], 22.2, 26.3, "a8aeb0", cap=roof)
    plant = [(.33, -3.12), (X, -3.12)] + rear + [
        (-X, 6.06), (.26, 6.06), (.26, 4.04), (1.74, 4.04),
        (1.74, -.16), (.33, -.16)]
    m.prism(plant, 26.3, 29.6, "aaa79e", cap="9b9890")
    for x, y, z, w, d in [(2.7, -1.6, 29.6, 1.7, 1.05),
                           (-2.8, 7.1, 29.6, .72, .75),
                           (-1.8, 2, 26.3, 1.38, 1.8)]:
        m.box(x, y, z, w, d, .32 if m.detail else .36, slate, top="c5c1b5", bottom=False)
        if m.detail:
            for i in range(4):
                m.box(x, y+(i-1.5)*d/5, z+.32, w*.77, .07, .04, slate, bottom=False)
    if m.detail:
        for i, a in enumerate(plant):
            b = plant[(i+1) % len(plant)]
            rim = m.wall(a, b)
            rim.box(rim.length, 29.6, .09, .09, .13, silver, -.06)
            rim.box(rim.length/2, 29.6, rim.length-.12, .11, .16, silver, -.06)
        for i in range(6):
            m.box(-4.3, -5.9+i*1.55, 22.2, 1.9, .08, .06, slate, bottom=False)

    # West terrace and exposed return looking over the low corner building.
    west = m.wall((-X, 3.14), (-X, -6.61))
    inset = m.wall((-3.33, 3.14), (-3.33, -6.61))
    for i in range(6):
        s = (i+.5)*1.625
        for wall, z in [(west, 16.1), (west, 19.23), (inset, 22.6)]:
            wall.panel(s, z, 1.36, 2.57, room_window("78919e", *wall.pt(s, z)), .046)
            if m.detail:
                wall.panel(s, z+2.05, 1.39, .065, silver, .085)
        if m.detail:
            west.box(s, 25.89, .105, 2.38, .13, silver, -1.21)
    for i in range(7):
        west.box(.09+i*1.595, 22.2, .105, .105, 3.82, silver, -.11)
    for z in (23.23, 25.87):
        west.box(4.875, z, 9.75, .15, .11, silver, -.11)
    west.panel(4.875, 22.24, 9.68, .97, glass("62757d"), -.14)

    face = m.wall(*front)
    pitch = (2*X-.4)/7

    def fascia(z, h, depth, paint):
        face.box(X, z, 2*X-.03, depth, h, paint, depth/2)

    # Bronze shop on the left, central projecting vestibule, dark entry right.
    fascia(.02, 4.23, .065, iron)
    for i in range(7):
        s = X+(i-3)*pitch
        trim = metal("98764d") if i < 3 else metal("343135")
        face.panel(s, 3, pitch-.25, .94, glass("45525a"), .11)
        if i == 3:
            face.box(s, .04, 1.46, .58, 2.79, "ad3833", .34)
            face.panel(s, .69, 1.16, 1.56, glass("463c39"), .68)
            face.box(s, 2.83, 1.56, .76, .09, edge, .42)
        else:
            face.box(s, .06, pitch-.06, .105, 2.64, trim, .115)
            face.panel(s, .26, pitch-.26, 2.27, room_window("43535b", *face.pt(s, .26)), .2)
            if m.detail:
                face.panel(s, .26, .065, 2.28, trim, .245)
                face.box(s+.15, .95, .045, .11, .51, silver, .24)
    for i in (0, 3, 4, 7):
        face.box(.2+i*pitch, .03, .25, .32, 4.16, iron, .17)
    fascia(2.69, .26, .235, edge)

    # Cast-iron piers, fluted lower shafts and stepped shoulder brackets.
    for row, (base, high) in enumerate([(4.2, 8.3), (8.3, 12.05), (12.05, 15.62)]):
        fascia(base, high-base, .08, iron)
        fascia(base, .28, .48, iron)
        if m.detail:
            fascia(base+.28, .09, .55, edge)
            fascia(base-.13, .13, .36, edge)
        sill = base+.46
        h = high-sill-.45
        for i in range(7):
            s = X+(i-3)*pitch
            pane = room_window(("4c606d", "60707a", "50606a")[(i+row)%3], *face.pt(s, sill))
            face.panel(s, sill, pitch-.37, h, pane, .12)
            if m.detail:
                face.panel(s, sill+h*.76, pitch-.36, .05, iron, .16)
                face.panel(s, sill, pitch-.35, .07, edge, .16)
                for sign in (-1, 1):
                    u = s+sign*(pitch-.34)/2
                    m.tri(face.pt(u, high-.8, .21), face.pt(u, high-.43, .21),
                          face.pt(u-sign*.26, high-.43, .21), iron)
        for i in range(8):
            s = .2+i*pitch
            face.box(s, base+.37, .31, .25, high-base-.65, iron, .19)
            face.box(s, high-.47, .395, .37, .19, edge, .22)
            if m.detail:
                face.box(s, base+.38, .39, .34, .16, edge, .2)
                face.box(s, base+1.52, .35, .33, .09, edge, .2)
                for dx in (-.1, 0, .1):
                    face.box(s+dx, base+.54, .044, .07, .98, edge, .33)
                face.panel(s, base+1.63, .19, high-base-2.11, metal("504c49"), .35)
    fascia(15.62, .29, .49, iron)
    fascia(15.91, .09, .55, edge)

    # Two clear curtain-wall floors below the vertically screened crown.
    for row, (z, high) in enumerate([(16, 19.12), (19.12, 22.2), (22.2, 26.3)]):
        fascia(z, high-z, .062, slate)
        fascia(high-.19, .19, .29, silver)
        for i in range(8):
            face.box(.2+i*pitch, z, .22, .27, high-z-.19, silver, .15)
        for i in range(7):
            s = X+(i-3)*pitch
            pane = room_window("a5bac6" if row==2 else "859fac", *face.pt(s, z+.1))
            face.panel(s, z+.1, pitch-.25, high-z-.36, pane, .107)
            if row == 2:
                for k in range(4 if m.detail else 2):
                    dx = (k-1.5)*.295 if m.detail else (k-.5)*.56
                    face.panel(s+dx, z+.1, .056, high-z-.36, slate, .16)
            elif m.detail:
                face.panel(s, high-.64, pitch-.24, .055, silver, .15)
                face.box(s, z+.01, pitch-.23, .17, .075, slate, .13)
