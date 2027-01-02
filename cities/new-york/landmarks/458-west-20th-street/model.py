"""West 20th Street co-op. Local north faces the Seminary."""
from art import brick, glass, lit, metal, room_window

PLAN = [(-3.504, -13.649), (2.318, -13.648), (2.317, -4.225),
        (-.011, -4.226), (-.011, -2.636), (4.265, -2.635),
        (4.263, 11.751), (-3.508, 11.749), (-3.507, 11.229)]
PLACE = dict(name="458 West 20th Street", at=[-74.00515763, 40.745426],
             group="building", angle=-29, view=[.38, 7.6, 9.4, 20.32, 60, -146], frame=360,
             replace=[[0, 0, 1, 1]],
             buildingCut=[[(-3.503, -13.645), (-2.92, -13.645),
                           (-2.92, 10.50), (-3.506, 10.50)]])

IRON = metal("272933")
TRIM = "a47761"
DARK = "513930"


def sash(m, wall, s, z, h, w, front=False):
    pane = room_window("547080" if front else "4b626a", *wall.pt(s, z))
    wall.panel(s, z, w, h, IRON, .048)
    wall.panel(s, z+.08, w-.16, h-.16, pane, .08)
    wall.box(s, z-.11, w+.16, .23, .11, TRIM, .09)
    if m.detail:
        wall.panel(s, z+h/2-.04, w-.1, .08, IRON, .12)
        if front:
            for side in (-1, 1):
                wall.panel(s+side*(w-.16)/6, z+.06, .029, h-.12, IRON, .115)
                wall.panel(s, z+h/2+side*h/4, w-.12, .032, IRON, .115)


def entrance(m, wall):
    # Rusticated plinth and shallow, split triangular pediment.
    wall.panel(3.885, 0, 7.76, 2.88, "725144", .02)
    for i in range(1, 5):
        wall.panel(3.885, i*.57, 7.76, .04, "412f2a", .04)
    for s in (3.88, 6.30):
        sash(m, wall, s, .52, 1.73, 1.2, True)
    d = 1.46
    wall.box(d, 0, 1.51, .17, 2.32, IRON, .085)
    wall.panel(d, 1.2, .78, .83, glass("445461"), .19)
    wall.box(d, 2.22, 1.68, .34, .19, "211f23", .14)
    wall.box(d, 0, 1.64, .54, .10, "948579", .27)
    for sign in (-1, 1):
        a, b = d+sign*.78, d+sign*.15
        m.beam(wall.pt(a, 2.41, .22), wall.pt(b, 2.77, .22), .08, IRON, 4)
        if m.detail:
            j = d+sign*.66
            wall.box(j, .1, .16, .22, 2.12, "383338", .14)
            wall.box(j, 1.88, .13, .13, .24, lit("ffcf87"), .28)
            for z in (.24, .72):
                wall.box(d+sign*.22, z, .34, .05, .36, "383038", .19)
            wall.panel(d+sign*.14, 1.2, .035, .83, IRON, .22)
    if m.detail:
        wall.panel(d, 1.6, .8, .04, IRON, .22)
        m.column(*wall.xy(d, .2), 2.4, .075, .31, IRON, 8)
        for start, end in ((.08, .56), (2.36, 7.68)):
            for z in (.14, .91):
                wall.box((start+end)/2, z, end-start, .05, .045, IRON, 1.28)
            count = round((end-start)/.16)
            for i in range(count+1):
                wall.box(start+i*(end-start)/count, 0, .034, .034, 1, IRON, 1.28)


def street(m):
    w = m.wall(PLAN[6], PLAN[7])
    entrance(m, w)
    for z, h in ((3.4, 2.55), (7.36, 2.31), (10.97, 1.97), (14.3, 1.86)):
        for s in (1.46, 3.885, 6.30):
            if s == 3.885:
                # The former middle lights are now red brick blind panels.
                w.panel(s, z, 1.2, h, "89473a", .035)
                w.panel(s, z, 1.12, h-.1, brick("b7624d"), .068)
                w.box(s, z-.11, 1.36, .23, .11, TRIM, .09)
            else:
                sash(m, w, s, z, h, 1.2, True)
                w.panel(s, z-.43, .89, .22, DARK, .04)
                if m.detail:
                    for i in range(3):
                        w.panel(s, z-.4+i*.06, .82, .025, "86604b", .08)
            w.box(s, z+h, 1.43, .22, .19, TRIM, .08)
            if m.detail:
                w.box(s, z+h+.16, 1.64, .34, .085, "bc9073", .12)
    w.box(3.885, 16.62, 7.74, .23, 1.25, IRON, .07)
    for z, depth, h in ((16.69, .32, .11), (17.24, .4, .11),
                        (17.79, .72, .14), (17.93, .83, .17)):
        w.box(3.885, z, 7.76, depth, h, metal("403f43"), depth/2-.03)
    if m.detail:
        for i in range(14):
            s = .24+i*.56
            w.box(s, 17.36, .14, .4, .23, IRON, .23)
            w.box(s, 17.59, .17, .58, .20, metal("535057"), .32)
        for i in range(48):
            w.box(.125+i*.16, 16.86, .08, .085, .09, "565155", .21)


def roof(m):
    # Registered CityGML high rectangle at the east party wall.
    m.box(2.57, 2.9, 18.1, 3.37, 4.84, 2.36, brick("8d5949"), top="655f5d")
    for x in (1.0, 4.14):
        m.box(x, 2.9, 20.46, .23, 4.84, .14, "d2c6af")
    for y in (.6, 5.2):
        m.box(2.57, y, 20.46, 3, .24, .14, "d2c6af")
    m.box(2.57, 2.9, 20.40, 1.73, 3.03, .14, metal("4c5053"))
    for a, b in zip(PLAN[:6], PLAN[1:7]):
        wall = m.wall(a, b)
        wall.box(wall.length/2, 18.1, wall.length, .12, .19, "91716a", -.065)
    m.box(-3.42, -.95, 18.1, .15, 25.39, .19, "98796d")
    if m.detail:
        for x, y in ((-2.9, 4.2), (-2.9, 6), (-2.9, -1.6), (1.8, -8)):
            m.column(x, y, 18.1, .13, .63, metal("777579"), 8)
            m.column(x, y, 18.73, .18, .09, metal("a49f92"), 8)


def build(m):
    m.prism(PLAN, 0, 18.1, brick("965544"), cap="575357")
    m.wall(PLAN[6], PLAN[7]).panel(3.885, 2.88, 7.768, 13.75, brick("c7755d"), .018)
    street(m)
    roof(m)
    rear = m.wall(PLAN[0], PLAN[1])
    court = m.wall(PLAN[1], PLAN[2])
    for i, z in enumerate((.62, 3.83, 7.53, 11.04, 14.38)):
        for s in (1.04, 2.91, 4.78):
            sash(m, rear, s, z, 1.76 if i != 1 else 2.05, 1.03)
        for s in (1.5, 4.26, 7.77):
            sash(m, court, s, z+.09, 1.59, .94)
