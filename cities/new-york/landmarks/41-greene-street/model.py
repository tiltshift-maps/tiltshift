"""The north half of a paired Greene Street iron front."""
from art import brick, glass, metal, room_window, rectangle

PLACE = dict(name="41–43 Greene Street", group="building",
             at=[-74.00213761, 40.72209524], angle=56.896,
             replace=[[0, 0, 2, 2]], detail=48, frame=340,
             view=[0, -13.4, 14, 20.18, 46, -65])

sage = "819688"
edge = "a6b4a0"
deep = "526b61"
sash = "324d49"
rail = metal("829486")
red = brick("9b5646")
bays = (-4.6, -2.3, 0, 2.3, 4.6)
levels = (5.66, 11.05, 15.56, 19.62, 23.02, 26.02)


def shaft(m, x, z, h):
    y = -15.22
    if not m.detail:
        m.box(x, y, z, .37, .51, h, sage)
        m.box(x, y, z+h-.31, .52, .55, .31, edge)
        return
    m.box(x, y, z, .51, .55, .24, deep)
    m.lathe(x, y, [(.25, z+.24), (.25, z+.32), (.19, z+.4),
                   (.19, z+h*.31), (.215, z+h*.31+.05),
                   (.18, z+h*.31+.12), (.16, z+h-.43),
                   (.205, z+h-.38), (.19, z+h-.32), (.285, z+h-.13)], sage, 10)
    m.box(x, y, z+h-.13, .58, .6, .13, edge)
    for dx in (-.11, 0, .11):
        dy = .13 if dx else .17
        m.wire((x+dx, y-dy-.02, z+h*.31+.12), (x+dx, y-dy, z+h-.43), .016, deep)
    for dx in (-.17, .17):
        m.beam((x+dx*.5, y-.17, z+h-.37), (x+dx, y-.23, z+h-.14), .055, edge, 5, .09)


def escape(m, i, z, top):
    # Rolled ends of the iron galleries, with the drop ladder on the street side.
    path = [(-1.15, -15.24), (-1.15, -15.86), (-.99, -16.23),
            (-.59, -16.39), (2.89, -16.39), (3.29, -16.23),
            (3.45, -15.86), (3.45, -15.24)]
    m.prism(path, z, z+.105, deep, bottom=True)
    m.rail([(x, y, z+1.02) for x, y in path], .043, rail, 4)
    for x, y in path + [(x, -16.39) for x in (.23, 1.15, 2.07)]:
        m.beam((x, y, z+.08), (x, y, z+1.02), .036, rail, 4)
    if m.detail:
        for j in range(20):
            x = -.52+j*.174
            m.wire((x, -16.39, z+.09), (x, -16.39, z+1.02), .019, rail)
        for x in (-.65, 2.95):
            m.beam((x, -14.77, z-.61), (x, -16.22, z), .044, deep)
        m.wire((-.59, -16.39, z+.83), (2.89, -16.39, z+.83), .02, rail)
    lo = z if i else z-1.22
    hi = top if i < 4 else 27.18
    for x in (1.41, 1.99):
        m.beam((x, -16.41, lo), (x, -16.41, hi), .045, rail, 4)
        if i == 4:
            m.beam((x, -16.41, hi), (x, -15.03, hi), .045, rail, 4)
            m.beam((x, -15.03, hi), (x, -15.03, 26.84), .045, rail, 4)
    for k in range(round((hi-lo)/.32)):
        a = lo+.15+k*.32
        m.wire((1.41, -16.41, a), (1.99, -16.41, a), .025, rail)


def storefront(m, x, i):
    door = i % 2 == 0
    sill = .51 if i < 4 else .04
    m.box(x, -14.81, .01, 2.26, .15, 5.08, "416960")
    if door:
        if i < 4:
            for n in range(3):
                m.box(x, -15.52+n*.24, 0, 1.78, .24, .17*(n+1), "494343")
            if m.detail and i == 2:
                for post in (-.84, .84):
                    m.rail([(post, -15.59, .16), (post, -15.59, .94),
                            (post, -14.96, 1.32)], .03, sash, 5)
        m.box(x, -14.94, sill, 1.68, .15, 3.25-sill, deep)
        for dx in (-.39, .39):
            m.box(x+dx, -15.03, sill+.65, .64, .06, 2.48-sill, glass("354e54"))
            if m.detail:
                m.box(x+dx, -15.04, sill+.12, .59, .09, .39, "53766a")
                m.box(x+dx*.27, -15.1, sill+.91, .045, .1, .36, "caa267")
        m.box(x, -14.93, 3.39, 1.84, .13, 1.53, glass("465e61"))
    else:
        m.box(x, -14.91, 1.22, 1.94, .13, 3.7, room_window("415d61", x, -14.91, 1.22))
        m.box(x, -15, 1.09, 2, .26, .13, edge)
        if m.detail:
            m.box(x, -14.92, .14, 1.81, .14, .78, deep)


def roof(m):
    # Paired roof lights staggered down the centre of the loft.
    for x, y in ((-1.68, -.32), (.75, -4.61), (0, 13.16)):
        z = 3 if y > 11 else 26.9
        w, d = (3.4, 1.95) if y > 11 else (2.28, 4.12)
        m.box(x, y, z, w, d, .25, "807972")
        m.prism(rectangle(x, y, w, d), z+.25, z+.94, glass("657982"),
                roof=rectangle(x, y, w*.29, d*.66))
        if m.detail:
            for sign in (-1, 1):
                for k in (-.26, 0, .26):
                    m.beam((x+sign*w*.5, y+d*k, z+.25),
                           (x+sign*w*.145, y+d*k, z+.94), .035, "afb5ae", 4)
    m.box(-3.52, -10.75, 26.9, 5.28, 6.35, 2.44, brick("815a50"))
    m.box(-3.52, -10.75, 29.34, 5.48, 6.55, .18, "726865")
    m.box(-3.92, -10.93, 29.52, 1.32, 1.84, .59, "b6ada0")
    m.column(-3.92, -10.93, 30.11, .51, .16, metal("635e58"), 10)
    for x in (-5.2, -4.15):
        m.column(x, 9.72, 26.9, .31, 1.14, "95867a", 8)
        m.column(x, 9.72, 28.04, .4, .17, "c5bcae", 8)
    for x in (-6.6, 6.6):
        m.box(x, -1.82, 26.9, .23, 25.74, .23, "a69887")
    if m.detail:
        for k in range(1, 11):
            m.box(0, 11-k*1.99, 26.9, 12.95, .036, .032, "bcb6aa")


def build(m):
    # Project the surveyed party lines through both tiers.
    m.prism([(-6.757, -14.77), (6.751, -14.77), (6.757, 11.06), (-6.751, 11.06)],
            0, 26.9, brick("aa735d"), cap="dad5c9")
    m.prism([(-6.751, 11.06), (6.757, 11.06), (6.758, 15.185), (-6.75, 15.185)],
            0, 3, red, cap="c9c5b9")
    m.box(0, -14.76, 0, 13.49, .06, 26.02, sage)
    # Recessed dark reveals and shallow projecting sash frames.
    for i, x in enumerate(bays):
        storefront(m, x, i)
    for i, (base, top) in enumerate(zip((0,)+levels[:-1], levels)):
        for x in (-6.23, 6.23):
            m.box(x, -14.99, base, .99, .61, top-base, sage)
            if m.detail:
                for t in (.26, .33, .63, .7):
                    m.box(x, -15.29, base+t*(top-base), .98, .13, .075, edge)
                for j in range(-3, 4):
                    m.box(x+j*.115, -15.31, base+.34*(top-base), .042, .08, .28*(top-base), deep)
        for j in range(6):
            shaft(m, -5.75+2.3*j, base, top-base-.51)
        m.box(0, -15.08, top-.51, 13.45, .87, .33, deep)
        m.box(0, -15.18, top-.18, 13.49, .95, .18, sage)
        if m.detail:
            m.box(0, -15.42, top-.46, 13.43, .32, .09, edge)
            for x in (-6.2, 6.2):
                m.box(x, -15.48, top-.51, 1.02, .48, .49, sage)
            if not i:
                for k in range(-17, 18):
                    m.box(k*.34, -15.53, top-.33, .14, .21, .15, edge)
        if not i:
            continue
        for x in bays:
            h = top-base-.83
            assert h > .26
            m.box(x, -14.945, base+.13, 2.05, .45, h+.1, sash)
            m.box(x, -15.19, base+.18, 1.87, .06, h, room_window("506777", x, -15.19, base+.18))
            m.box(x, -15.23, base+.18+h*.5, 1.9, .08, .095, sash)
            m.box(x, 11.09, base+.32, 1.66, .11, h-.26, room_window("465862", x, 11.09, base))
            if m.detail:
                m.box(x, 11.15, base+.18, 1.87, .26, .14, "c7b19a")
                m.box(x, 11.16, base+.27+h*.5, 1.68, .09, .09, sash)
                m.box(x, 11.17, base+.32, .078, .09, h-.26, sash)
                m.box(x, -15.31, base+.05, 2, .46, .11, edge)
        escape(m, i-1, base, top)
    m.box(0, -14.96, 26.02, 13.5, .46, .98, red)
    for x in (-6.2, 6.2):
        m.box(x, -15.11, 26.02, 1.03, .34, 1.17, red)
    roof(m)
