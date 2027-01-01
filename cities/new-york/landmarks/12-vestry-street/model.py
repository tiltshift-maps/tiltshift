from math import cos, sin, pi
from art import brick, metal, glass, room_window, ashlar

SW = (-14.391, -11.015)
ELBOW = (-12.463, 4.085)
N = (.426, 17.686)
PLAN = [SW, (8.488, -13.938), (9.588, -5.322), (16.872, 2.183), N, ELBOW]
# Split at the bend in the common wall. The inner edges clear the quantized
# wall of command 52 while the outer edges follow the city lot exactly.
PLACE = dict(name="12–16 Vestry Street", group="building",
             at=[-74.00727306, 40.72276319], replace=[[0, 0, 3, 3]],
             buildingCut=[[(-14.386, -11.012), (-13.85, -11.08), (-12.05, 3.05), (-12.458, 4.083)],
                          [(-12.458, 4.083), (-12.05, 3.05), (1.18, 16.95), (.427, 17.68)]],
             frame=380, view=[-1, -9, 15, 19.79, 51, 41])

rust = brick("b05c40")
pier = brick("a35238")
iron = metal("453330")
stone = "a17d67"
buff = brick("cebc9d")
slate = "58504b"


def vestry(m, w):
    L = w.length
    # Painted base with a stepped service recess and the glazed east door.
    w.panel(L/2, 0, L, 4.8, "b8a288", .02)
    w.box(L/2, 4.08, L, .35, .65, "d6c2aa", .1)
    w.box(L/2, 4.73, L, .47, .19, slate, .11)
    for x in [1.6, 3.42, 5.24, 8.34, 10.46, 12.58, 14.7, 17.82, 19.64, 21.46]:
        door = x == 19.64
        w.panel(x, .06, 1.78, 4, iron, .06)
        if x == 8.34:
            w.panel(x, .7, 1.4, 1.1, glass("413939"), .1)
            if m.detail:
                for j in range(3):
                    w.box(x, .16*j, 1.55, .83-.22*j, .16, "998a7e", .18)
            continue
        w.panel(x, .95, 1.52, 2.95, glass("506069" if x < 17 else "6c8182"), .1)
        w.panel(x, 2.51 if not door else 2.75, 1.58, .12, iron, .14)
        if m.detail:
            w.panel(x, 2.85 if door else .96, .055, 1 if door else 2.92, iron, .15)
            w.panel(x, .1, 1.5, .72, "887666" if not door else iron, .11)
            if door:
                w.box(x+.62, 1.2, .045, .12, .48, "cfad73", .19)
    for x in [.42, 6.41, 16.63, L-.42, 2.51, 4.33, 9.4, 11.52, 13.64, 18.73, 20.55]:
        a = .84 if x in [.42, 6.41, 16.63, L-.42] else .25
        w.box(x, 0, a, .34, 4.08, "b49b80", .1)
        if m.detail:
            w.box(x, 0, a+.1, .42, .88, "827467", .1)
            w.box(x, 3.79, a+.14, .47, .2, "d2bca2", .11)

    for x in [.44, 6.42, 16.64, L-.44]:
        w.box(x, 4.92, .88, .24, 23.62, pier, .1)
        w.box(x, 28.54, 1, .45, .26, stone, .1)
        for z in [12.44, 20.12, 26.05]:
            w.panel(x, z, .85, .64, "853e2c", .24)
            if m.detail:
                w.box(x, z+.64, .88, .13, .1, "ce8055", .24)
                for k in range(5):
                    w.panel(x+(k-2)*.14, z+.1, .075, .42, "b66946", .28)

    for c, span, n in [(3.43, 5.1, 3), (11.53, 9.34, 4), (19.63, 5.1, 3)]:
        for j in range(6):
            z = 5.04+3.85*j if j < 5 else 26.02
            h = 2.6 if j < 5 else 1.56
            w.box(c, z-.16, span, .21, .15, stone, .05)
            if j in (0, 2) or (j == 4 and n == 3):
                w.box(c, z+h, span, .18, .44, stone, .06)
            for i in range(n):
                x = c+(i-(n-1)/2)*(1.75 if n == 3 else 2.28)
                width = 1.37 if n == 3 else 1.68
                if c < 4 and i == 0:
                    width = .83
                    x += .18
                vent = j == 0 and n == 4 and i < 3
                pane = glass("493935") if vent else room_window("526271", *w.pt(x, z))
                rise = width/2 if j == 4 and n == 4 else .22 if j in (1, 3) else 0
                for pad, paint, out in [(.09, iron, .055), (0, pane, .09)]:
                    r = width/2+pad
                    w.panel(x, z, 2*r, h-rise, paint, out)
                    if rise:
                        def arc(t):
                            return w.pt(x+r*cos(t), z+h-rise+(rise+pad)*sin(t), out)
                        steps = 10 if m.detail else 5
                        for k in range(steps):
                            m.tri(w.pt(x, z+h-rise, out), arc(k*pi/steps), arc((k+1)*pi/steps), paint)
                if m.detail:
                    if rise:
                        for k in range(10):
                            def voussoir(t, d):
                                return w.pt(x+(width/2+d)*cos(t), z+h-rise+(rise+d)*sin(t), .135)
                            a, b = k*pi/10, (k+.96)*pi/10
                            m.quad(voussoir(a,.1), voussoir(a,.26), voussoir(b,.26),
                                   voussoir(b,.1), "c2704b" if k%2 else "be6642")
                    w.panel(x, z+h*.47, width, .09, iron, .13)
                    w.panel(x, z, .038, h, iron, .14)
                    if vent:
                        for k in range(13):
                            w.panel(x, z+.1+k*.19, width, .055, "806255", .15)
        for z, d, h, color in [(24.95,.29,.14,stone), (25.47,.41,.3,pier),
                               (25.77,.49,.13,slate), (27.64,.37,.2,pier), (27.84,.51,.16,stone)]:
            w.box(c, z, span, d, h, color, .1)
        if m.detail:
            for i in range(n*5):
                w.box(c+span*((i+.5)/(5*n)-.5), 25.12, .19, .33, .35, "c3724f", .15)


def canal(m, w):
    L = w.length
    w.panel(L/2, 0, L, 28.76, buff, .02)
    w.panel(L/2, 0, L, 4.65, ashlar("bcbbb1"), .05)
    for z in [4.4, 23.96, 26.93, 28.56]:
        w.box(L/2, z, L, .53, .26, "d5cbbb", .12)
    for i, x in enumerate([1.7, 4.15, 6.18, 9.22, 11.3, 13.38, 16.42, 18.45, 20.9]):
        b = 1.22 if i in (0, 8) else 1.52
        w.panel(x, 4.68, b+.08, 18.36, slate, .06)
        for j,z in enumerate([.84, 4.79, 8.66, 12.53, 16.4, 20.27, 24.35]):
            h = 3.08 if not j else 2.34 if j == 6 else 2.58
            w.panel(x, z, b, h, room_window("425666", *w.pt(x, z)), .105)
            w.panel(x, z+h*.73, b, .085, "a59476", .14)
            if m.detail:
                for dx in [-.24, .24]:
                    w.panel(x+dx*b, z, .052, h, "b6a276", .15)
                if 0 < j < 5:
                    for k in range(3):
                        w.panel(x+(k-1)*.36, z+h+.2, .22, .88, "938478", .105)
                w.box(x, z-.11, b+.07, .22, .11, "afa38d", .1)
    for x in [2.88,7.7,14.9,19.72]:
        w.box(x, 4.66, .93, .28, 19.3, buff, .09)


def build(m):
    m.prism(PLAN, 0, 26.8, rust, cap="bdb8ab")
    front, east, diagonal, back, west1, west2 = m.walls(PLAN)
    for w in (front, east, diagonal, west1, west2):
        w.box(w.length/2, 26.8, w.length, .22, 1.22 if w == front else .5, pier, -.12)
    back.box(back.length/2, 26.8, back.length, .32, 2, buff, -.17)
    vestry(m, front)
    canal(m, back)
    for j in range(2):
        for x in [2.2, 5.2, 8.2]:
            z = 16.59+j*3.85
            diagonal.panel(x, z, 1.32, 2.56, room_window("4a5661", *diagonal.pt(x,z)))
            diagonal.box(x, z+2.56, 1.61, .21, .2, stone)
    # Surveyed stair head and two differently oriented roof lanterns.
    front.box(21.05, 26.8, 3.9, 7.99, 4.83, "797471", -4.05)
    front.box(21.05, 31.63, 3.98, 8.05, .17, slate, -4.05)
    for w,x,d in [(front,11.8,8), (back,11.6,8.2)]:
        w.box(x, 26.8, 5.85, 3.52, .35, "eee4ce", -d)
        for side in [-1,1]:
            a,b = x-2.73,x+2.73
            e = -d+side*1.59
            m.quad(w.pt(a,27.15,e), w.pt(b,27.15,e), w.pt(b,28,-d), w.pt(a,28,-d), glass("61717a"))
            if m.detail:
                for k in range(8):
                    u = a+k*.78
                    m.beam(w.pt(u,27.17,e),w.pt(u,28.02,-d),.045,"bfb9a9")
        for u in (a,b):
            m.tri(w.pt(u,27.15,-d-1.59),w.pt(u,27.15,-d+1.59),w.pt(u,28,-d),slate)
    for x in (15.4,17.5,19.6):
        back.box(x,26.8,1.52,1.82,.8,"aaa698",-3)
        m.column(*back.xy(x,-3),27.6,.56,.08,metal("555959"),10)
    # Small tank on an iron trestle at the west end of Vestry.
    x,y = front.xy(3.4,-2.36)
    for i in (-1,1):
        for j in (-1,1):
            m.box(x+i,y+j,26.8,.14,.14,2.35,slate)
        if m.detail:
            m.beam((x-i,y-1,26.8),(x+i,y-1,29.15),.055,slate)
    m.box(x,y,29.15,3.2,3.2,.19,slate)
    m.column(x,y,29.34,1.36,3.15,"d4c3a9",16)
    for z in (29.43,30.45,31.47,32.4):
        m.column(x,y,z,1.4,.073,"835543",16)
    m.column(x,y,32.49,1.49,.55,"94705a",16,upper=.09)
