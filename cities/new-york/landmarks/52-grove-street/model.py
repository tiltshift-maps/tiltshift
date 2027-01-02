"""The little wedge at Grove and Seventh Avenue South."""
from art import brick, glass, lit, room_window, window

PLACE = dict(name="52 Grove Street · Bar Pisellino", group="building",
             at=[-74.00347596, 40.73293071], angle=0,
             view=[3, 3, 5.6, 19.8, 57, -119], replace=[[0, 0, 2, 2]])

TIP = (-1.6643, -18.2773)
EAST = (11.8935, 12.0249)
NORTH = (11.2624, 13.54)
WEST = (-11.0454, 4.248)
# Retain the common footprint at 315. Meet the tile grid along command 463.
PLAN = [TIP, EAST, NORTH, WEST, (-9.5357, .6233), (-2.0351, -17.3666)]
COURSE = "dac6a9"
SASH = "246146"
IRON = "21212a"
BRASS = "cba369"


def apartments(m, w, bays, width):
    w.box(w.length/2, 5.12, w.length, .17, .12, COURSE)
    for i, s in enumerate(bays):
        for level, z in enumerate((5.24, 8.72)):
            h = 2.47 if not level else 2.04
            tint = room_window(("4c6868", "506565", "405757")[(i+level)%3], *w.pt(s, z))
            split = i == 1 and w.a == NORTH
            panes = 1 if width < 1.2 else 3
            step = width / panes
            if not split:
                w.panel(s, z, width, h, SASH, .036)
            for j in range(panes):
                if split:
                    if j == 1:
                        continue
                    w.panel(s+(j-1)*step, z, step, h, SASH, .036)
                x = s + (j-(panes-1)/2)*step
                w.panel(x, z+.08, step-.11, h-.16, tint, .066)
                w.panel(x, z+h*.48, step-.09, .06, SASH, .092)
                if m.detail:
                    if level == 0:
                        w.panel(x, z+1.87, step-.09, .075, SASH, .10)
                    w.panel(x, z+.11, .035, h-.22, "859f87", .099)
            if level:
                w.box(s, z-.095, width+.08, .19, .095, "ac9980")
            if m.detail:
                w.box(s, z+h, width+.03, .14, .065, "654733")
                for side in (-1, 1):
                    w.box(s+side*(width/2-.024), z+.01, .06, .16, h-.02, SASH)
    if len(bays) == 1:
        markers = bays
    else:
        markers = [.46] + [(a+b)/2 for a,b in zip(bays,bays[1:])] + [w.length-.46]
    for s in markers:
        if len(bays) > 1:
            w.box(s, 4.89, .75, .23, .23, COURSE)
            w.box(s, 4.72, .32, .28, .4, "c4ae94")
            w.box(s, 5.24, .78, .21, .56, COURSE)
            if m.detail:
                w.box(s, 5.26, .34, .255, .55, "e6d3b6")
        w.box(s, 11.64, .46, .38, .79, COURSE, -.04)
        w.box(s, 11.43, .22, .49, 1.17, "cbb597", -.055)
        if m.detail:
            w.box(s, 12.6, .24, .5, .075, COURSE, -.055)


def shop(m, w, a, b, count, door=None, canopy=True, left=0, right=0):
    span = b-a
    mid = (a+b)*.5
    step = span/count
    assert span > .5 and step > .25
    w.panel(mid, .02, span, 3.1, IRON, .04)
    for i in range(count):
        s = a+step*(i+.5)
        z = .26 if i == door else .48
        pane = room_window("364448", *w.pt(s,z))
        if w.a == EAST or (w.a == TIP and b == w.length and i == 3):
            pane = window("604833")
        w.panel(s, z, step-.09, 3.05-z, pane, .073)
        if i != door:
            w.box(s, .025, step-.012, .18, .395, "918372", .013)
            if m.detail:
                w.panel(s, .11, .35*step, .17, IRON, .134)
        else:
            w.panel(s, 1, step-.07, .09, IRON, .103)
            w.panel(s, 1.15, step*.67, .044, BRASS, .11)
        if m.detail:
            w.box(s-step*.5+.035, .05, .058, .17, 3.02, IRON, .046)
            w.panel(s, 2.51, step-.055, .055, IRON, .105)
    w.box(mid, 3.1, span, .23, .88, IRON, .045)
    if m.detail:
        for z in (3.22, 3.83):
            w.panel(mid, z, span-.12, .032, BRASS, .185)
        w.box(mid, 3.98, span, .32, .075, "312d2e", .055)
    if not canopy:
        return
    # Mitred fabric panels share their outer corners over the diagonal doorway.
    l, r = a-left, b+right
    m.quad(w.pt(l, 2.81, 1.32), w.pt(r, 2.81, 1.32),
           w.pt(b, 3.15), w.pt(a, 3.15), "242432")
    w.panel((l+r)/2, 2.61, r-l, .2, IRON, 1.32)
    if m.detail:
        n = round((r-l)/.32)
        for i in range(n):
            x = l+(r-l)*i/n
            d = (r-l)/n
            m.quad(w.pt(x,2.615,1.32), w.pt(x+d*.32,2.54,1.32),
                   w.pt(x+d*.68,2.54,1.32), w.pt(x+d,2.615,1.32), IRON)
            if i % 3 == 1:
                w.panel(x+d*.5, 2.59, .055, .055, lit("ffd293"), 1.35)


def build(m):
    m.sides(PLAN, 0, PLAN, 12.3, brick("a67c5b"))
    inside = [(-1.656,-17.647), (11.621,12.028), (11.128,13.213), (-10.719,4.113)]
    m.cap(PLAN, 12.3, "baaa96", [inside[::-1]])
    m.sides(inside[::-1], 11.92, inside[::-1], 12.3, "887565")
    m.cap(inside, 11.92, "d5d0c3")
    ave, corner, grove = m.wall(TIP,EAST), m.wall(EAST,NORTH), m.wall(NORTH,WEST)
    apartments(m, ave, [2.54+i*4.06 for i in range(8)], 2.89)
    apartments(m, corner, [.82], .82)
    apartments(m, grove, [2.37+i*3.88 for i in range(6)], 2.67)

    shop(m, ave, .68, 2.72, 2, 1, False)
    shop(m, ave, 3.03, 11.94, 6, 2)
    shop(m, ave, 12.33, 18.3, 4, 3)
    shop(m, ave, 18.75, 24.47, 4, 0, False)
    shop(m, ave, 24.85, ave.length, 5, right=.57)
    shop(m, corner, 0, corner.length, 1, 0, left=.57, right=.55)
    shop(m, grove, 0, 4.04, 2, left=.55)
    shop(m, grove, 4.54, 7.82, 2)
    grove.box(16, .02, 15.94, .15, .41, "a08b73")
    for x in (9.67, 12, 18.54, 21.46):
        grove.panel(x, 1.71, 1.12, 1.83, SASH)
        grove.panel(x, 1.79, .96, 1.65, glass("344b43"), .074)
        grove.box(x, 1.61, 1.25, .26, .1, COURSE)
        if m.detail:
            for i in range(-3,4):
                grove.panel(x+i*.132, 1.74, .036, 1.76, IRON, .107)
    x = 15.16
    grove.box(x, .03, 2.88, .36, 3.88, "857e73")
    grove.panel(x, .07, 2.05, 3.18, "502f24", .205)
    for s in (x-.48,x+.48):
        grove.panel(s, .64, .76, 2.43, glass("393838"), .23)
        if m.detail:
            for z in (1.26,1.92,2.56):
                grove.panel(s, z, .79, .071, "663d2c", .255)
            grove.box(x+(s-x)*2.55, 2.38, .16, .29, .5, lit("ffda97"), .227)

    # Services concentrate on the blind edge, leaving the pale roof field open.
    back = m.wall(WEST,TIP)
    for s, out, size in ((2,-1.85,2.45),(5.15,-1.26,1.72),(10,-1.04,1.12),(20,-1.18,1.15)):
        back.box(s, 11.92, size, 1.26, .81, "807b70", out)
        back.box(s, 12.73, size+.09, 1.36, .13, "b0afa4", out)
        if not m.detail:
            back.box(s, 12.86, size*.82, .72, .035, "797976", out)
        else:
            for j in range(4):
                back.box(s, 12.86, size*.82, .094, .035, "656666", out+.22*j-.33)
    for wall, x in ((ave,6.6),(ave,22.84),(grove,6.25)):
        wall.box(x, 5.28, .73, .56, .45, "bdbcb2", .18)
        if m.detail:
            wall.panel(x, 5.33, .6, .32, "646865", .49)
