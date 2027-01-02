"""Wooster Street loft, with the frontage running left to right along local X."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="80 Wooster Street", group="building", at=[-74.00125742, 40.72366413],
             angle=-122.74656, replace=[[0, 0, 2, 2]],
             view=[0, -12.9, 10.5, 20.11, 23, 111], frame=365)

# North return steps in only where the adjacent 29.1 m survey mesh starts.
F = -13.369
PLAN = [(-7.620, F), (7.616, F), (7.621, 13.369), (-6.908, 13.369),
        (-6.933, -12.769), (-7.620, -12.769)]
iron = metal("234843")
edge = metal("477068")
shadow = "242e30"
buff = "c99f73"
stone = "e1bf91"


def build(m):
    m.prism(PLAN, 0, 26.30, brick("9c6250"), cap="827671")
    front = m.wall(PLAN[0], PLAN[1])
    side = m.wall(PLAN[1], PLAN[2])
    back = m.wall(PLAN[2], PLAN[3])
    front.panel(7.618, 0, 15.236, 26.3, brick("c9a77b"), .014)
    side.panel(13.37, 10.48, 26.72, 14.73, brick("c3b8a9"), .013)

    def band(x, z, w, h, paint, depth=.30):
        assert min(w, h, depth) > 0
        front.box(x, z, w, depth, h, paint, depth/2-.025)

    def arc(x, z, radius, thickness, paint, out, n=16):
        def pt(i, r):
            a = pi*i/n
            return front.pt(x+r*cos(a), z+r*sin(a), out)
        for i in range(n):
            m.quad(pt(i, radius), pt(i, radius+thickness),
                   pt(i+1, radius+thickness), pt(i+1, radius), paint)

    # Rusticated piers and the two iron sign fascias.
    for x, w in ((.69, 1.38), (7.618, 1.38), (14.546, 1.38)):
        for z, h, tint in ((0, 4.23, "bda991"), (5.08, 2.98, "d4b991")):
            band(x, z, w, h, tint, .20)
            for j in range(1, 4):
                band(x, z+j*h/4, w, .16, "e7d7bf", .25)
    for z, h in ((4.23, .85), (8.06, .73), (25.06, 1.24)):
        band(7.618, z, 15.236, h, iron, .39)
        band(7.618, z+h-.17, 15.236, .17, edge, .75 if z > 20 else .54)
        if m.detail:
            band(7.618, z+.08, 15.236, .07, edge, .46)
            band(7.618, z+h-.28, 15.236, .08, shadow, .49)
    if m.detail:
        for j in range(32):
            band(.26+j*.474, 25.66, .14, .47, iron, .63)

    # Triplets below two large semicircles. The outer lights shorten at the arch.
    levels = ((.12, 4.01), (5.14, 2.84), (8.86, 2.82),
              (12.62, 2.55), (16.02, 2.52))
    for x in (4.154, 11.082):
        for floor, (z, h) in enumerate(levels):
            front.panel(x, z, 5.54, h, shadow, .055)
            for j in (-1, 0, 1):
                s = x+1.82*j
                pane = room_window("526571" if floor else "74685a", *front.pt(s, z+h/2))
                front.panel(s, z+.04, 1.63, h-.08, pane, .088)
                cross = z+(2.79 if not floor else h*.50)
                front.panel(s, cross, 1.68, .18 if not floor else .085, iron, .12)
                if m.detail:
                    for dx in (-.81, .81):
                        front.panel(s+dx, z, .06, h, iron, .13)
                if not floor and j == -1:
                    band(s, z, .085, 2.79, iron, .18)
                    if m.detail:
                        for dx in (-.14, .14):
                            band(s+dx, 1.02, .048, .64, "b49a68", .15)
            for dx in (-.91, .91):
                band(x+dx, z, .22, h, iron, .235)
                if m.detail:
                    band(x+dx, z+.19, .09, h-.38, edge, .26)
                    for dz in (0, h-.17):
                        band(x+dx, z+dz, .32, .17, edge, .29)
            if floor >= 2:
                band(x, z+h, 5.57, .30, iron, .27)
                band(x, z-.12, 5.61, .12, stone, .32)
                if m.detail:
                    band(x, z+h+.23, 5.62, .075, edge, .33)
        spring = 18.99
        front.arch(x, spring-.15, 5.36, 2.83,
                   room_window("526571", *front.pt(x, spring)), .09, 18)
        front.panel(x, 19.81, 5.08, .095, iron, .13)
        for dx in (-.91, .91):
            band(x+dx, spring-.15, .22, 2.66, iron, .24)
        arc(x, spring, 2.62, .12, iron, .15)
        arc(x, spring, 2.74, .63, buff, .11)
        arc(x, spring, 3.23, .15, stone, .18)
        if m.detail:
            arc(x, spring, 2.79, .09, stone, .19, 26)
            for j in range(27):
                a = (j+.5)*pi/27
                band(x+3.15*cos(a), spring+3.15*sin(a)-.064, .12, .128, "a47c55", .245)
        band(x, 22.54, 5.81, .15, stone)
        for j in range(4):
            s = x+(j-1.5)*1.42
            front.arch(s, 22.69, 1.09, 1.97, room_window("526270", *front.pt(s, 22.69)), .08)
            front.panel(s, 23.49, 1.1, .08, iron, .135)
            arc(s, 24.115, .55, .13, stone, .15, 10)
            if m.detail:
                arc(s, 24.115, .68, .06, "99744e", .17, 10)
    for x in (.704, 7.618, 14.532):
        for i in range(3):
            band(x, 18.48+i*.21, 1.01+i*.17, .21, (buff, stone, buff)[i], .29+i*.065)
        if m.detail:
            for dx in (-.39, 0, .39):
                band(x+dx, 18.57, .18, .34, stone, .46)
            arc(x, 22.5, .29, .12, stone, .17)
            band(x, 22.25, .34, .5, "a37b56", .24)
    if m.detail:
        for s, z in ((8.98, 8.91), (10.42, 12.7), (10.01, 16.1)):
            band(s, z, .68, .46, "cec5b3", .53)
            front.panel(s, z+.06, .56, .34, "686664", .526)

    # Party-wall lights over the low brick house and inferred rear loft sash.
    for wall, slots, first in ((side, (4.9, 8.9, 13.25, 17.3, 21.35), 2),
                               (back, (1.42, 3.74, 6.06, 8.38, 10.7, 13.02), 0)):
        for z in (5.44, 9.1, 12.8, 16.2, 19.53, 22.87)[first:]:
            for s in slots:
                wall.panel(s, z, 1.39, 2.08, shadow, .04)
                wall.panel(s, z+.09, 1.22, 1.91, room_window("65747b", *wall.pt(s, z)), .075)
                if m.detail:
                    wall.panel(s, z+1, 1.27, .08, shadow, .105)
                    wall.box(s, z-.12, 1.56, .25, .12, stone, .048)

    # Copings, a long raised roof light, service housings and condenser banks.
    for x in (-6.77, 7.46):
        m.box(x, .21, 26.3, .24, 26.1, .45, brick("995f4e"))
    for y in (-13.11, 13.16):
        m.box(.34, y, 26.3, 14.45, .28, .45, "b29881")
    m.box(-.48, -.5, 26.30, 3.6, 14.8, 1.07, "afa899", top="e1daca")
    for y, length in ((-5.84, 3.36), (1.97, 8.53)):
        m.box(-.48, y, 27.37, 2.61, length, .135, glass("495b61"))
        if m.detail:
            for i in range(1, round(length)):
                m.box(-.48, y-length/2+i, 27.505, 2.67, .085, .075, "cdcabb")
    for x, y, w, d, h in ((-4.7,-8.4,3.25,3.4,2.88), (-3.98,-4.9,2.18,3.55,1.6),
                          (1.15,9.67,6.02,2.31,1.18), (4.9,-2.31,1.72,5.8,.56)):
        m.box(x, y, 26.3, w, d, h, "86776c", top="615f5d")
    for x, y in ((-5.66,-1), (-5.66,1), (-5.66,3), (5.66,7.8), (5.66,9.8),
                 (3.25,-6.4), (3.25,-4.4)):
        m.box(x, y, 26.3, 1.34, 1.55, 1.08, "adaaa1")
        if m.detail:
            m.column(x, y, 27.38, .49, .09, "484949", 10)
