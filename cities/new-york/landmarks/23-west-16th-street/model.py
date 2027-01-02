"""West end of the surviving flat-front Greek Revival trio."""
from art import brick, glass, metal, room_window

PLACE = dict(name="23 West 16th Street", group="building",
             at=[-73.9942278, 40.73822113], angle=-29.09,
             replace=[[0, 0, 2, 2]], view=[0, -7.8, 9, 20.24, 42, 19])

iron = metal("293238")
stone, edge = "805f51", "aa8974"
sash, slate = "ece5d5", "39404a"
bays = (-2.37, .04, 2.42)
front = -10.59


def opening(m, wall, x, z, w, h, cols, rows, street=True):
    s = x + 3.725
    assert w > .24 and h > .24 and 0 < s-w/2 < s+w/2 < wall.length
    tint = room_window("688599", *wall.pt(s, z+h*(.4 if street else .6)))
    wall.panel(s, z-.06, w+.12, h+.12, "432f2a", .025)
    wall.panel(s, z, w, h, sash, .055)
    wall.panel(s, z+.08, w-.16, h-.16, tint, .084)
    wall.box(s, z-.13, w+.22, .24, .13, stone, .085)
    if street:
        wall.box(s, z+h+.05, w+.24, .21, .2, stone, .08)
        wall.box(s, z+h+.25, w+.37, .32, .095, edge, .12)
    wall.panel(s, z+h/2-.04, w-.14, .08, sash, .12)
    if m.detail:
        for i in range(1, cols):
            wall.panel(s+w*(i/cols-.5), z+.06, .065 if cols == 2 else .03,
                       h-.12, sash, .145)
        for i in range(1, rows):
            if i*2 != rows:
                wall.panel(s, z+h*i/rows-.018, w-.14, .036, sash, .12)
        if street:
            wall.box(s, z+h+.17, w+.29, .075, .06, "61473f", .2)


def entrance(m, f):
    x = bays[0]
    s = x+3.725
    f.panel(s, 2.22, 2.04, 3.79, "271f21")
    f.panel(s, 2.3, 1.05, 2.9, "233939", .075)
    f.panel(s, 5.45, 1.85, .5, glass("394754"), .08)
    f.box(s, 5.28, 1.99, .18, .17, slate, .14)
    for side in (-1, 1):
        f.panel(s+side*.81, 2.42, .25, 2.78, glass("34454a"), .072)
        f.box(s+side*.61, 2.29, .14, .16, 2.99, slate, .11)
        f.box(s+side*1.11, 2.17, .24, .31, 3.85, stone, .12)
        f.box(s+side*1.1, 4.65, .14, .19, .32, iron, .36)
        f.panel(s+side*1.1, 4.7, .09, .21, "eec587", .47)
        if m.detail:
            f.box(s+side*.61, 5.1, .24, .23, .16, "535051", .14)
            f.panel(s+side*.35, 5.45, .04, .5, slate, .11)
            for z, h in ((2.51, .72), (3.46, 1.16), (4.8, .29)):
                f.box(s+side*.25, z, .38, .055, h, "172728", .1)
    f.box(s, 6.02, 2.58, .39, .32, stone, .14)
    f.box(s, 6.34, 2.63, .43, .08, edge, .145)

    # Ten stone risers below the landing.
    m.box(x, front-.54, 0, 2.13, 1.1, 2.28, stone)
    for i in range(10):
        y = front-3.94+i*.30
        m.box(x, y, 0, 2.13, .30, .228*(i+1), stone)
        if m.detail:
            m.box(x, y-.14, .228*(i+1)-.055, 2.16, .10, .055, edge)
    for a in (x-.98, x+.98):
        m.box(a, front-.54, 3.11, .08, 1.12, .08, iron)
        m.beam((a, front-4, .97), (a, front-1.09, 3.15), .06, iron, 6)
        count = 20 if m.detail else 5
        for i in range(count+1):
            t = i/count
            m.box(a, front-4+2.91*t, 2.18*t, .06, .06, 1, iron)
        m.box(a, front-4, .18, .13, .13, .96, iron)
        if m.detail:
            for i in range(1, 7):
                m.box(a, front-.15*i, 2.28, .045, .045, .85, iron)


def veranda(m):
    y = front-1.04
    m.box(1.26, front-.54, 2.1, 4.8, 1.12, .18, slate)
    for x in (-1.05, 1.26, 3.57):
        m.box(x, y, 0, .09, .09, 2.1, iron)
        m.box(x, y, 1.88, .22, .22, .22, iron)
    for z in (2.37, 3.16):
        m.box(1.26, y, z, 4.75, .08, .07, iron)
        for x in (-1.05, 3.57):
            m.box(x, front-.52, z, .065, 1.06, .065, iron)
    for i in range(13):
        x = -1.05+.385*i
        m.box(x, y, 2.28, .045, .045, .9, iron)
        if i and m.detail:
            for sign in (-1, 1):
                mid = (x-.1925, y, 2.8+sign*.30)
                for end in (x, x-.385):
                    m.beam((end, y, 2.8), mid, .025, iron, 4)
    # Narrow planted strip behind the areaway fence.
    m.box(1.24, front-3.25, 0, 4.68, .94, .36, stone)
    for i in range(7):
        m.box(-.72+.65*i, front-3.26, .36, .65, .78,
              .49+.08*(i%3), ("496043", "59754a")[i%2])
    m.box(1.24, front-4, 1.04, 4.76, .07, .07, iron)
    n = 32 if m.detail else 12
    for i in range(n+1):
        m.box(-1.11+4.7*i/n, front-4, 0, .05, .05, 1.18, iron)


def crown(m, f):
    f.box(3.725, 15.64, 7.44, .27, 1.37, slate, .11)
    for z, d, h in ((15.54, .32, .1), (15.82, .36, .08), (16.91, .52, .14),
                    (17.05, .69, .15)):
        f.box(3.725, z, 7.44, d, h, iron, d/2-.015)
    for x in bays:
        s = 3.725+x
        f.panel(s, 16, 1.12, .57, "1e2429", .27)
        f.panel(s, 16.08, .96, .41, room_window("899ca3", *f.pt(s, 16)), .30)
        if m.detail:
            for a in (-.16, .16):
                f.panel(s+a, 16.07, .04, .43, slate, .33)
    for s, w in ((.42, .28), (2.54, .52), (4.95, .52), (7.06, .28)):
        f.model.quad(f.pt(s-w, 16.3, .29), f.pt(s, 16.11, .29),
                     f.pt(s+w, 16.3, .29), f.pt(s, 16.49, .29), "525862")


def build(m):
    clay = brick("b65e49")
    roof = "d4c8b3"
    m.box(0, -2.66, 0, 7.45, 15.86, 17.05, clay, top=roof)
    m.box(0, 7.93, 0, 7.45, 5.32, 11.8, brick("94594b"), top="918980")
    f = m.wall((-3.725, front), (3.725, front))
    f.box(3.725, 0, 7.44, .12, 2.25, stone, .025)
    entrance(m, f)
    for x in bays[1:]:
        s = x+3.725
        f.panel(s, .27, 1.28, 1.53, glass("343939"), .12)
        if m.detail:
            for i in range(-4, 5):
                f.panel(s+i*.14, .26, .04, 1.55, iron, .15)
        opening(m, f, x, 2.44, 1.28, 3.53, 2, 4)
        for side in (-1, 1):
            a = s+side*.94
            f.box(a, 2.43, .51, .13, 3.52, slate, .065)
            if m.detail:
                for i in range(29):
                    f.panel(a, 2.52+i*.117, .41, .048, "202b32", .159)
    for x in bays:
        opening(m, f, x, 7.93, 1.25, 2.57, 3, 4)
        opening(m, f, x, 12.34, 1.2, 1.97, 2 if x < 0 else 3, 4)
    if m.detail:
        f.box(7.23, 2.3, .08, .13, 13.24, iron, .05)
        for s, z in ((4.96, 6.06), (6.15, 7.36), (6.15, 15.25)):
            f.box(s, z, .74, .35, .45, stone, .16)
            for i in range(5):
                f.panel(s, z+.06+i*.075, .64, .044, iron, .36)
    veranda(m)
    crown(m, f)
    for y, levels in ((10.59, (.65, 4, 8.15)), (5.27, (12.75,))):
        rear = m.wall((3.725, y), (-3.725, y))
        for z in levels:
            for x in bays:
                opening(m, rear, x, z, 1.13, 1.81, 2, 2, False)

    for x in (-3.6, 3.6):
        m.box(x, -2.66, 17.05, .21, 15.86, .15, edge)
        m.box(x, 7.93, 11.8, .21, 5.32, .16, stone)
    m.box(0, 10.47, 11.8, 7, .22, .16, stone)
    m.box(-.57, -6.7, 17.05, 2.41, 1.95, .36, stone)
    m.box(-.57, -6.7, 17.41, 2.24, 1.8, .13, glass("475666"))
    if m.detail:
        for x in (-1.13, -.57, -.01):
            m.box(x, -6.7, 17.54, .055, 1.82, .055, iron)
    for x, y in ((3.15, -3.7), (-3.14, -1.53), (3.15, 3.65)):
        m.box(x, y, 17.05, .76, 1.16, 1.16, brick("925542"))
        m.box(x, y, 18.21, .91, 1.27, .14, edge)
        for dy in (-.25, .25):
            m.column(x, y+dy, 18.35, .19, .32, iron, 8)
    for y in (1, 3.42):
        m.box(-2.08, y, 17.05, .87, .85, .4, "b0a697")
        m.column(-2.08, y, 17.45, .3, .1, iron, 10)
