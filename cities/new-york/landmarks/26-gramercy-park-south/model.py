"""Irving House. Local north looks across the park."""
from math import pi, cos, sin
from art import ashlar, brass, brick, glass, metal, room_window, warm

PLACE = dict(name="The Irving (26 Gramercy Park South)", group="building",
             at=[-73.98566204, 40.7370561], angle=-28.565,
             replace=[[0, 0, 2, 2]], view=[0, 12, 17, 19.39, 55, -155])

# CCW roof outlines in street axes. Keep the two narrow, unequal light courts.
park = [(-4, 19.795), (-2.88, 19.795), (-2.88, 16.6), (-.74, 16.6),
        (-.74, 14.939), (2.579, 14.939), (2.579, 19.795),
        (4.287, 19.795), (4.287, 27.832), (-4, 27.832)]
north = [(-4.675, .46), (4.183, .46), (4.183, 8.812), (2.579, 8.812),
         (2.579, 11.13), (4.183, 11.13), (4.183, 14.939)] + park[4:1:-1] + [
         (-2.88, 14.489), (-3.677, 14.489), (-3.677, 11.762),
         (-3.094, 11.762), (-3.094, 8.812), (-4.675, 8.812)]
link = [(-4.675, -3.671), (4.183, -3.671), (4.183, .46), (-4.675, .46)]
south = [(-4.65, -11.488), (-2.555, -11.488), (-2.555, -19.031),
         (-.43, -19.031), (-.43, -16.507), (2.75, -16.507),
         (3.656, -15.939), (3.656, -14.089), (3.242, -13.824),
         (2.461, -13.824), (2.461, -11.489), (5.021, -11.489),
         (5.021, -3.671), (-4.65, -3.671)]
street = [(-4.65, -26.875), (5.021, -26.875), (5.021, -19.032),
          (2.75, -19.032)] + south[5:2:-1] + [(-4.65, -19.031)]

cream, trim, iron = 'ead6b7', 'fff0d2', metal('302c31')
side = brick('b99074')
red = brick('a55141')
gold = brass('c89650')


def sash(w, x, z, width, height, arch=False):
    pane = room_window('547083', *w.pt(x, z))
    if arch:
        w.arch(x, z, width, height, iron, .065)
        w.arch(x, z+.09, width-.18, height-.18, pane, .1)
    else:
        if w.model.detail:
            w.panel(x, z, width, height, iron, .07)
        w.panel(x, z+.09, width-.18, height-.18, pane, .11)
    if w.model.detail:
        w.panel(x, z+height*.44, width, .085, iron, .145)
        if width > 1:
            for d in (-.15, .15):
                w.panel(x+width*d, z+height*.44, .045, height*.44, iron, .145)


def portal(m, w):
    c = w.length/2
    w.panel(c, .8, 1.85, 2.85, iron, .1)
    for sign in (-1, 1):
        x = c + sign*.427
        w.panel(x, 1.08, .73, 2.05, glass('765339'), .15)
        w.panel(x, .89, .78, .16, gold, .17)
        w.panel(c+sign*.12, 1.7, .06, .59, gold, .21)
        w.box(c+sign*1.41, 0, .36, 1.7, 1.37, cream, .85)
        w.box(c+sign*1.41, 1.37, .45, 1.8, .12, trim, .9)
        w.box(c+sign*1.84, 0, .08, .08, 3.73, gold, 4.1)
        x = c+sign*3.88
        w.box(x, 2.55, .22, .3, .4, warm('ffd996'), .21)
        w.box(x, 2.95, .32, .38, .1, iron, .21)
        if m.detail:
            for z in (.24, 1.27, 1.39):
                w.box(c+sign*2.85, z, 2.48, .055, .055, iron, 1.69)
            for i in range(16):
                w.box(c+sign*(1.68+i*.155), 0, .04, .045, 1.49, iron, 1.69)
    for i in range(5):
        w.box(c, i*.17, 2.48, 1.68-i*.29, .17, '494247', .84-i*.145)
    # Shallow segmental canvas hood with a filled valance.
    for i in range(10):
        def roof(j, out):
            u = j/5-1
            return w.pt(c+1.9*u, 4.42-.55*u*u, out)
        a, b = roof(i, 4.18), roof(i+1, 4.18)
        m.quad(roof(i, 0), a, b, roof(i+1, 0), '392e30')
        m.quad((*a[:2], 3.62), (*b[:2], 3.62), b, a, '302628')
    w.box(c, 3.61, 3.8, 4.18, .05, '392e30', 2.09)


def frontage(m, w):
    c = w.length/2
    w.panel(c, 0, w.length, 7.8, ashlar('e7d3b6'), .025)
    w.panel(c, 7.8, w.length, 24.6, red, .025)
    for z, h in [(4.56, .16), (7.65, .27), (21.45, .18), (24.6, .45),
                 (28.32, .13), (32.25, .16)]:
        w.box(c, z, w.length, .27, h, cream, .1)
        if m.detail:
            w.box(c, z+h, w.length, .39, .07, trim, .15)
    for i in (-1, 0, 1):
        x = c+i*2.59
        if i:
            sash(w, x, 1.22, 1.59, 2.17)
        sash(w, x, 4.91, 1.62, 2.03)
        if m.detail:
            for z in (3.4, 6.96):
                w.box(x, z, .32, .23, .49, trim, .12)
    portal(m, w)
    for x in (.19, w.length-.19):
        if m.detail:
            for i in range(48):
                w.box(x, 7.92+i*.347, .36, .16, .277, cream, .06)
        else:
            w.panel(x, 7.92, .35, 16.6, cream, .06)
    for z in (25.68, 26.4, 27.54, 29.02, 29.74, 30.88):
        w.panel(c, z, w.length, .14, cream, .055)
    for i in range(4):
        x = c+(i-1.5)*1.91
        for j, z in enumerate((7.98, 11.37, 14.76, 18.15, 21.68, 25.09, 28.51)):
            h = 2.05 if j < 4 else 2.15 if j == 4 else 1.86
            sash(w, x, z, 1.07, h, j == 4)
            w.box(x, z-.1, 1.22, .23, .105, cream, .1)
            top = z+h
            if j == 4:
                for k in range(9):
                    def pt(t, r):
                        return w.pt(x+r*cos(t*pi/9), top-.535+r*sin(t*pi/9), .15)
                    m.quad(pt(k, .55), pt(k, .76), pt(k+.93, .76), pt(k+.93, .55), trim)
                for d in (-.64, .64):
                    for k in range(5):
                        w.panel(x+d, z+k*.32, .21, .26, cream, .14)
                top += .18
            else:
                m.quad(w.pt(x-.54, top, .14), w.pt(x+.54, top, .14),
                       w.pt(x+.78, top+.38, .14), w.pt(x-.78, top+.38, .14), cream)
            w.box(x, top, .26, .26, .74, trim, .13)
            if m.detail:
                w.box(x, top+.58, .39, .33, .13, cream, .17)
                w.box(x, top+.16, .16, .15, .23, 'ceb08a', .29)
    for z in (32.53, 33.33):
        w.box(c, z, w.length, .07, .07, iron, -.09)
    for i in range(13):
        w.box(.08+i*(w.length-.16)/12, 32.4, .05, .06, .94, iron, -.09)


def build(m):
    for ring, height, roof in [(park, 32.4, '807369'), (north, 35.8, 'ede4d2'),
                               (link, 7.5, '756459'), (south, 35.8, 'd4c2aa'),
                               (street, 33.6, '695e58')]:
        m.prism(ring, 0, height, side, roof)
    frontage(m, m.wall(park[8], park[9]))
    rear = m.wall(street[0], street[1])
    rear.panel(4.83, 0, 9.66, 33.6, brick('965545'), .02)
    rear.panel(4.83, 0, 9.66, 4.39, ashlar('ceb89e'), .04)
    for z in (4.4, 7.74, 28.16, 31.8, 33.44):
        rear.box(4.83, z, 9.66, .3, .16, cream, .1)
    rear.box(4.83, 0, 1.86, .28, 3.25, iron, .15)
    rear.panel(4.83, .3, 1.46, 2.62, glass('57463c'), .32)
    for i in range(4):
        x = (1.2, 3.29, 6.37, 8.46)[i]
        for j in range(9):
            z = 1.22 if not j else 4.94+(j-1)*3.39
            sash(rear, x, z, 1.26, 2)
            if m.detail:
                rear.box(x, z+2, 1.49, .17, .21, cream, .1)
    # Paired stacks in the returns, and inward-facing windows over the passage.
    for ring, edge, count, first in [
            (park, 5, 2, 0), (park, 1, 1, 0), (north, 1, 3, 0),
            (north, 3, 1, 0), (north, 4, 1, 0), (north, 11, 1, 0),
            (north, 13, 1, 0), (north, 15, 3, 0), (north, 0, 4, 2),
            (south, 12, 4, 2), (south, 11, 3, 5), (south, 1, 3, 0),
            (south, 9, 1, 0), (south, 6, 1, 0), (street, 4, 1, 0),
            (street, 1, 2, 5), (street, 7, 2, 6)]:
        wall = m.wall(ring[edge], ring[(edge+1) % len(ring)])
        for i in range(count):
            for j in range(first, 10 if ring in (north, south) else 9):
                sash(wall, wall.length*(i+.5)/count, 1.36+3.42*j, .92, 1.78)
    # Terrace, glazed ridge, round vent and southern service covers.
    m.box(.2, 23.22, 32.4, 6.8, 5.68, .1, 'a38268')
    for i in range(4):
        m.box(-2.4+i*1.65, 20.95, 32.5, 1.19, .6, .36, '685247')
        m.box(-2.4+i*1.65, 20.95, 32.86, 1.12, .56, .4, '626c42')
    m.box(-.35, 4, 35.8, 4.48, 1.83, .46, 'b0aaa1', top=glass('50616a'))
    for i in range(5):
        m.box(-2.55+i*1.1, 4, 36.26, .065, 1.85, .04, trim)
    m.column(-1.04, 9, 35.8, .83, .5, metal('998171'), 12)
    m.box(.46, -7.69, 35.8, 2.12, 5.25, .5, 'b7ab97', top='ede3cf')
    for x, y in [(-2.96, -22), (2.8, -24.5), (1.9, -21)]:
        m.box(x, y, 33.6, 1.56, 1.22, .61, metal('978b80'))
        m.box(x, y, 34.21, 1.34, 1, .08, '504c48')
