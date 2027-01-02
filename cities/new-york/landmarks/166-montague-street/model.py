"""Franklin Trust Company, Montague at Clinton. Local north faces Montague."""
from math import pi, sin, cos
from art import ashlar, brick, glass, metal, room_window, shingle

PLACE = dict(name="Franklin Trust Company Building", group="building",
             at=[-73.99269027, 40.69411517], angle=-19.97098,
             replace=[[0, 0, 2, 2]], view=[1, 3, 21, 18.98, 52, -132])

PLAN = [(-5.325, -14.587), (7.424, -14.587), (7.412, 13.298),
        (-8.329, 13.298), (-8.321, -4.864), (-5.329, -4.864)]
DECK = [(-3.2, -12), (4.85, -12), (4.85, 10.7),
        (-5.8, 10.7), (-5.8, -2.55), (-3.2, -2.55)]
STONE = "dccbb2"
LIGHT = "f1e1c8"
SHADE = "a6937e"
WOOD = "703c33"
TILE = shingle("ad5039")
SLATE = metal("526468")


def arch_band(m, w, x, spring, r, width, out, paint):
    n = 12 if m.detail else 6
    def point(i, radius):
        a = pi*i/n
        return w.pt(x+radius*cos(a), spring+radius*sin(a), out)
    for i in range(n):
        m.quad(point(i, r), point(i, r+width), point(i+1, r+width),
               point(i+1, r), paint)


def base(m, w, x, entrance):
    # Two-story round heads over wood transoms. The portal has a second arch.
    w.arch(x, 6.42, 3.6, 4.85, glass("405568"), .09, 10)
    arch_band(m, w, x, 9.47, 1.8, .39, .16, LIGHT)
    if m.detail:
        arch_band(m, w, x, 9.47, 1.74, .09, .18, WOOD)
        arch_band(m, w, x, 9.47, 2.19, .095, .19, SHADE)
        w.box(x, 9.29, 3.66, .15, .18, STONE, .16)
    else:
        w.panel(x, 9.29, 3.66, .18, STONE, .235)
    for dx in (-.64, .64):
        w.panel(x+dx, 6.42, .13, 2.88, WOOD, .13)
    if m.detail:
        w.box(x, 6.1, 3.87, .32, .85, SHADE, .07)
    else:
        w.panel(x, 6.1, 3.87, .85, SHADE, .23)
    if entrance:
        w.arch(x, .1, 3.32, 5.74, glass("263444"), .26)
        arch_band(m, w, x, 4.18, 1.66, .57, .34, LIGHT)
        w.box(x, .12, 2.45, .24, 3.96, "ad7042", .28)
        for d in (-.54, .54):
            w.panel(x+d, .38, .89, 3.32, glass("37424a"), .43)
            w.box(x+d*3.55, .05, .5, .64, 4.15, STONE, .17)
            if m.detail:
                w.box(x+d*.38, 1.25, .065, .12, .82, "dcb068", .46)
        w.box(x, 3.98, 3.48, .22, .2, LIGHT, .4)
        w.box(x, 0, 3.41, .95, .22, "b6aba0", .35)
    else:
        w.panel(x, 2.52, 3.46, 3.44, WOOD, .085)
        w.panel(x, 2.74, 3.15, 3.02, room_window("31404c", *w.pt(x, 2.74)), .12)
        w.panel(x, .21, 2.56, 1.3, glass("28343e"), .07)
        if m.detail:
            w.box(x, 5.12, 3.49, .16, .25, STONE, .15)
            w.box(x, 2.39, 3.72, .31, .18, WOOD, .1)
            for dx in (-.8, 0, .8):
                w.panel(x+dx, 5.39, .12, .4, WOOD, .15)
        else:
            w.panel(x, 5.12, 3.49, .25, STONE, .23)
            w.panel(x, 2.39, 3.72, .18, WOOD, .255)
    if m.detail:
        for k in range(-4, 5):
            w.panel(x+k*.39, 6.28, .26, .49, STONE, .25)


def dormer(m, w, x, pointed):
    # Cheeks run into the sloping tiles. End pavilions carry high stone gables.
    half = 1.93 if pointed else 1.64
    z = 41.32 if pointed else 40.32
    peak = 45.15 if pointed else 41.98
    w.box(x, 36.46, 2*half, 2.18, z-36.46, STONE, -.97)
    a, b, c = w.pt(x-half, z, .12), w.pt(x+half, z, .12), w.pt(x, peak, .12)
    d, e, f = w.pt(x-half, z, -2), w.pt(x+half, z, -2), w.pt(x, peak, -2)
    m.tri(a, b, c, LIGHT if pointed else TILE)
    m.quad(b, e, f, c, TILE)
    m.quad(c, f, d, a, TILE)
    m.tri(f, e, d, TILE)
    for dx in (-.71, .71):
        for i, sill in enumerate((36.95, 39.1)):
            h = z-.35-sill if i else 1.74
            w.panel(x+dx, sill, 1.21, h, room_window("405467", *w.pt(x+dx, sill)), .16)
    if m.detail:
        w.box(x, z-.23, half*2+.13, .35, .24, LIGHT, .12)
    else:
        # Keep the visible fascia and upper lip of the dormer cap.
        left, right = x-half-.065, x+half+.065
        w.panel(x, z-.23, half*2+.13, .24, LIGHT, .295)
        m.quad(w.pt(left, z+.01, .295), w.pt(right, z+.01, .295),
               w.pt(right, z+.01, -.055), w.pt(left, z+.01, -.055), LIGHT)
    if m.detail:
        for dx in (-half, half):
            m.column(*w.xy(x+dx, .13), 36.52, .14, z-36.1, LIGHT, 6)
    if pointed:
        m.tri(w.pt(x-1.48, z+.24, .15), w.pt(x+1.48, z+.24, .15),
              w.pt(x, peak-.65, .15), SHADE)
        if m.detail:
            for s in (-1, 1):
                m.beam(w.pt(x+s*half, z, .15), c, .12, LIGHT, 5)
            m.column(*w.xy(x, .13), peak-.24, .17, .55, LIGHT, 6, upper=.05)
            w.arch(x, z+.49, .94, 1.31, STONE, .19)


def street(m, w, count):
    step = (w.length-.56)/count
    for z, h, depth, paint in [(1.89,.42,.31,STONE), (11.83,.4,.57,LIGHT),
                               (19.92,.72,.73,STONE), (32.35,.62,.58,STONE),
                               (35.91,.82,.94,LIGHT)]:
        w.box(w.length/2, z, w.length, depth, h, paint, .06)
        if m.detail:
            w.box(w.length/2, z+h-.08, w.length, depth+.22, .14, SHADE, .06)
        else:
            w.panel(w.length/2, z+h-.08, w.length, .14, SHADE, depth/2+.17)
    for i in range(count+1):
        x = .28+i*step
        w.box(x, 2.06, 1.01, .41, 7.39, STONE, .025)
        w.box(x, 9.12, 1.19, .65, .38, LIGHT, .04)
        if m.detail:
            for dx in (-.37, .37):
                m.column(*w.xy(x+dx, .21), 2.17, .12, 6.92, LIGHT, 6)
        else:
            for dx in (-.37, .37):
                w.panel(x+dx, 2.17, .24, 6.92, LIGHT, .33)
        if i == count:
            break
        mid = x+step/2
        base(m, w, mid, count == 3 and i == 2)
        dormer(m, w, mid, count == 3 or i in (0, count-1))
        for s in (-1, 1):
            u = mid+s*1.09
            for j, z in enumerate((12.59, 16.62, 21.1, 25, 28.77, 33.28)):
                pane = room_window("45596a", *w.pt(u, z))
                height = 2.2 if j == 5 else 2.83
                if j == 4:
                    w.arch(u, z, 1.55, 2.88, pane, .105, 8)
                    arch_band(m, w, u, z+2.105, .775, .31, .16, LIGHT)
                else:
                    w.panel(u, z, 1.55, height, pane, .105)
                # Share the arch fans, sash and surround at the detail switch.
                if j == 4:
                    w.arch(u, z-.09, 1.77, height+.2, WOOD, .061, 8)
                else:
                    w.panel(u, z-.09, 1.77, height+.18, WOOD, .061)
                w.panel(u, z+height*.53, 1.56, .105, WOOD, .14)
                if m.detail:
                    w.box(u, z-.16, 1.84, .33, .16, LIGHT, .08)
                else:
                    w.panel(u, z-.16, 1.84, .16, LIGHT, .245)
            if m.detail:
                w.box(u, 36.01, .42, .57, .41, SHADE, .32)
        for dx in (-2.1, 0, 2.1):
            u = mid+dx
            for z, h in ((12.23,7.69),(20.64,10.22),(32.97,2.94)):
                if m.detail:
                    m.column(*w.xy(u, .13), z, .245, h, STONE, 8)
                    for level in (z+.04, z+h-.32):
                        w.box(u, level, .61, .63, .27, LIGHT, .11)
                    if z == 20.64:
                        for level in (24.13, 27.98):
                            w.box(u, level, .52, .55, .22, LIGHT, .13)
                else:
                    # Fold the shaft into two faces to retain light and shade.
                    for left, right, d0, d1 in ((-.245, 0, .13, .375), (0, .245, .375, .13)):
                        m.quad(w.pt(u+left, z, d0), w.pt(u+right, z, d1),
                               w.pt(u+right, z+h, d1), w.pt(u+left, z+h, d0), STONE)
                    for level in (z+.04, z+h-.32):
                        w.panel(u, level, .61, .27, LIGHT, .425)
                    if z == 20.64:
                        for level in (24.13, 27.98):
                            w.panel(u, level, .52, .22, LIGHT, .405)


def court(m, w, bays, west=False):
    for i in range(bays):
        x = w.length*(i+.5)/bays
        for z in (12.59,16.62,21.1,25,28.77,33.28):
            if west and z < 20:
                continue
            w.panel(x, z, 1.39, 2.38, room_window("384855", *w.pt(x, z)), .058)
            w.panel(x, z+1.11, 1.42, .12, WOOD, .09)
            if m.detail:
                w.box(x, z-.15, 1.63, .25, .15, STONE, .06)
            if west and i in (1, bays-2):
                if not m.detail:
                    # The deck hides its soffit from above. Join the five
                    # flat uprights to the fascia and turn the rail into the wall.
                    m.box(*w.xy(x, .55), z-.27, 2.41, 1.19, .21, SHADE,
                          w.angle, bottom=False)
                    w.panel(x, z+.86, 2.4, .095, SLATE, 1.08)
                    for k in range(-2, 3):
                        w.panel(x+k*.56, z-.06, .07, .92, SLATE, 1.08)
                    for side in (x-1.13, x+1.13):
                        m.quad(w.pt(side, z+.86), w.pt(side, z+.86, 1.08),
                               w.pt(side, z+.955, 1.08), w.pt(side, z+.955), SLATE)
                    continue
                w.box(x, z-.27, 2.41, 1.19, .21, SHADE, .55)
                w.box(x, z+.86, 2.4, .09, .095, SLATE, 1.08)
                for k in range(-4, 5):
                    m.box(*w.xy(x+k*.28, 1.08), z-.08, .07, .07, .96, SLATE,
                          w.angle)
                for sign in (-1, 1):
                    w.box(x+sign*1.13, z+.86, .08, 1.035, .095, SLATE, .5175)


def build(m):
    m.prism(PLAN, 0, 2.08, ashlar("998c85"), cap=False)
    m.prism(PLAN, 2.08, 12, ashlar("cab9a4"), cap=False)
    m.prism(PLAN, 12, 36.58, brick("c5b399"), cap=False)
    m.prism(PLAN, 36.58, 45.3, TILE, cap="908d82", roof=DECK)
    south, east, north, west, _, inset = list(m.walls(PLAN))
    street(m, north, 3)
    street(m, east, 5)
    court(m, south, 5)
    court(m, west, 6, True)
    court(m, inset, 3)
    for w, n in ((south, 2), (west, 2), (inset, 2)):
        w.box(w.length/2, 36.13, w.length, .54, .46, STONE)
        for j in range(n):
            dormer(m, w, (j+.5)*w.length/n, False)

    m.box(.56, -4.61, 45.3, 4.2, 4.71, 2.75, "b7b4aa")
    m.box(.56, -4.61, 48.05, 4.42, 4.93, .15, "dadbd4")
    m.box(1.9, 5.45, 45.3, 3.21, 4.05, .49, SLATE)
    for x in (1.21, 2.59):
        m.box(x, 5.45, 45.79, 1.25, 3.78, .13, glass("334956"))
    for x, y in ((-3.55,6), (-2,3), (3.61,-6.4), (.24,-9.9)):
        m.box(x, y, 45.3, 1.28, 1.51, .88, "ccc8b9")
        if m.detail:
            m.column(x, y, 46.18, .49, .1, SLATE, 10)
    if m.detail:
        for x in (-4.99, 4.1):
            m.box(x, 4.8, 45.3, .18, 11.6, .37, STONE)
