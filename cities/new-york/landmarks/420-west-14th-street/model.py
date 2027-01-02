"""The Finks' loft, looking from 14th Street. Local north faces the street."""
from art import brick, glass, metal, room_window

PLACE = dict(name="420–424 West 14th Street", at=[-74.00672209, 40.74121591],
             angle=-29.078, group="building", frame=320, replace=[[0, 0, 4, 4]],
             view=[0, 5, 14, 19.8, 57, -139])

W, E, F, R = -7.306, 7.35, 15.253, -15.148
iron = metal("36363a")
stone = "dfcbb3"
silver = metal("b3b4ae")
roof = "c6bbae"
common = brick("9e6959")


def build(m):
    # Four surveyed roof planes, including the small tail behind the west wall.
    plan = [(W, -16.276), (-5.983, -16.276), (-5.983, R), (E, R), (E, F), (W, F)]
    m.prism(plan, 0, 25.3, common, roof)
    m.box(.022, (11.89+F)/2, 25.3, E-W, F-11.89, .1, common, top="958c82", bottom=False)
    upper = plan[:3]+[(-.28, R), (-.28, -9.6), (E, -9.6), (E, 11.89), (W, 11.89)]
    m.prism(upper, 25.3, 28.8, brick("b48a77"), roof)
    m.box(-6.156, .83, 28.8, 2.3, 11.24, 3.12, "b6ab9f", top="dbd1bf", bottom=False)
    # Pale coated brick skin confined to the street elevation.
    front = m.wall((E, F), (W, F))
    front.panel(7.328, 4.7, E-W, 19.7, brick("c99c88"), .018)
    storefront(m, front)
    lofts(m, front)
    escape(m, front)
    services(m)
    back = m.wall((-5.983, R), (E, R))
    for z in (6, 10, 14, 18, 22):
        for i in range(6):
            s = 1.19 + 2.17*i
            back.panel(s, z, 1.34, 2.29, iron)
            back.panel(s, z+.1, 1.16, 2.09, room_window("53646a", *back.pt(s, z)), .07)
            if m.detail:
                back.panel(s, z+1.22, 1.18, .1, iron, .1)
                back.box(s, z-.1, 1.54, .29, .14, "ab8975", .09)


def storefront(m, w):
    w.box(7.33, 0, 14.62, .22, 4.7, iron, .1)
    posts = (.25, 3.60, 6.45, 9.08, 11.84, 14.4)
    for s in posts:
        w.box(s, 0, .34, .44, 4.45, "343134", .25)
        if m.detail:
            w.box(s, .12, .42, .51, .32, iron, .25)
            w.box(s, 4.02, .49, .52, .21, iron, .25)
            w.panel(s, .58, .19, 3.26, "514d48", .5)
    for i, (a, b) in enumerate(zip(posts, posts[1:])):
        s, span = (a+b)/2, b-a-.36
        w.panel(s, .06, span, 3.98, silver, .24)
        w.panel(s, 3.11, span-.17, .82, glass("354147"), .28)
        w.panel(s, .22, span-.17, 2.77, room_window("536566", *w.pt(s, .22)), .28)
        if m.detail:
            w.box(s, .13, .08, .13, 2.92, silver, .31)
            if i in (0, 3, 4):
                for sign in (-1, 1):
                    w.box(s+sign*.15, .97, .05, .18, .7, iron, .37)
    w.box(7.33, 4.34, 14.64, 2.48, .24, iron, 1.21)
    w.box(7.33, 4.58, 14.64, 2.54, .09, metal("696463"), 1.23)
    for s in (.44, 4.09, 10.56, 14.2):
        m.beam(w.pt(s, 4.6, 2.29), w.pt(s, 11.49, .01), .042, iron, 5)
        if m.detail:
            w.box(s, 11.34, .31, .16, .35, iron, .07)
            w.box(s, 4.17, .12, 2.25, .17, iron, 1.26)


def lofts(m, w):
    # The outer two pairs share flat lintels below the arched attic.
    for floor, z in enumerate((5.24, 9.52, 13.59, 17.58, 21.34)):
        attic = floor == 4
        h = (2.91, 2.69, 2.58, 2.46, 2.28)[floor]
        for j, s in enumerate((2.42, 5.42, 7.33, 9.24, 12.24)):
            pair = j in (0, 4)
            span = 2.61 if pair else 1.31
            w.box(s, z-.13, span+.18, .32, .15, stone, .1)
            if not attic:
                w.box(s, z+h, span+.19, .24, .36, stone, .08)
                if pair:
                    w.panel(s, z, span, h, iron, .055)
            if m.detail:
                w.box(s, z+h-.06, .29, .31, .49, "ecdbc4", .13)
            for c in ([s-.655, s+.655] if pair else [s]):
                paint = room_window("66808a", *w.pt(c, z))
                if attic:
                    w.arch(c, z, 1.27, h, iron, .076, 12 if m.detail else 6)
                    w.arch(c, z+.08, 1.09, h-.19, paint, .108, 12 if m.detail else 6)
                else:
                    if not pair:
                        w.panel(c, z, span, h, iron, .055)
                    w.panel(c, z+.08, 1.14, h-.17, paint, .103)
                if m.detail:
                    w.panel(c, z+h*.48, 1.18, .08, iron, .144)
                    if (floor, j) in ((2, 3), (3, 3), (3, 1), (4, 3)):
                        w.box(c, z+.06, .82, .56, .49, silver, .28)
                        w.panel(c, z+.15, .66, .31, "514f49", .59)
    for z, d, h, color in ((20.49, .41, .49, stone), (21, .63, .19, "ecdac1"),
                            (24.08, .45, .61, iron), (24.69, .96, .46, "423e3c"),
                            (25.15, 1.19, .25, iron)):
        w.box(7.328, z, 14.65, d, h, color, d/2-.04)
    if m.detail:
        for i in range(18):
            w.box(.53+i*.8, 24.19, .24, .62, .49, "524944", .49)
        for s in (.52, 4.08, 10.58, 14.14):
            for i in range(3):
                w.box(s, 19.69+.26*i, .78, .33, .17, stone, .12)


def escape(m, w):
    for z, start in zip((5.24, 9.52, 13.59, 17.58, 21.34), (4.62, 6.58, 8.47, 8.47, 8.47)):
        end = 14.12
        span = end-start
        s = (start+end)/2
        w.box(s, z-.21, span, 1.18, .13, iron, .58)
        w.box(s, z+.85, span, .085, .08, iron, 1.12)
        n = round(span/(.205 if m.detail else 1.2))
        for i in range(n+1):
            w.box(start+i*span/n, z-.09, .045, .05, .96, iron, 1.12)
        for x in (start, end):
            w.box(x, z+.85, .07, 1.1, .08, iron, .55)
        if m.detail:
            for i in range(5):
                x = start+.17+(span-.34)*i/4
                m.beam(w.pt(x, z-.84), w.pt(x, z-.2, 1.05), .052, iron, 4)


def services(m):
    for x, y, width, depth in ((.02, 11.79, 14.65, .2), (7.24, 1.07, .21, 21.26),
                                (-7.2, -10.53, .21, 11.46), (3.52, -9.49, 7.64, .21),
                                (-3.12, -15.04, 5.7, .21)):
        m.box(x, y, 28.8, width, depth, .24, "ac9787", bottom=False)
    for y in (7.45, 1.42):
        m.box(5.18, y, 28.8, 1.39, 1.52, .19, silver, bottom=False)
        m.box(5.18, y, 28.99, 1.13, 1.25, .11, glass("504d4c"), bottom=False)
    for y in (-2.85, 3.71):
        m.box(-6.15, y, 31.92, 1.28, 1.57, .23 if m.detail else .28, metal("948678"), bottom=False)
        if m.detail:
            for dy in (-.42, -.14, .14, .42):
                m.box(-6.15, y+dy, 32.15, 1.06, .11, .05, iron, bottom=False)
    for x, y, z in ((1.65, -12.4, 25.3), (5.15, -12.4, 25.3)):
        size = 2.54
        m.box(x, y, z, size, 3.2, .52, metal("807b72"), bottom=False)
        if m.detail:
            for dy in (-.73, .73):
                m.column(x, y+dy, z+.52, .62, .12, iron, 12)
                m.column(x, y+dy, z+.64, .43, .04, silver, 12)
