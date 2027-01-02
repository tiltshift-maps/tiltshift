"""West half of the former Astor office pair on West 26th."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="23 West 26th Street", group="building",
             at=[-73.98975311, 40.74433978], angle=-28.988,
             view=[.54, -11, 7.8, 20.35, 33, 26], replace=[[0, 0, 2, 2]])

FRONT = -12.482
RED = brick("ad5947")
STONE = "e5d4b8"
IRON = metal("343239")
SASH = "c9b798"


def build(m):
    fore = [(-3.17, FRONT), (4.278, FRONT), (4.278, -.74), (1.688, -.74),
            (1.688, 4.989), (-3.243, 4.989), (-3.243, -2.13), (-3.19, -2.15)]
    rear = [(-2.944, 4.989), (1.688, 4.989), (1.688, 9.619),
            (2.245, 9.619), (2.246, 15.297), (-2.944, 15.297)]
    m.prism(fore, 0, 14.4, RED, "c2bcb0")
    m.prism(rear, 0, 18.4, brick("935747"), "bbb6aa")
    f = m.wall(*fore[:2])

    def trim(s, z, w, h, paint, depth=.15):
        assert min(w, h, depth) > 0
        f.box(s, z, w, depth, h, paint, depth/2-.012)

    def sash(s, z, w, h, pane):
        assert w > .22 and h > .3
        trim(s, z, w, h, SASH, .11)
        f.panel(s, z+.09, w-.16, h-.18, pane, .12)
        for t in (.34, .73):
            f.panel(s, z+h*t, w-.12, .065, SASH, .145)
        if m.detail:
            for dx in (-1, 1):
                f.panel(s+dx*w*.14, z+.08, .026, h-.16, STONE, .16)
            for t in (.17, .53, .86):
                f.panel(s, z+h*t, w-.14, .025, STONE, .153)

    # Jack arches, double-panel shutters and cooler boxes.
    for z in (6.23, 10.03):
        for i, s in enumerate((1.49, 3.92, 6.1)):
            sash(s, z, 1.22, 2.31, room_window("516270", *f.pt(s, z)))
            trim(s, z-.13, 1.37, .13, STONE, .235)
            if m.detail:
                for k in range(-5, 6):
                    a = f.pt(s+.115*k-.054, z+2.31, .045)
                    b = f.pt(s+.115*k+.054, z+2.31, .045)
                    c = f.pt(s+.14*k+.067, z+2.58, .045)
                    d = f.pt(s+.14*k-.067, z+2.58, .045)
                    m.quad(a, b, c, d, "954737" if k % 2 else "bd6750")
            for side in (-1, 1):
                if i == 0 and side < 0 and z > 9:
                    continue
                x = s+side*.91
                trim(x, z, .46, 2.31, "8ca6b8", .13)
                if m.detail:
                    for dz in (.1, 1.22):
                        f.panel(x, z+dz, .335, .98, "afc3cf", .145)
            if i == 1:
                trim(s, z+1.76, .69, .52, "b5ab93", .46)
                f.panel(s, z+1.83, .57, .36, IRON, .47)
                if m.detail:
                    for j in range(5):
                        f.panel(s, z+1.85+j*.069, .56, .023, SASH, .49)

    trim(3.72, 13.32, 7.42, .14, "ae9478", .2)
    trim(3.72, 13.46, 7.43, .17, STONE, .36)
    trim(3.72, 14.31, 7.41, .09, STONE, .13)
    if m.detail:
        for i in range(52):
            trim(.14+i*.14, 13.235, .076, .14, STONE, .245)

    # Tripartite lower sash behind the iron screen.
    trim(2.59, 1.7, 3.98, 3.51, "634235", .055)
    lower = room_window("455a60", *f.pt(2.59, 1.8))
    for s in (1.33, 2.59, 3.85):
        sash(s, 1.82, 1.25, 3.14, lower)
    trim(2.59, 1.57, 4.13, .21, "baab92", .31)
    trim(2.59, 5, 4.04, .26, STONE, .21)
    trim(2.59, .19, 2.31, .95, IRON, .08)
    for z, height, out, count in ((1.76, 2.62, .29, 21), (0, 1.35, 1.13, 26)):
        width = 4.02 if z else 4.82
        for i in range(count+1):
            if m.detail or i in (0, count) or i % 3 == 0:
                f.box(2.59-width/2+width*i/count, z, .037, .047, height, IRON, out)
        for dz in (.19, height-.1):
            f.box(2.59, z+dz, width+.06, .063, .05, IRON, out)

    # Recess effect with nested arch, wood leaf and radial fanlight.
    s = 6.05
    f.arch(s, .72, 2.15, 4.57, "893e33", .04)
    f.arch(s, .74, 1.89, 4.4, IRON, .07)
    f.arch(s, 3.94, 1.7, 1.1, glass("526566"), .095)
    trim(s, .78, 1.32, 3.3, "674132", .16)
    f.panel(s, 1.18, .88, 2.56, glass("344550"), .18)
    trim(s, 4.12, 1.85, .085, IRON, .19)
    if m.detail:
        for i in range(1, 8):
            t = i*pi/8
            m.beam(f.pt(s, 4.19, .13), f.pt(s+.87*cos(t), 4.19+.87*sin(t), .13),
                   .021, SASH)
        for dx in (-.82, -.72, .72, .82):
            trim(s+dx, .8, .045, 3.32, IRON, .23)
        trim(s+.52, 1.83, .065, .43, "ba915c", .24)
    for i in range(5):
        trim(s, i*.16, 2.27, .16, RED, 1.4-i*.25)
    for dx in (-1.08, 1.08):
        for out in (.19, 1.23):
            f.box(s+dx, .15, .07, .07, 1.65-.61*out, IRON, out)
        m.beam(f.pt(s+dx, 1.7, .15), f.pt(s+dx, 1, 1.29), .05, IRON)

    # Court and garden faces only, leaving shared walls blind.
    for a, b, n, levels in (
            (fore[3], fore[4], 2, 3), (fore[5], fore[6], 3, 3),
            (rear[1], rear[2], 2, 4), (rear[3], rear[4], 2, 4),
            (rear[4], rear[5], 3, 4), (rear[0], rear[1], 3, 1)):
        wall = m.wall(a, b)
        for j in range(levels):
            z = 15.15 if levels == 1 else 1.95+j*4.18
            for i in range(n):
                x = wall.length*(i+.5)/n
                pane = room_window("435461", *wall.pt(x, z))
                wall.panel(x, z, .96, 1.96, pane, .042)
                if m.detail:
                    wall.box(x, z-.11, 1.13, .18, .11, "b29982", .045)
                    wall.panel(x, z+1, .96, .06, "938473", .073)

    for ring, z in ((fore, 14.4), (rear, 18.4)):
        for wall in m.walls(ring):
            if wall.length > .32:
                wall.box(wall.length/2, z, wall.length-.12, .13, .22, "978373", -.075)
    for x, y, z in ((-1.4, -6, 14.4), (.63, -5.9, 14.4),
                    (-1.34, .8, 14.4), (-.67, 10.52, 18.4)):
        m.box(x, y, z, 1.28, 1.63, .22, "756d63")
        m.box(x, y, z+.22, 1.13, 1.43, .67, metal("aaa69b"))
        m.column(x, y, z+.89, .434, .09 if m.detail else .126, IRON, 12)
        if m.detail:
            for i in range(-3, 4):
                m.box(x+i*.106, y, z+.98, .039, .57, .036, "9e998b")
