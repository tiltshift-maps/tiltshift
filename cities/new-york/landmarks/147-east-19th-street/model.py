"""The two houses behind Sterner's single street front."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="Chanler House · 147–149 East 19th Street",
             at=[-73.98525801, 40.73666652], angle=-28.56, group="building",
             view=[.25, -3.5, 8.6, 20.35, 48, 24], replace=[[0, 0, 2, 2]])

cream, trim, stone = "efdbb6", "fff1d5", "b39a80"
iron, zinc = metal("38353a"), metal("697174")
west, east, front = -5.89, 6.47, -5.2


def build(m):
    box = m.box
    facade = m.wall((0, front), (east, front))
    rear = m.wall((0, 5.2), (west, 5.2))
    alley = m.wall((east, 0), (east, 5.2))
    upper = m.wall((0, 1.88), (west, 1.88))
    box(.29, 0, 0, 12.36, 10.4, 11.2, cream, top="77767a", bottom=False)
    box(.29, -1.66, 11.2, 12.36, 7.08, 4, cream, top=False, bottom=False)

    def sash(wall, x, z, w, h, street=False):
        assert w > .25 and h > .3
        pane = room_window("4c6270", *wall.pt(x, z))
        wall.panel(x, z-.06, w+.14, h+.15, stone, .025)
        wall.panel(x, z, w, h, trim, .055)
        wall.panel(x, z+.07, w-.14, h-.14, pane, .085)
        if street or m.detail:
            wall.box(x, z-.13, w+.21, .23, .12, "d1b895", .085)
            wall.panel(x, z+h*.49, w-.12, .06, trim, .115)
        if m.detail:
            if w > 1.4:
                wall.panel(x, z, .09, h, trim, .12)
            elif street:
                for s in (-1, 1):
                    wall.panel(x+s*w*.15, z+.08, .028, h-.16, trim, .13)
                wall.panel(x, z+h*.74, w-.14, .035, trim, .14)
            if street and z < 1:
                for i in range(-3, 4):
                    wall.box(x+i*.136, z-.02, .036, .045, h+.07, iron, .17)
                for dz in (.5, 1.64):
                    wall.box(x, z+dz, w+.05, .22, .05, iron, .11)

    bays = [-4.86, -2.81, -.75, 1.33, 3.39, 5.44]
    for i, x in enumerate(bays):
        end = i in (0, 5)
        if not end:
            sash(facade, x, .57, 1.1, 2.38, True)
        sash(facade, x, 4.29, 1.08, 2.26, True)
        sash(facade, x, 8.44, 1.04, 1.94, True)
        sash(facade, x, 12.22 if end else 11.91, 1.55 if end else 1.03,
             1.55 if end else 1.86, True)
    for j, z in enumerate((.84, 4.55, 8.37, 12.08)):
        for x in (-4.6, -2.2, .1, 2.63, 4.92):
            sash(rear if j < 3 else upper, -x, z, .97, 1.84)
        for y in (-2.58, .17, 3.58):
            if j < 3 or y < 1:
                sash(alley, y, z, .88, 1.8)

    # Both entrances retain the masonry frame. The half-round field is blank.
    for x in (bays[0], bays[-1]):
        box(x, -5.29, 0, 1.88, .24, 3.67, brick("74463c"))
        box(x, -5.32, 3.67, 1.99, .33, .12, stone)
        box(x, -5.48, 0, 1.64, .72, .16, "96887e")
        facade.panel(x, .16, 1.32, 2.29, "29252b", .24)
        facade.panel(x, .21, 1.15, 2.17, "56362c", .27)
        for i in range(16):
            def arc(k, r, depth):
                return (x+r*cos(k*pi/16), front-depth, 2.53+r*sin(k*pi/16))
            m.tri((x, front-.25, 2.53), arc(i, .66, .25), arc(i+1, .66, .25), "ceb690")
            m.quad(arc(i, .66, .26), arc(i, .89, .26), arc(i+1, .89, .26),
                   arc(i+1, .66, .26), "935844" if i % 2 else "834739")
        if m.detail:
            for i in range(7):
                facade.panel(x+(i-3)*.16, .25, .025, 2.09, "382723", .30)
            for dz in (.58, 1.91):
                facade.panel(x-.18, dz, .77, .086, iron, .33)
            box(x+.37, -5.55, 1.11, .08, .1, .23, metal("c39350"))

    def railing(x, y, z, length, balcony=True):
        if balcony:
            box(x, y+.22, z-.12, length+.12, .61, .12, iron)
        for dz in (.08, .94):
            box(x, y, z+dz, length+.06, .06, .06, iron)
        count = round(length/(.153 if m.detail else .39))
        for i in range(count+1):
            a = x+length*(i/count-.5)
            box(a, y, z, .043, .05, .97, iron)
            if balcony and i in (0, count):
                box(a, y+.29, z+.94, .056, .52, .06, iron)
        if m.detail and balcony:
            for i in range(count):
                a = x+length*((i+.5)/count-.5)
                for s in (-1, 1):
                    m.beam((a, y, z+.71), (a+s*length/count/2, y, z+.87), .018, iron, 4)

    railing(.29, -5.74, 4.13, 3.44)
    for x, width in ((-2.81, 1.35), (.29, 3.53), (3.39, 1.35)):
        railing(x, -5.74, 11.75, width)
    box(.29, -5.25, 11.43, 12.32, .19, .14, "d6be99")
    box(.29, -5.29, 11.57, 12.34, .26, .07, trim)
    for x in (-3.78, 4.36):
        m.column(x, -5.31, 0, .084, 15.21, zinc, 8)
        if m.detail:
            for z in (2, 6, 9, 13):
                m.column(x, -5.31, z, .115, .12, iron, 8)

    # A tiled apron projects over the street, ahead of two different roof levels.
    ridge = -2.82
    box(.29, -.47, 15.2, 12.36, 4.7, 2.4, cream, top="898787", bottom=False)
    for x in (west, east):
        a = (x, -5.96, 15.2)
        b = (x, ridge, 15.2)
        c = (x, ridge, 17.6)
        m.tri(a, b, c, cream) if x == east else m.tri(a, c, b, cream)
    box(.29, -5.57, 15.04, 12.36, .79, .16, "c6ab87")
    box(.29, -5.98, 15.14, 12.36, .13, .16, iron)
    rows = 17 if m.detail else 1
    for i in range(rows):
        y = -5.96+3.14*i/rows
        z = 15.2+2.4*i/rows
        v, h = y+3.14/rows, z+2.4/rows
        m.quad((west,y,z), (east,y,z), (east,v,h), (west,v,h),
               ("c69778", "ce9f7c", "d2a681")[i % 3])
    for x in (-5.75, 6.33):
        for i in range(5):
            z = 16.1+.46*i
            y = -5.635+i*.65
            box(x, y, 15.2, .26, .65, z-15.2, cream, top=False)
            box(x, y, z, .28, .65, .09, zinc)
    m.prism([(-.1,-2.78), (2.6,-2.78), (2.6,-1.93), (6.47,-1.93),
             (6.47,1.88), (-.1,1.88)], 17.6, 19, "9b9288", cap="62666d")
    railing(-2.8, -2.65, 17.6, 4.94, False)
    box(-4.52, -.23, 17.6, 1.42, 1.88, .26, zinc)
    box(-4.52, -.23, 17.86, 1.22, 1.66, .13, glass("839da6"))
    for x in (-1.82, -1.03):
        m.column(x, 1.24, 17.6, .19, .59, zinc, 8)
        m.column(x, 1.24, 18.19, .24, .09, iron, 8)
    if m.detail:
        for x in (-4.86, -4.52, -4.18):
            box(x, -.23, 17.99, .05, 1.68, .045, zinc)
        for x in (-4, -1.8, .29, 2.38, 4.58):
            m.beam((x,-5.2,14.62), (x,-5.85,15.08), .064, "96785a", 5)
