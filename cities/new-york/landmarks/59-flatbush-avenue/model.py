"""Narrow through-block offices between Flatbush and Rockwell Place."""
from art import ashlar, brick, glass, metal, room_window

SW = (-9.6446, -5.6843)
SE = (11.5, -.1604)
# Intersections of the two frontage lines with the inward offset of
# command 203. Follow all five faces, east to west, with 10 mm air.
NE = (10.949532, 4.934443)
NW = (-12.175089, -1.087875)
PLAN = [SW, SE, NE, (6.537472, 3.815893), (2.349985, 2.690896),
        (-5.212556, .753386), (-10.024971, -.496592), NW]

PLACE = dict(name="98 Rockwell Place", group="building",
             at=[-73.97935771, 40.68718391], angle=0,
             frame=320, view=[7, 1.9, 15, 20.02, 43, -74],
             replace=[[0, 0, 1, 1]])

iron = metal("383537")
sill = "c2b6a1"
red = brick("b67556")
slate = "47484a"


def sash(w, x, z, width, vent, close):
    # Each transom belongs to the room below it.
    h = 2.24 if vent else 2.02
    w.panel(x, z, width, h, iron, .047)
    pane = room_window("506170", *w.pt(x, z))
    w.panel(x, z+.08, width-.16, h-.16-vent, pane, .098)
    w.box(x, z-.09, width+.12, .24, .11, sill, .066)
    if close:
        w.box(x, z+.87, width-.1, .165, .064, iron, .051)
        w.box(x, z+h, width+.16, .17, .12, brick("96533e"), .018)
        for side in (-1, 1):
            w.box(x+side*(width/2-.034), z, .068, .15, h, iron, .05)
        if vent:
            for i in range(3):
                w.panel(x, z+h-.13-i*.115, width-.15, .045, "686466", .115)
            if width > 1.2:
                w.panel(x-.28, z+h-vent, .055, vent, "81756d", .122)


def build(m):
    m.prism(PLAN, 0, 26.21, red, cap="696463")
    east, west = m.wall(SE, NE), m.wall(NW, SW)
    south = m.wall(SW, SE)

    # The first bay on Rockwell is blind, with patches of lighter infill.
    for i in range(6):
        z = 5.16 + 3.43*i
        east.panel(1.29, z, 1.00, 2.15, brick("c98460"), .04)
        sash(east, 2.67, z, 1.19, .4 if i else 0, m.detail)
        sash(east, 4.18, z, .87, .4 if i else 0, m.detail)
        for x in (1.12, 2.62, 4.12):
            sash(west, x, z+.12, 1.04, 0, m.detail)
    east.box(.68, 5, .19, .15, 20.55, brick("a8694d"), 0)
    for w in (west, east):
        mid = w.length/2
        w.box(mid, 25.61, w.length-.28, .24, .21, brick("975d48"), .04)
        w.box(mid, 26.09, w.length-.28, .32, .16, sill, .07)
        if m.detail:
            for i in range(17):
                w.box(mid+(i-8)*.28, 25.43, .14, .17, .18, red, .049)

    # Polished stone surround and two contrasting leaves in a deep portal.
    east.box(2.56, 0, 4.90, .19, 4.97, ashlar("585b59"), .053)
    east.box(2.56, 4.97, 4.90, .29, .13, "91877b", .069)
    east.box(3.42, .02, 2.24, .21, 2.9, iron, .139)
    for x, paint in [(2.92, glass("3b4448")), (3.92, metal("979791"))]:
        east.panel(x, .14, .92, 2.59, paint, .28)
        if m.detail:
            for j in range(4):
                east.box(x, .28+j*.63, .94, .12, .074, "aca89e", .237)
            east.box(x, .07, .94, .11, .2, metal("777474"), .24)
    east.box(3.42, 3.83, 2.28, .18, .37, iron, .147)
    if m.detail:
        for j in range(3):
            east.panel(3.42, 3.88+j*.11, 2.19, .04, "85827b", .272)
        east.box(3.73, 3.34, .53, .39, .13, metal("bbb6ad"), .26)
        east.box(4.79, 1.23, .18, .16, .53, sill, .16)

    # Flatbush shopfront and unlettered south facing sign.
    west.box(2.62, 0, 4.99, .23, 4.99, "584944", .045)
    west.box(2.62, 3.53, 4.86, .34, 1.12, metal("343c42"), .15)
    for i in range(4):
        x = .89 + i*1.15
        west.panel(x, .16 if i == 0 else .51, 1.04, 3.21 if i == 0 else 2.86,
                   glass("49616b"), .2)
        if m.detail:
            west.box(x, 2.61, 1.07, .14, .09, iron, .16)
    south.box(15.78, 18.6, 11.59, .17, 7.31, "72655c", .02)
    south.panel(15.78, 18.78, 11.27, 6.95, "d3c4ac", .14)

    # Registered high roof, keeping its oblique street termination.
    high = [south.xy(10.1), SE, east.xy(3.30), south.xy(10.1, -3.26)]
    m.prism(high, 26.21, 30.765, brick("a66349"), cap=slate)
    lid = m.wall(high[0], SE)
    for t in (1.9, 5.12, 8.34):
        lid.box(t, 30.765, 3.08, 2.80, .09, metal("41444a"), -1.60)
        for a in ((-1, 0, 1) if m.detail else (0,)):
            lid.box(t+a, 30.855, .05, 2.70, .045, "807d76", -1.60)
    for i, wall in enumerate(m.walls(PLAN)):
        left = .16 if i <= 2 or i == 7 else 0
        right = .16 if i <= 1 or i >= 6 else 0
        wall.box((wall.length+left-right)/2, 26.21, wall.length-left-right, .16, .59, "b4a394", -.09)
    south.box(8.98, 26.21, 1.87, 2.96, 1.33, metal("999992"), -2.44)
    south.box(8.98, 27.54, 2.01, 3.07, .14, "d0cabc", -2.44)
    for distance in (1.75, 3.13):
        m.column(*south.xy(8.98, -distance), 27.68, .55, .11, iron, 12)
        if m.detail:
            m.column(*south.xy(8.98, -distance), 27.79, .17, .06, "9b9994", 8)
