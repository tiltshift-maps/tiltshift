"""Lifesaver Lofts. Local X follows West 20th toward Tenth Avenue."""
from math import ceil
from art import brick, glass, metal, room_window

PLACE = dict(name="Lifesaver Lofts", group="building", at=[-74.00753458, 40.74689346],
             angle=-28.9, replace=[[0, 0, 3, 3]], view=[-2, -2, 13, 19.39, 58, 73])

clay = brick("bd774e")
pier = brick("ce8658")
rose = "ad6453"
sill = "dfab88"
iron = metal("373b41")
zinc = metal("d2d1ca")
roof = "555863"

# Walk around the corner, then along 20th to the party wall.
shell = [(-20.424, 9.629), (-12.793, -10.626), (-9.934, -12.801),
         (15.124, -12.794), (15.123, -2.35), (13.11, -2.35),
         (13.11, 4.09), (15.121, 4.09), (15.12, 13.453),
         (-.476, 13.449), (-.475, 10.31), (-7.027, 10.308), (-7.027, 9.633)]
loft = [(-11.27, -.59), (-8.92, -6.78), (-2.13, -6.78), (-.89, -9.7),
        (5.46, -9.7), (5.46, -7.84), (10.35, -7.84), (10.35, -3.56),
        (15.123, -3.56), *shell[4:9], (5.25, 13.45), (5.25, 2.32),
        (-2.16, 2.32), (-2.16, 1.52), (-6.07, 1.52), (-6.07, 2.11),
        (-8.48, 2.11), (-8.48, 1.59), (-11.27, 1.59)]


def pane(w, s, z, width, h, shop=False):
    assert width > .35 and h > .35
    tint = room_window("547181" if not shop else "42606b", *w.pt(s, z))
    w.panel(s, z, width, h, iron, .033)
    w.panel(s, z+.09, width-.18, h-.18, tint, .061)
    if w.model.detail:
        w.box(s, z-.09, width+.14, .23, .11, iron if shop else sill, .074)
        w.box(s, z+h, width+.15, .15, .12, iron if shop else pier, .045)
        for x in (s-width/2+.035, s+width/2-.035):
            w.box(x, z, .07, .135, h, iron, .052)
        if width > 2.6:
            for k in (-1, 1):
                w.panel(s+k*width/6, z, .085, h, iron, .09)
        if not shop:
            w.panel(s, z+h-.17, width-.14, .07, "978579", .094)


def key(w, s, z, width, h, color, out):
    a, b = width*.32, width*.5
    w.model.quad(w.pt(s-a, z, out), w.pt(s+a, z, out),
                 w.pt(s+b, z+h, out), w.pt(s-b, z+h, out), color)


def street(w, avenue=False, corner=False):
    L = w.length
    c = L/2
    fine = w.model.detail
    for z, h, depth, color in [(0, 1.32, .046, iron), (7.84, .42, .25, rose),
                                (15.65, .27, .28, rose), (19.76, .24, .22, rose)]:
        w.box(c, z, L, depth, h, color, depth*.46)
    if fine:
        for z in (7.65, 8.18, 15.61, 18.83, 19.93):
            w.box(c, z, L, .34, .084, sill if z == 8.18 else rose, .135)

    if corner:
        groups = [[c]]
        w.box(c, 0, 2.44, .24, 3.99, iron, .1)
        w.panel(c, .22, 1.52, 3.29, glass("57727c"), .26)
        key(w, c, 3.58, .43, .8, iron, .32)
        if fine:
            for sign in (-1, 1):
                x = c+sign*.99
                w.box(x, .12, .26, .27, 3.45, metal("484952"), .18)
                m = w.model
                m.quad(w.pt(x-.14, 3.78, .27), w.pt(x, 3.64, .27),
                       w.pt(x+.14, 3.78, .27), w.pt(x, 3.92, .27), "6f7074")
        pane(w, c, 4.36, 1.7, 2.98)
    else:
        # Four paired loft bays on the avenue, three triplets on the cross street.
        n = 4 if avenue else 3
        step = (L-3.22)/n
        start = 0 if avenue else 3.22
        lone = L-1.56 if avenue else 1.56
        groups = [[lone]]
        pane(w, lone, .26, 1.39, 3.53, True)
        pane(w, lone, 4.31, 1.4, 3.03)
        w.box(lone, 3.82, 1.52, .18, .36, iron, .06)
        for j in range(n):
            x = start+step*(j+.5)
            bays = [x-.97, x+.97] if avenue else [x-2.01, x, x+2.01]
            groups.append(bays)
            if avenue:
                pane(w, x, .42, 3.56, 3.35, True)
                pane(w, x, 4.32, 3.56, 3.04, True)
                w.box(x, 3.79, 3.65, .2, .51, iron, .06)
            else:
                for k, b in enumerate(bays):
                    pane(w, b, 4.36, 1.43, 2.99)
                    if k == 1:
                        w.box(b, 0, 1.79, .21, 3.67, iron, .089)
                        w.panel(b, .1, 1.44, 3.38, glass("2f464d"), .23)
                        key(w, b, 3.51, .37, .63, iron, .26)
                        if fine:
                            w.box(b-.57, .97, .05, .16, .96, zinc, .27)
                            w.panel(b, 2.92, 1.48, .085, iron, .26)
                    else:
                        pane(w, b, .16, 1.27, 3.41, True)
        for p in [start+i*step for i in range(n+1)]+([L] if avenue else [0]):
            x = min(L-.43, max(.43, p))
            width = .81 if avenue else .85
            w.box(x, 1.32, width, .19, 6.3, pier, .075)
            w.box(x, 8.26, width*.76, .155, 7.34, pier, .056)
            w.box(x, 15.92, width*.62, .16, 3.84, pier, .06)
            if fine:
                for i in range(13):
                    w.box(x, 1.36+i*.46, width+.025, .175, .39, pier, .14)
                w.box(x, 7.43, width+.18, .36, .19, sill, .11)
                w.box(x, 7.21, .19, .31, .22, rose, .13)
    for bays in groups:
        for b in bays:
            for z, h in [(8.89, 2.37), (12.47, 2.37), (16.29, 2.25)]:
                pane(w, b, z, 1.65 if corner else 1.38, h)
        x = (bays[0]+bays[-1])/2
        if not corner:
            width = bays[-1]-bays[0]+1.73
            w.box(x, 15.05, width, .19, .55, pier, .076)
            key(w, x, 15, .45, .88, rose, .34)
            if fine:
                key(w, x, 15.08, .12, .75, sill, .36)


def build(m):
    m.prism(shell, 0, 20, clay, "a69180")
    m.prism([shell[5], shell[4], shell[7], shell[6]], 0, 7.8, clay, roof)
    walls = m.walls(shell)
    street(walls[0], avenue=True)
    street(walls[1], corner=True)
    street(walls[2])
    for i, n in [(8, 5), (10, 2), (12, 5), (5, 2)]:
        w = walls[i]
        for j in range(n):
            for z in (8.96, 12.54, 16.36):
                pane(w, (j+.5)*w.length/n, z, 1.27, 2.13)

    m.prism(loft, 20, 26.8, zinc, roof)
    for i, w in enumerate(m.walls(loft)):
        if i in (7, 8, 9, 10, 11, 12, 13) or w.length < 2:
            continue
        n = ceil(w.length/2.25)
        step = (w.length-.38)/n
        assert step > .45
        for j in range(n):
            s = .19+(j+.5)*step
            for z in (20.12, 23.45):
                w.panel(s, z, step-.07, 2.86, room_window("507487", *w.pt(s, z)), .04)
                if m.detail:
                    w.panel(s, z+2.31, step-.07, .065, zinc, .074)
                    w.box(s-step/2, z, .062, .13, 2.86, zinc, .044)
        if m.detail:
            w.box(w.length/2, 26.59, w.length, .2, .21, "eeeadf", .07)
    m.box(12.7365, -10.317, 20, 4.773, 4.954, 7.1, "d8cdbd", top=roof)
    m.box(12.7365, -5.7, 20, 4.773, 4.28, 9.9, "c9c2b6", top=roof)
    # Street face of the service bay terminates the parapet.
    m.wall((10.36, -12.795), (15.11, -12.795)).panel(2.38, 23.75, 1.47, .57, iron, .04)

    for w in walls[:3]:
        length = min(w.length, 20.15) if w is walls[2] else w.length
        count = ceil(length/1.84)
        w.box(length/2, 20.95, length, .07, .074, iron, -.18)
        for j in range(count+1):
            w.box(j*length/count, 20, .067, .07, .95, iron, -.18)
        if m.detail:
            for z in (20.31, 20.61):
                w.box(length/2, z, length, .045, .044, zinc, -.18)
        if length > 5:
            w.box(length*.49, 20, length*.79, .7, .45, "785848", -.88)
            for j in range(count-2):
                w.box(length*(.095+.79*(j+.5)/(count-2)), 20.45,
                      length*.79/(count-2), .63, .55+.17*(j%3), ("667447","788454")[j%2], -.88)

    for x, y in [(1, -3), (4, -3), (7, -3), (8.8, -.42), (8.8, 5)]:
        m.box(x, y, 26.8, 1.68, 1.63, .28, iron)
        m.box(x, y, 27.08, 1.36, 1.32, .83, "aaa9a3")
        if m.detail:
            m.column(x, y, 27.91, .51, .07, iron, 12)
            for k in range(4):
                m.box(x, y-.65, 27.2+k*.16, 1.15, .12, .063, metal("555d62"))
    m.box(-3.75, 5.35, 20, 4.2, 2.42, .39, zinc)
    for k in range(6):
        m.box(-5.45+k*.68, 5.35, 20.39, .56, 2.21, .1, glass("69848b"))
