"""Montague's double-arched shopfront. Local north faces the street."""
from math import cos, sin, pi
from art import ashlar, brick, metal, glass, room_window

PLACE = dict(name="130 Montague Street", group="building",
             at=[-73.99416453, 40.69456088], angle=-19.96984,
             replace=[[0, 0, 1.6, 2]], view=[0, 7.8, 8, 20.63, 63, -179], frame=380)

PLAN = [(-3.8533, -9.3076), (3.8617, -9.3077),
        (3.8538, 9.3087), (-3.8614, 9.3087)]
IRON = metal("28313c")
EDGE = metal("49525c")
SAND = ashlar("c3ad91")
SILL = "d5bea1"
SASH = "453932"
ROOF = "dddcd3"


def build(m):
    fine = m.detail

    def block(x, y, z, w, d, h, paint):
        assert min(w, d, h) > .018
        m.box(x, y, z, w, d, h, paint)

    # Brick party walls run corner to corner. Only the street face is dressed.
    for i in range(4):
        a, b = PLAN[i], PLAN[(i+1) % 4]
        paint = SAND if i == 2 else brick("956653")
        m.quad((*a, 0), (*b, 0), (*b, 16.29), (*a, 16.29), paint)
    m.cap(PLAN, 16.29, ROOF)

    def sash(x, z, w, h, side, tint):
        y = 9.308 * side
        pane = room_window(tint, x, y, z)
        block(x, y+side*.035, z, w, .09, h, SASH)
        block(x, y+side*.083, z+.09, w-.17, .04, h-.17, pane)
        block(x, y+side*.105, z-.11, w+.14, .24, .11, SILL)
        if fine:
            block(x, y+side*.11, z+h*.49, w-.1, .06, .065, SASH)
            block(x, y+side*.086, z+h-.1, w-.06, .07, .07, "755d4a")
            for dx in (-1, 1):
                block(x+dx*(w/2-.08), y+side*.08, z-.22, .13, .18, .11, "aa9177")

    for row, (z, h) in enumerate(((6.36, 2.4), (9.91, 2.05), (13.16, 1.76))):
        for i, x in enumerate((2.48, 0, -2.48)):
            sash(x, z, 1.27, h, 1, ("728992", "506977", "607e8b")[(i+row)%3])
    for row in range(5):
        for x in (-2.4, 0, 2.4):
            sash(x, .52+3.12*row, 1.08, 1.84, -1, "546975")
    if fine:
        block(-2.48, 9.59, 9.92, .66, .49, .41, "b9c1b9")
        for i in range(5):
            block(-2.48, 9.84, 9.99+i*.061, .51, .035, .035, EDGE)

    # Recessed panels beneath a simple projecting sheet-metal crown.
    block(0, 9.38, 15.46, 7.5, .2, .65, "51423e")
    block(0, 9.5, 15.99, 7.68, .51, .28, "392f2e")
    block(0, 9.55, 16.27, 7.69, .61, .14, "65524b")
    if fine:
        for j in range(6):
            block((j-2.5)*1.21, 9.49, 15.57, 1.13, .05, .31, "695551")
        block(0, 9.43, 15.4, 7.53, .28, .08, "433532")
        block(0, 9.67, 16.09, 7.61, .25, .075, "80685a")

    # Split-level storefront. Twin lights project beyond the entry arch.
    block(-1.2, 9.84, .01, 5.14, 1.12, 5.53, IRON)
    block(2.54, 9.36, 1.92, 2.41, .16, 3.63, "ebd5ad")
    block(2.54, 9.45, 2.04, 1.93, .08, 2.78, "fff0ce")
    for x, w in ((1.84, .28), (2.54, .87), (3.24, .28)):
        block(x, 9.49, 2.69, w, .06, 1.6, glass("726e5b"))
    block(2.54, 9.5, 4.49, 1.76, .07, .29, glass("625847"))
    block(2.14, 9.54, 2.88, .055, .09, .37, metal("b08851"))

    def arch(x, y, z, r, rise, pane):
        # Extruded curved iron band, continuous with jambs at the spring.
        n = 16 if fine else 8
        center = (x, y, 2.19)
        if pane:
            for sign in (-1, 1):
                foot = (x+sign*r, y, 2.19)
                spring = (foot[0], y, z)
                m.tri(center, spring, foot, pane) if sign > 0 else m.tri(center, foot, spring, pane)
                m.quad(foot, spring, (foot[0], y-.06, z), (foot[0], y-.06, 2.19), IRON)
            block(x, y-.012, 2.125, 2*r+.04, .094, .075, EDGE)
        for i in range(n+1):
            a = pi*i/n
            inner = (x+r*cos(a), y, z+rise*sin(a))
            outer = (x+(r+.091)*cos(a), y, z+(rise+.1)*sin(a))
            front = (inner[0], y+.1, inner[2])
            rim = (outer[0], y+.1, outer[2])
            if i:
                if pane:
                    m.tri(center, inner, last, pane)
                m.quad(oldfront, front, rim, oldrim, EDGE)
                m.quad(last, inner, front, oldfront, IRON)
                m.quad(oldrim, rim, outer, back, IRON)
            last, back, oldfront, oldrim = inner, outer, front, rim

    for x in (-2.57, -.37):
        tint = room_window("799295", x, 10.42, 2.19)
        arch(x, 10.44, 4.41, .99, .96, tint)
    arch(2.55, 9.58, 4.48, 1.02, .89, None)
    for x in (-3.67, -1.47, .73, 1.44, 3.66):
        y = 9.54 if x > 1 else 10.42
        block(x, y, 2.06, .19, .31, 3.48, IRON)
        if fine:
            block(x, y+.16, 2.36, .068, .04, 1.94, EDGE)
            for z in (2.08, 4.37, 5.24):
                block(x, y+.02, z, .24, .36, .105, EDGE)
    # Narrow glazed return beside the stairs, with barred transom.
    for z, h in ((2.21, 2.13), (4.55, .78)):
        block(1.38, 9.96, z, .055, .64, h, glass("83908a"))
    if fine:
        for j in range(5):
            block(1.415, 9.72+.12*j, 4.51, .04, .031, .85, IRON)
    for x, y, w, depth in ((-1.19, 9.93, 5.2, 1.29), (2.57, 9.49, 2.45, .43)):
        block(x, y, 5.49, w, depth, .57, IRON)
        block(x, y+.03, 6.06, w+.06, depth+.1, .13, EDGE)
        if fine:
            block(x, y+.02, 5.56, w+.04, depth+.055, .055, EDGE)
            count = 5 if x < 0 else 2
            for j in range(count):
                cx = x+w*((j+.5)/count-.5)
                path = [(cx+w/count*(k/6-.5), y+depth/2, 5.98-.24*sin(pi*k/6)) for k in range(7)]
                for a, b in zip(path, path[1:]):
                    m.beam(a, b, .029, EDGE, 5)

    block(-1.2, 10.46, 1.67, 5.12, .22, .46, "e9e3d7")
    for i, x in enumerate((-3.1, -1.89, -.68, .53)):
        block(x, 10.414, .08, 1.09, .05, 1.56, room_window("536572", x, 10.4, .08))
        if fine:
            block(x, 10.45, 1.35, 1.1, .05, .05, IRON)
    # Stoop and ironwork. Each riser supports the following baluster.
    block(2.55, 9.92, 0, 2.17, 1.24, 2.04, IRON)
    for i in range(11):
        y = 10.66+.24*i
        z = 1.87-.17*i
        block(2.55, y, 0, 2.13, .24, z, EDGE)
        if fine:
            block(2.55, y+.115, z-.06, 2.15, .065, .055, IRON)
    for x in (1.55, 3.55):
        for i in range(11):
            if fine or i%5 == 0:
                block(x, 10.66+.24*i, 1.84-.17*i, .083, .083, .99, IRON)
        m.beam((x, 10.42, 2.98), (x, 13.09, 1.09), .072, IRON, 6)
        block(x, 10.42, 2, .14, .14, 1, IRON)
        block(x, 13.06, .14, .16, .16, 1.07, IRON)
        block(x, 9.98, 2.91, .1, .96, .1, IRON)
    for x in (-2.96, .54):
        block(x, 10.98, .91, 1.58, .08, .085, IRON)
        for j in range(9):
            if fine or j%4 == 0:
                block(x-.76+.19*j, 10.98, 0, .046, .046, .94, IRON)
        block(x, 10.69, .9, .064, .62, .077, IRON)

    # Pale membrane, low curb, small front rooflight and east service hood.
    for x in (-3.75, 3.75):
        block(x, 0, 16.28, .16, 18.6, .31, "a39385")
    block(0, -9.2, 16.28, 7.34, .18, .21, "aa9a8d")
    block(-1.13, 6.42, 16.28, 1.21, 1.25, .24, EDGE)
    block(-1.13, 6.42, 16.52, .99, 1.04, .08, glass("636e75"))
    block(2.6, .88, 16.27, 1.63, 2.34, 1.37, "bcb7ac")
    block(2.6, .88, 17.64, 1.79, 2.5, .14, ROOF)
    if fine:
        for j in range(6):
            block(1.78, .88, 16.69+.106*j, .09, 1.22, .055, EDGE)
    for x, y, h in ((2.78, 5.2, .42), (1.82, 3.87, .78), (-2.5, .22, .48),
                    (-1.1, -3.77, .7), (2.24, -5.1, .6), (3.26, -6.84, .49)):
        m.column(x, y, 16.28, .13, h, EDGE, 8)
        if fine:
            m.column(x, y, 16.28+h, .17, .075, "acaea9", 8)
