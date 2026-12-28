"""91 Franklin. Local north faces the street, west is the shop window."""
from art import ashlar, brick, glass, metal, window

PLACE = dict(name="91 Franklin Street", group="building",
             at=[-74.00505548, 40.71791473], angle=-30.85452,
             frame=320, view=[0, 14.4, 13.45, 21.48, 39, -147],
             replace=[[0, 0, 2, 2]],
             buildingCut=[[-2.995, 0, 1.03, 28.6], [3.41, .9, .2, 28.24]])

F = 15.04
R = -9.48
iron = metal("383735")
ivory = "eee5d2"
trim = "b5a38c"
stone = ashlar("c6b69f")
back = brick("946556")


def loft(m, x, z, h, row, bay):
    # Segmental heads with a shallow dark reveal and fine metal meeting rail.
    silver = (row == 3 and bay < 2) or (row == 0 and bay < 2)
    sash = metal("c6c1b4") if silver else iron
    glazing = window if (row, bay) in ((1, 0), (3, 1)) else glass
    pane = glazing(("607583", "495e6b", "536270")[(row+bay)%3])

    def arch(y, w, bottom, top, paint):
        n = 6 if m.detail else 2
        def point(i):
            t = 2*i/n-1
            return (x+w*t, y, top-.115*t*t)
        for i in range(n):
            a, b = point(i), point(i+1)
            m.quad((a[0], y, bottom), a, b, (b[0], y, bottom), paint)

    arch(F+.024, .711, z, z+h, "312e2b")
    arch(F+.051, .633, z+.07, z+h-.115, pane)
    m.box(x, F+.083, z+h*.49, 1.33, .064, .081, sash)
    m.box(x, F+.064, z-.077, 1.51, .19, .085, trim)
    if not m.detail:
        return
    for sign in (-1, 1):
        m.box(x+sign*.66, F+.069, z+.01, .051, .058, h-.212, sash)
    if not silver:
        m.box(x, F+.077, z+.06, .05, .052, h-.19, sash)
    if row == 0 and bay != 2:
        m.box(x, F+.079, z+h*.76, 1.31, .058, .058, sash)
    if row == 1 or (row == 3 and silver):
        for i in range(4):
            m.box(x, F+.145, z+.11+i*.095, 1.32, .035, .026, sash)
        for dx in (-.61, 0, .61):
            m.box(x+dx, F+.14, z+.06, .031, .04, .37, sash)


def storefront(m):
    # Brick fascia over recessed doors, with a separate display to the west.
    b = m.box
    red = brick("934f40")
    b(0, F-.28, 3.78, 7.022, .56, 1.39, red)
    for x, w, paint in [(-3.215, .592, red), (-.87, .24, red),
                        (-.397, .706, ivory), (1.88, .64, ivory), (3.34, .34, ivory)]:
        b(x, F-.28, 0, w, .56, 3.26 if paint == ivory else 3.78, paint)
    b(1.38, F-.29, 3.26, 4.26, .59, .82, ivory)
    b(-1.955, F-.27, 3.29, 1.93, .54, .49, red)
    b(-1.955, F-.35, 0, 1.93, .42, .59, "8e7a67")
    b(-1.955, F-.14, .59, 1.96, .32, .12, ivory)
    b(-1.955, F-.21, .71, 1.93, .09, 2.58, glass("354853"))
    b(.81, F-.39, .17, 1.51, .08, 3.09, glass("384851"))
    b(.81, F-.27, 0, 1.52, .6, .17, "a49f96")
    b(2.685, F-.32, 0, .98, .1, 3.26, "c1af96")
    b(-.39, F+.49, 2.15, .069, .95, 1.55, iron)
    b(0, F+.055, 5.13, 7.02, .19, .105, "76685c")
    if m.detail:
        for x in (.104, .81, 1.513):
            b(x, F-.315, .17, .085, .092, 2.33, ivory)
        for z in (.18, 2.42, 3.14):
            b(.81, F-.31, z, 1.51, .099, .11, ivory)
        for x in (.71, .91):
            b(x, F-.222, 1, .034, .06, .41, iron)
        for z, h in ((.28, 1.78), (2.26, .62)):
            b(2.685, F-.233, z, .79, .09, h, "ded0b8")
        for z in (2.12, 3.69):
            b(-.39, F+.51, z, .106, 1.08, .054, iron)
        b(-.26, F+.028, 1.47, .14, .08, .28, iron)
        b(-1.955, F-.132, 2.68, 1.93, .08, .059, ivory)


def build(m):
    b = m.box
    # Continuous ground floor and low rear return. Leave room for shop reveals.
    b(0, -.28, 0, 7.022, 29.52, 5.17, back, top=False)
    storefront(m)
    b(0, -12.26, 5.17, 7.022, 5.56, 1.33, back, top="726d67")
    b(0, 2.50, 5.17, 7.022, 23.96, 15.51, back, top="ddd9cb")
    b(0, 14.76, 5.17, 7.022, .56, 15.51, stone, top="ddd9cb")

    for row, (z, h) in enumerate(((5.26, 3.34), (9.63, 2.86),
                                   (13.64, 2.33), (17.04, 1.99))):
        for bay, x in enumerate((-2.18, 0, 2.18)):
            loft(m, x, z, h, row, bay)
            sill = max(6.91, z+.18)
            pane = window("4e636c") if (row, bay) in ((1, 2), (2, 1)) else glass("4e636c")
            b(x, R-.037, sill, 1.26, .09, z+h-sill, pane)
            b(x, R-.066, sill-.1, 1.45, .2, .1, trim)
            if m.detail:
                b(x, R-.099, (sill+z+h)/2, 1.26, .055, .077, iron)
                b(x, R-.095, sill, .057, .06, z+h-sill, iron)
    # Receding fascia, modillions and flared caps below a weathered crown.
    for z, d, h, paint in [(19.35,.14,.085,trim),(19.49,.205,.12,"dfcfb3"),
                           (19.61,.16,.69,"9d8b74"),(20.3,.51,.14,"786b59"),
                           (20.44,.59,.11,trim),(20.55,.65,.16,metal("736855"))]:
        b(0, F+d/2, z, 7.02, d, h, paint)
    for i in range(11):
        x = (i-5)*.664
        b(x, F+.236, 19.63, .145, .21, .67, "d1bda0")
        if m.detail:
            b(x, F+.31, 20.01, .189, .265, .24, trim)
            b(x, F+.34, 20.21, .253, .33, .09, "deccaf")
            b(x, F+.235, 19.69, .173, .27, .105, "bba487")

    for x in (-3.415, 3.415):
        b(x, 2.78, 20.68, .19, 24.52, .27, "b3a793")
        b(x, -12.26, 6.5, .19, 5.56, .24, "927767")
    b(0, R+.095, 20.68, 6.64, .19, .27, trim)
    b(0, 14.93, 20.68, 6.64, .22, .27, trim)
    # Crosswise raised lights and a smaller rear curb in the pale membrane.
    for x, y, w, d, z in [(-1.72, 5.46, 2.53, 1.28, 20.68),
                          (-1.88, -5.23, 1.97, 1.47, 20.68),
                          (-1.28, -11.95, 2.38, 2.4, 6.5)]:
        b(x, y, z, w, d, .29, metal("8b8276"))
        b(x, y, z+.29, w-.17, d-.17, .08, glass("79888a"))
        if m.detail:
            for i in (-1, 0, 1):
                b(x+i*w/4, y, z+.37, .058, d-.14, .055, ivory)
    b(-1.63, -2.32, 20.68, 1.35, .76, .23, "b6a699")
    for y in (-7.6, -3.6, 1.2, 10.8):
        b(3.13, y, 20.68, .43, .64, .48, "a09382")
        m.column(3.13, y, 21.16, .128, .17, metal("655f56"), 8)
