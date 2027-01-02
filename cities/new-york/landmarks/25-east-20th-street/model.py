"""The former Rowe dwelling with its two-tier timber shop window."""
from art import brick, glass, metal, window

PLACE = dict(name="25 East 20th Street", group="building",
             at=[-73.98910787, 40.7391241], angle=-28.932745,
             replace=[[0, 0, 1.4, 1.4]], frame=320, view=[0, -10.85, 8.1, 21.35, 24, 31])

W, FRONT, STEP, BACK = 3.055, -10.965, 5.20, 10.965
RED = brick("bb6854")
WOOD, EDGE, SHADE = "534440", "927864", "352f32"
STONE, TIN = "e3c9a9", metal("726e67")


def build(m):
    # A continuous shell around the shallow one-storey back shop.
    def block(a, b, z, h, color):
        m.box(0, (a+b)/2, z, W*2, b-a, h, color, bottom=False)

    block(FRONT, STEP, 0, 16.4, RED)
    block(STEP, BACK, 0, 5.2, brick("935949"))
    street = m.wall((-W, FRONT), (W, FRONT))
    yard = m.wall((W, STEP), (-W, STEP))
    for rear, face in enumerate((street, yard)):
        courses = [(9.15, 2.17), (12.74, 1.93)]
        if rear:
            courses.insert(0, (5.73, 2.42))
        for row, (z, h) in enumerate(courses):
            for i, x in enumerate((-1.82, 0, 1.82)):
                s = W+x
                occupied = (row, i) in (((0, 1), (2, 0)) if rear else ((1, 2),))
                pane = (window if occupied else glass)(("586876", "445661", "65757b")[i])
                face.panel(s, z-.06, 1.18, h+.12, SHADE)
                face.panel(s, z, 1.02, h, pane, .065)
                face.box(s, z-.16, 1.31, .24, .13, STONE, .075)
                face.box(s, z+h+.04, 1.28, .18, .19, "cf9a77" if rear else STONE, .05)
                face.panel(s, z+h*.48, 1.07, .08, STONE, .10)
                if m.detail:
                    for side in (-1, 1):
                        face.box(s+side*.54, z-.035, .075, .14, h+.07, "dbc5ab", .055)
                    face.box(s, z+h+.20, 1.36, .22, .085, "f0d9b8", .08)
                    face.panel(s, z+h*.49+.075, .04, h*.51-.075, "c4b09e", .1)
                    face.panel(s, z, 1.04, .07, EDGE, .10)

    for z, thickness, out, tone in [(15.31, .12, .12, "984c41"),
                                    (15.43, .29, .17, "cf8064"),
                                    (15.72, .12, .28, "de9678"),
                                    (15.84, .42, .08, "b86351"),
                                    (16.26, .14, .24, TIN)]:
        street.box(W, z, W*2-.04, out+.06, thickness, tone, (out-.06)/2)

    # Recessed doors on either side of the central show window.
    street.box(W, 0, 5.86, .1, 4.31, WOOD, .025)
    for sign in (-1, 1):
        s = W+sign*2.14
        street.panel(s, .06, 1.18, 2.91, SHADE, .095)
        street.panel(s, 3.16, 1.12, .91, glass("66767c"), .11)
        street.panel(s, .58, .92, 2.17, (window if sign < 0 else glass)("455560"), .13)
        street.box(s, 3, 1.31, .22, .13, EDGE, .07)
        if m.detail:
            for dx in (-.62, .62):
                street.box(s+dx, .02, .086, .23, 4.13, EDGE, .09)
            street.box(s-sign*.33, 1, .065, .14, .52, "cfab69", .18)
            street.panel(s, .16, .88, .29, WOOD, .14)
            street.box(s, 0, 1.22, .54, .09, TIN, .2)

    def bow(a, b, depth, z, top, color):
        ring = [(-a, FRONT-depth), (a, FRONT-depth),
                (b, FRONT+.02), (-b, FRONT+.02)]
        m.prism(ring, z, top, color, bottom=True)
        return [m.wall(ring[k], ring[(k+1) % 4]) for k in (3, 0, 1)]

    for upper, (a, b, depth, lo, hi, sill, head, paint) in enumerate((
            (1.24, 1.43, .76, 0, 4.23, .75, 4.04, WOOD),
            (1.39, 2.66, 1.03, 4.49, 8.09, 4.91, 7.82, "b4aca0"))):
        faces = bow(a, b, depth, lo, hi, paint)
        for j, face in enumerate(faces):
            s = face.length/2
            w = face.length-.24
            assert w > .35 and head > sill
            face.panel(s, sill, w, head-sill, glass(("516572", "728793", "475863")[j]))
            face.box(s, sill-.12, w+.17, .16, .105, EDGE if not upper else STONE, .05)
            if upper or j != 1:
                face.panel(s, head-.88, w, .09, paint, .08)
            if m.detail:
                for side in (-1, 1):
                    face.box(s+side*(w/2+.04), sill, .09, .13, head-sill, paint, .05)
                if upper and j != 1:
                    face.panel(s, sill, .064, head-sill-.88, paint, .08)
                face.box(s, head, w+.13, .16, .09, EDGE, .045)
                if j == 1 and not upper:
                    for dx in (-.76, 0, .76):
                        face.panel(s+dx, .1, .67, .41, EDGE)
                        face.panel(s+dx, .15, .58, .31, WOOD, .06)
        bow(a+.06, b+.09, depth+.09, hi, hi+.16, EDGE if not upper else STONE)
        bow(a+.13, b+.16, depth+.17, hi+.16, hi+.26, TIN)
    street.box(W, 4.23, 5.94, .54, .23, WOOD, .18)
    if m.detail:
        for i in range(23):
            street.box(.39+i*.24, 4.10, .108, .26, .13, EDGE, .19)

    for y0, y1, height, roof in [(FRONT, STEP, 16.4, "c8c2b6"),
                                  (STEP, BACK, 5.2, "a6a298")]:
        m.box(0, (y0+y1)/2, height, 5.87, y1-y0-.24, .04, roof)
        for x in (-2.97, 2.97):
            m.box(x, (y0+y1)/2, height, .16, y1-y0, .21, TIN)
        for y in (y0+.08, y1-.08):
            m.box(0, y, height, 5.78, .16, .21, TIN)
        if m.detail:
            for i in range(-2, 3):
                m.box(i*1.1, (y0+y1)/2, height+.04, .04, y1-y0-.42, .027, "b0aca5")

    # East flue, roof light and compact vent group.
    m.box(2.55, -1.47, 16.4, .76, 1.89, 1.03, brick("884c41"))
    m.box(2.55, -1.47, 17.43, .88, 2.02, .14, "655955")
    for y in (-2, -1):
        m.column(2.55, y, 17.57, .23, .35, "814d40", 8)
        m.column(2.55, y, 17.92, .17, .02, SHADE, 8)
    m.box(.92, -3.72, 16.4, 1.23, .93, .29, TIN)
    m.box(.92, -3.72, 16.69, 1.06, .77, .06, glass("798587"))
    m.column(-.63, -1.34, 16.4, .51, .79, TIN, 12)
    m.column(-.63, -1.34, 17.19, .57, .12, "82786c", 12)
    m.box(-2.13, 1.28, 16.4, 1.16, 2.08, .66, "887f75")
    if m.detail:
        for y in (.79, 1.77):
            m.column(-2.13, y, 17.06, .4, .09, SHADE, 10)
            m.column(-2.13, y, 17.15, .15, .04, TIN, 8)
