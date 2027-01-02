"""Sterner's own house on the Block Beautiful. Local +Y runs into the garden."""
from art import brick, glass, metal, room_window

PLACE = dict(name="Frederick Sterner House · 139 East 19th Street",
             group="building", at=[-73.98553319, 40.736814], angle=-28.558,
             view=[0, -6.7, 9, 20.98, 54, 23],
             replace=[[0, 0, 1, 1]])

W, F, R = 3.449, -8.467, 8.467
plaster, sage, pale = "e8caa7", "809b8b", "becbb1"
shadow, iron, zinc = "425651", metal("343d3a"), metal("797b75")


def build(m):
    box = m.box

    # Front-facing relief measured outward from the stucco.
    def front(x, z, width, height, color, out, depth=.06):
        assert min(width, height, depth) > 0
        box(x, F-out+depth/2, z, width, depth, height, color)

    # Recessed garden-level portal below the right-hand bay.
    base = [(-W, F), (1.52, F), (1.52, F+.72), (2.86, F+.72),
            (2.86, F), (W, F), (W, R), (-W, R)]
    m.prism(base, 0, 1.98, plaster, cap=False)
    box(0, 0, 1.98, 2*W, 2*R, 11.92, plaster, top="938877")
    front(2.19, 0, 1.32, 1.97, "362f29", -.67, .06)
    for x in (1.9, 2.48):
        front(x, .63, .46, 1.12, glass("344142"), -.62)
        if m.detail:
            front(x, .14, .44, .36, "60473a", -.62)
    # Abstract glazed tile colors only, without inscriptions or motifs.
    front(2.19, 1.98, 1.76, .76, "837467", .09, .11)
    for x in (1.41, 2.97):
        front(x, 0, .2, 1.98, "867462", .09, .11)
    if m.detail:
        for j in range(4):
            for i in range(11):
                front(1.39+i*.16, 2+j*.18, .14, .16,
                      ("49637a", "aa885d", "647477", "586985")[(i*i+j*3+i*j) % 4], .13)
    else:
        front(2.19, 2.07, 1.58, .55, "576d80", .13)

    for x in (-2.14, 0):
        front(x, .24, .96, 1.08, shadow, .04)
    box(-1.33, F-.85, 0, 3.95, .51, .62, brick("915b48"))
    box(-1.33, F-.85, .62, 4.04, .58, .12, "d7b990")
    for i in range(6):
        m.ellipsoid(-2.97+i*.65, F-.85, .88, .35, .29, .31+i%2*.09,
                    ("486341", "607d4d")[i%2], 7, 4)
    for x in (-3.22, .57):
        box(x, F-.43, .02, .11, .89, .64, iron)
    for x in (.86, 1.14, 1.42):
        box(x, F-.88, 0, .045, .045, .92, iron)
    box(1, F-.88, .89, .9, .064, .06, iron)

    for z, h in ((2.95, 2.39), (6.85, 2.11), (10.54, 1.47)):
        for x in (-2.14, 0, 2.14):
            front(x, z, 1.01, h, pale, .075, .09)
            front(x, z+.07, .83, h-.14, room_window("526670", x, F, z), .11)
            front(x, z+h/2-.035, .89, .07, pale, .15)
            front(x, z-.13, 1.17, .13, pale, .25, .27)
            front(x, z+h, 1.22, .145, sage, .19, .21)
            for side in (-1, 1):
                s = x+.76*side
                front(s, z, .46, h, sage, .095, .11)
                front(s, z+h*.68, .37, .28*h, shadow, .13)
                if m.detail:
                    front(s, z+.11, .34, h*.63-.14, "90a795", .135)
                    for j in range(6):
                        front(s, z+h*(.69+j*.045), .39, .029, "a2b29b", .16)
                    front(x+.14*side, z+.06, .028, h-.12, pale, .141)
                    front(x, z+h*(.5+side*.235), .85, .032, pale, .14)
            if m.detail:
                front(x, z+h+.145, 1.34, .069, pale, .265, .28)
                front(x, z+h-.035, 1.08, .057, shadow, .139, .15)

    # The tiled brow wraps the leading edge of the planted terrace.
    box(0, -6.2, 13.9, 2*W, 3.692, .5, plaster, top="978473")
    for i in range(14):
        box(-3.12+.48*i, F-.34, 13.46, .105, .84, .23, shadow)
    section = [(F-.79, 13.62), (F+.53, 14.34),
               (F+.53, 14.5), (F-.79, 13.78)]
    ends = [[(x, y, z) for y, z in section] for x in (-3.43, 3.43)]
    m.quad(*ends[0][::-1], "985139")
    m.quad(*ends[1], "985139")
    for i, tint in enumerate((shadow, "904632", "c9623c", "a94f36")):
        j = (i+1)%4
        m.quad(ends[0][i], ends[0][j], ends[1][j], ends[1][i], tint)
    if m.detail:
        for i in range(32):
            x = -3.31+i*.213
            m.beam((x, F-.8, 13.78), (x, F+.53, 14.5), .073,
                   ("da8251", "c57248")[i%2], 7)
    box(0, -7.46, 14.4, 6.56, .62, .51, "535a40")
    for i in range(9):
        m.ellipsoid(-2.9+i*.72, -7.45, 14.96, .42, .36, .38+.09*(i%3),
                    ("51643e", "667646", "596d4a")[i%3], 7, 4)

    # Registered CityGML tiers. The back of the short rear wing stays low.
    box(0, -3.549, 13.9, 2*W, 1.61, 2.9, plaster, top=zinc)
    box(0, 2.165, 13.9, 2*W, 9.818, 4.6, brick("917364"), top="756e67")
    box(-2.344, 3.43, 18.5, 2.21, 5.62, 2.5, "ae9581", top="c5b59b")
    for x in (-2.14, 0, 2.14):
        for y, z, sign in [(-4.354, 14.67, -1), (-2.744, 17, -1),
                           (7.074, 14.88, 1), *((R, t, 1) for t in (.69, 3.23, 7, 10.54))]:
            h = 1.12 if sign < 0 or z < 1 else 1.95
            box(x, y+sign*.025, z, 1.14, .09, h, room_window("495f68", x, y, z))
            if m.detail:
                box(x, y+sign*.077, z, .06, .042, h, sage)
                box(x, y+sign*.065, z-.1, 1.26, .185, .1, pale)
    # Blue-grey roof light and narrow service curb.
    box(-1.89, -1.16, 18.5, 2.51, 2.26, .27, zinc, top=glass("76929b"))
    box(.49, 2.08, 18.5, .54, 4.16, .28, zinc)
    for x in (-.36, 1.62):
        box(x, 5.75, 18.5, .87, 1.03, .57, metal("aeaba0"))
        if m.detail:
            m.column(x, 5.75, 19.07, .31, .07, shadow, 10)
    if m.detail:
        for x in (-2.57, -1.87, -1.17):
            box(x, -1.16, 18.77, .05, 2.23, .055, zinc)
