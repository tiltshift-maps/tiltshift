"""Through store and lofts on Broadway and Mercer, block 474."""
from art import brick, glass, metal, room_window

PLACE = dict(name="481 Broadway / 54 Mercer Street", group="building",
             at=[-74.00053045, 40.72171158], angle=57.07056,
             replace=[[0, 0, 1.6, 1.6]], view=[0, -29, 9.4, 20.25, 49, -64])

iron = metal("343439")
edge = metal("555358")
stone = "ac785e"
sill = "c4ad91"
red = brick("a6624e")
roof = "928f86"


def sash(w, x, z, width, height, arched=False):
    assert width > .24 and height > width / 2 + .25
    pane = room_window("536775", *w.pt(x, z))
    shape = w.arch if arched else w.panel
    shape(x, z, width, height, iron, .04)
    shape(x, z+.08, width-.16, height-.16, pane, .07)
    w.box(x, z-.11, width+.23, .24, .13, "89604d" if arched else sill, .07)
    if w.model.detail:
        w.panel(x, z+height*.48, width-.1, .067, iron, .104)
        w.panel(x, z+.06, .058, height-.12, iron, .11)
        if arched:
            w.panel(x, z+height-width/2, width-.1, .075, iron, .105)
        else:
            w.box(x, z+height, width+.26, .16, .17, sill, .045)


def escape(w):
    m = w.model
    for z in (5, 9.1, 13.2):
        w.box(4.04, z-.14, 7.12, 1.04, .14, iron, .51)
        w.box(4.04, z+.94, 7.1, .065, .065, iron, .99)
        count = 36 if m.detail else 10
        for i in range(count+1):
            w.box(.53+7.02*i/count, z, .043, .043, .94, iron, .99)
        for x in (.53, 7.55):
            w.box(x, z+.94, .06, .96, .06, iron, .48)
            if m.detail:
                m.beam(w.pt(x, z-.7), w.pt(x, z-.12, .9), .052, iron, 4)
        if z < 13:
            for d in (.26, .81):
                for rise in (0, .84):
                    m.beam(w.pt(2.22, z+rise, d), w.pt(5.86, z+4.1+rise, d),
                           .04 if rise else .09, iron, 4)
                for i in range(5):
                    w.box(2.22+.91*i, z+1.025*i, .05, .05, .84, iron, d)
            if m.detail:
                for i in range(1, 17):
                    w.box(2.22+3.64*i/17, z+4.1*i/17-.06, .25, .6, .065, edge, .535)
    for x in (6.82, 7.28):
        w.box(x, 3.75, .055, .062, 10.9, edge, 1.035)
    for i in range(34 if m.detail else 17):
        w.box(7.05, 3.85+i*(.32 if m.detail else .64), .46, .05, .045, edge, 1.035)


def broadway(w):
    m = w.model
    w.panel(4.04, 0, 8.08, 4.55, iron)
    w.box(4.04, 3.67, 8.01, .32, .91, iron, .15)
    for x, width, door in ((1.31, 2.04, False), (3.45, 1.74, True),
                           (5.59, 2.04, False), (7.35, .98, True)):
        base = .09 if door else .51
        if not door:
            w.box(x, 0, width, .2, 3.67, iron, .095)
            if m.detail:
                w.panel(x, .14, .76, .18, edge, .22)
        depth = .08 if door else .22
        w.panel(x, base, width, 3.6-base, room_window("547182", *w.pt(x, base)), depth)
        w.panel(x, 2.5 if door else 2.91, width, .085, iron, depth+.03)
        if m.detail and door:
            w.box(x+.32, .95, .044, .18, .49, sill, .15)
            w.box(x, 0, width, .36, .085, edge, .17)
    for x in (.15, 2.455, 4.445, 6.735, 7.96):
        w.box(x, 0, .21, .26, 3.67, iron, .115)
        if m.detail:
            w.box(x, .04, .16, .06, .45, edge, .25)
            w.box(x, 3.41, .23, .34, .2, edge, .16)
            m.beam(w.pt(x, 1.56, .23), w.pt(x, 1.56, .3), .095, edge, 8)
    for x in (1.59, 4.04, 6.49):
        for z, h in ((5.09, 3.31), (9.23, 3.12), (13.37, 2.9)):
            sash(w, x, z, 1.31, h, True)
    w.box(4.04, 17.43, 8.04, .32, .24, "895b49", .08)
    escape(w)


def mercer(w):
    for x in (1.04, 3.04, 5.04, 7.04):
        for z in (4.52, 7.6, 10.68, 13.76):
            sash(w, x, z, 1.13, 2.03)
    for x, width in ((1.39, 1.39), (3.76, 1.76), (6.59, 1.47)):
        sash(w, x, .46, width, 3.08)
    wine = "812535"
    w.box(3.76, 0, 1.91, 1.32, 2.96, wine, .65)
    w.box(3.76, 2.96, 2.01, 1.42, .1, "a53943", .69)
    for x, width in ((3.18, .29), (4.1, .96)):
        w.panel(x, .83, width, 1.73, glass("465157"), 1.34)
    if w.model.detail:
        for x in (2.8, 4.72):
            w.box(x, .86, .04, 1.02, 1.72, glass("4d5960"), .66)
        w.box(4.53, 1.12, .05, .16, .44, sill, 1.365)
    for i in range(3):
        w.box(6.59, i*.15, 1.58, .26, .15, "867c73", .65-i*.26)


def build(m):
    for lo, hi, h in ((-30.4, -3, 17.7), (-3, 18.1, 8.2), (18.1, 30.4, 16.8)):
        y = (lo+hi)/2
        m.box(0, y, 0, 8.08, hi-lo, h, red, top=roof, bottom=False)
        for x in (-3.93, 3.93):
            m.box(x, y, h, .22, hi-lo, .31, "ad9886")
    front = m.wall((-4.04, -30.4), (4.04, -30.4))
    front.panel(4.04, 4.55, 8.08, 13.15, stone, .018)
    broadway(front)
    mercer(m.wall((4.04, 30.4), (-4.04, 30.4)))
    for y, sign in ((-3, 1), (18.1, -1)):
        court = m.wall((4.04*sign, y), (-4.04*sign, y))
        for x in (1.75, 4.04, 6.33):
            for z in (9.54, 13.41):
                sash(court, x, z, 1.25, 2.3)
    # Low link in shadow between loft blocks. Raised lights and plant are estimates.
    for y in (1, 8, 14):
        m.box(0, y, 8.2, 3.6, 3.6, .32, edge, top=glass("758990"))
        if m.detail:
            for x in (-.86, 0, .86):
                m.box(x, y, 8.52, .06, 3.58, .07, iron)
    for x, y, h in ((-2, -6, 17.7), (1, -8, 17.7), (-1, 22, 16.8)):
        m.box(x, y, h, 1.67, 2, .22, edge)
        m.box(x, y, h+.22, 1.45, 1.78, .77, "c5bfb1")
        m.column(x, y, h+.99, .51, .09, iron, 12 if m.detail else 6)
        if m.detail:
            for i in range(4):
                m.box(x, y-.92, h+.32+i*.15, 1.19, .08, .06, edge)
