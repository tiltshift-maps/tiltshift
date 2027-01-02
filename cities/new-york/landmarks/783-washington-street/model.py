"""Corner house at Jane and Washington, with the one-storey east addition."""
from art import brick, glass, metal, room_window

PLACE = dict(name="783 Washington Street (95 Jane Street)",
             at=[-74.00791826, 40.73825597], angle=0, group="building",
             frame=320, view=[-2.65, -1, 5.35, 20.45, 54, 60], replace=[[0, 0, 1, 1]])

# Keep both street lines. The north join follows the built party wall,
# including the small kink where the canopy building changes height.
SW, NW = (-8.41, -3.70), (-8.106, 2.894)
K = (-1.436, 2.834)
S, N = (4.01, -3.76), (4.065, 2.834)
SE, NE = (8.322, -3.781), (8.379, 2.769)
masonry = brick("b6654c")
stone, bevel = "996f5f", "bf9580"
iron, edge = metal("292628"), metal("493f3b")


def build(m):
    main = [SW, S, N, K, NW]
    m.prism(main, 0, 10.38, masonry, False)
    m.prism([S, SE, NE, (7.004, 2.834), N], 0, 3.7, brick("995542"), "77645a")
    front, side, back = m.wall(NW, SW), m.wall(SW, S), m.wall(S, N)
    garage = m.wall(S, SE)

    # Stepped timber fascia and projecting drip around both street elevations.
    for z, h, d, paint in [(10.38, .13, .10, edge), (10.51, .26, .28, iron),
                           (10.77, .08, .34, edge), (10.85, .15, .41, iron)]:
        m.prism([(-8.41-d, -3.70-d), (4.01+d*.45, -3.76-d),
                 (4.065+d*.45, 2.834), K, (-8.106-d, 2.894)],
                z, z+h, paint, "bcb6ac" if z == 10.85 else False, bottom=True)

    def sash(w, x, z, width, height, tint):
        paint = room_window(tint, *w.pt(x, z))
        w.panel(x, z, width, height, iron, .025)
        w.panel(x, z+.085, width-.17, height-.17, paint, .055)
        w.box(x, z-.15, width+.23, .25, .15, stone, .055)
        w.box(x, z+height, width+.21, .19, .18, stone, .035)
        w.panel(x, z+height*.5, width-.1, .068, iron, .091)
        if m.detail:
            w.box(x, z+height+.18, width+.29, .24, .07, bevel, .05)
            w.panel(x, z+.08, .035, height-.16, edge, .11)
            for sign in (-1, 1):
                w.box(x+sign*(width/2-.038), z, .076, .13, height, iron, .047)
            w.panel(x, z+.09, width-.19, .05, edge, .082)

    for z, h in [(4.42, 2.08), (7.91, 1.88)]:
        for x, tint in zip((1.09, 3.23, 5.40), ("839598", "647982", "95a19c")):
            sash(front, x, z, 1.10, h, tint)
        sash(side, 5.81, z, .94, h, "778484")
        for x in (1.35, 4.86):
            sash(back, x, z, 1.04, h, "75888b")

    # Brownstone shop head returns around the corner over the narrow light.
    for w, start, end in [(front, .09, front.length+.12), (side, 0, 1.91),
                          (side, 5.12, 6.50), (side, 10.86, 12.22)]:
        x, span = (start+end)/2, end-start
        w.box(x, 3.12, span, .21, .39, stone, .04)
        w.box(x, 3.51, span+.04, .28, .15, bevel, .065)
        if m.detail:
            w.box(x, 3.46, span+.02, .24, .05, "805548", .052)

    def opening(w, x, width, door=False):
        base = .11 if door else .37
        w.panel(x, base, width, 3.12-base, iron, .035)
        w.panel(x, 2.60, width-.17, .42, glass("384349"), .069)
        w.box(x, 2.49, width, .14, .105, edge, .05)
        if door:
            w.box(x, 0, width+.17, .48, .12, "afa095", .15)
            if m.detail:
                for dx in (-.215, .215):
                    for z, h in [(.28, .59), (1.03, 1.28)]:
                        w.panel(x+dx, z, .375, h, edge, .067)
                        w.panel(x+dx, z+.05, .29, h-.10, iron, .096)
                w.box(x+.43, .93, .065, .17, .22, metal("c5995f"), .094)
        else:
            w.panel(x, base+.08, width-.19, 2.40-base,
                    room_window("8babb0", *w.pt(x, base)), .071)
            w.box(x, base-.16, width+.13, .25, .16, stone, .058)
        if m.detail:
            for sign in (-1, 1):
                w.box(x+sign*(width/2-.04), base, .08, .14, 3.12-base, iron, .061)
            w.panel(x, 2.60, .045, .42, edge, .10)

    for x in (.96, 2.50, 4.04):
        opening(front, x, 1.23)
    opening(front, 5.69, 1.29, True)
    opening(side, 1.12, 1.31)
    opening(side, 5.81, 1.16)
    opening(side, 11.54, 1.10, True)
    side.box(12.32, .08, .11, .16, 10.31, iron, .045)
    garage.panel(2.15, .03, 3.33, 2.77, iron)
    garage.box(2.15, 2.80, 3.64, .26, .23, stone, .045)
    if m.detail:
        for i in range(7):
            garage.panel(2.15, .10+i*.38, 3.11, .34, edge, .08)
    garage.box(2.15, 3.64, 4.30, .28, .21, stone, .04)
    # Furnished terrace on the lower roof.
    m.box(6.19, -.48, 3.70, 3.27, 5.63, .075, "8b6956")
    m.box(6.17, -.27, 3.775, .62, 1.68, .65, "895d44")
    m.box(6.17, -.27, 4.425, 1.18, 2.87, .10, "ddbe91")
    for x in (5.19, 7.15):
        for y in (-1.23, -.27, .69):
            m.box(x, y, 3.775, .49, .54, .43, "614339")
            if m.detail:
                m.box(x+(.22 if x>6 else -.22), y, 4.205, .09, .54, .38, "bf9469")

    # Shallow flashing, chimney shoulders and metal terminals.
    for w in (front, side, back):
        w.box(w.length/2, 11, w.length-.08, .14, .11, edge)
    for x, y, width, depth, height in [(-5.03, -3.29, 1.97, .78, .55),
                                       (1.39, -3.32, .96, .65, .40),
                                       (-5.81, 2.34, 1.12, .71, .66)]:
        m.box(x, y, 11, width, depth, height, brick("904f41"))
        m.box(x, y, 11+height, width+.1, depth+.10, .10, "86786c")
        m.column(x, y, 11+height+.1, .112, .55, iron, 8)
        if m.detail:
            m.column(x, y, 11+height+.55, .153, .07, edge, 8)
    for x in (-2.04, 1.98):
        m.box(x, 2.18, 11, 1.04, .89, .29, metal("918e87"))
        m.box(x, 2.18, 11.29, .84, .69, .08, metal("575557"))
        if m.detail:
            for i in range(6):
                m.box(x, 1.90+i*.11, 11.37, .77, .045, .04, "bbb8b0")
