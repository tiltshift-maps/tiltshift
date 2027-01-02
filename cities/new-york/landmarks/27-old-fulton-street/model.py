"""Long Island Safe Deposit Company, Fulton Ferry."""
from math import cos, sin, pi
from art import metal, room_window

# Old Fulton, splayed entry, Front, shared wall, and two rear returns.
PLAN = [(-9.57446, -2.09355), (-1.96111, -7.73628), (.35118, -8.45507),
        (8.75461, -4.85039), (3.04973, 8.46357), (1.96801, 10.98817),
        (-.75361, 9.82077), (-6.58607, 1.94285)]
PLACE = dict(name="Long Island Safe Deposit Company Building (Grimaldi’s)",
             at=[-73.99323182, 40.7026364], group="building",
             view=[-.6, -2, 7.2, 20.45, 54, -9], frame=320, replace=[[0, 0, 3, 3]])

IVORY = "f5f1e8"
BODY = "e3dfd7"
SHADOW = "b6afa6"
IRON = metal("343434")


def arc(m, w, x, z, r, width, out, color, full=False):
    n = (12 if m.detail else 7) * (2 if full else 1)

    def point(i, radius):
        t = pi * (2 if full else 1) * i / n
        return w.pt(x + radius*cos(t), z + radius*sin(t), out)

    for i in range(n):
        m.quad(point(i, r), point(i, r+width), point(i+1, r+width),
               point(i+1, r), color)


def opening(m, w, x, upper, entry):
    sill = 8.4 if upper else (.6 if entry else 1.25)
    spring = 11.74 if upper else 5.12
    r = .87 if entry else (1.01 if upper else .98)
    pane = room_window("586774" if upper else "484b49", *w.pt(x, sill))
    w.arch(x, sill, 2*r, spring+r-sill, pane, .055, 12 if m.detail else 7)
    arc(m, w, x, spring, r, .17, .12, IVORY)
    if m.detail:
        arc(m, w, x, spring, r+.035, .043, .16, SHADOW)
        w.box(x, spring+r-.06, .32, .23, .31, IVORY, .09)
        for sign in (-1, 1):
            w.box(x+sign*(r+.07), sill, .14, .16, spring-sill, IVORY, .06)
            w.box(x+sign*(r+.08), spring-.1, .23, .24, .12, BODY, .08)
    if upper:
        # Paired lights with a circular opening in the spandrel.
        for sign in (-1, 1):
            arc(m, w, x+sign*r/2, spring, r/2-.042, .084, .108, IVORY)
        arc(m, w, x, spring+r*.65, r*.30, .069, .115, IVORY, True)
        w.panel(x, sill, .094, spring-sill, IVORY, .11)
        if m.detail:
            w.panel(x, spring-.13, r*2, .034, BODY, .14)
            w.box(x, sill-.13, 2*r+.2, .3, .13, IVORY, .09)
            if entry:
                for i in range(-4, 5):
                    w.box(x+i*.19, 7.77, .085, .18, .5, IVORY, .09)
                w.box(x, 8.27, 1.86, .32, .13, IVORY, .08)
            else:
                w.panel(x, 7.73, 1.94, .5, "d0cbc2", .035)
                arc(m, w, x, 7.98, .18, .057, .083, IVORY, True)
                for sign in (-1, 1):
                    w.panel(x+sign*.62, 7.79, .57, .38, IVORY, .071)
                arc(m, w, x, 13.22, .16, .07, .07, IVORY, True)
    elif entry:
        w.box(x, spring-.1, 1.81, .2, .12, IVORY, .073)
        w.panel(x, sill, .1, 3.28, IRON, .09)
        w.panel(x, 3.61, 1.74, .15, IRON, .093)
        for i in range(3):
            d = 1.17-i*.31
            w.box(x, .2*i, 2.12, d+.04, .2, "989084", d/2-.02)
        if m.detail:
            for sign in (-1, 1):
                w.box(x+sign*.12, 1.25, .037, .13, .46, metal("c09b64"), .11)
    else:
        # Guard bars follow the curved head, leaving the arch moulding clear.
        count = 5 if m.detail else 2
        for i in range(-count, count+1):
            dx = i*.91/count
            h = spring-sill+(r*r-dx*dx)**.5-.04
            w.panel(x+dx, sill, .037 if m.detail else .054, h, IRON, .15)
        for z in (2.56, 3.92, 5.08):
            w.panel(x, z, 1.96, .044, IRON, .18)
        if m.detail:
            arc(m, w, x, spring, .82, .044, .182, IRON)
            w.panel(x, sill, .085, spring-sill, BODY, .095)
            w.box(x, 1.12, 2.16, .25, .13, IVORY, .085)


def build(m):
    # Zero lets the decoder sink each wall foot below the sloping terrain.
    m.prism(PLAN, 0, 14.05, BODY, "aaa69f")
    for index, w in enumerate(m.walls(PLAN)):
        length = w.length
        mid = length/2
        if index >= 3:
            w.box(mid, 14.05, length, .18, .37, "c3bdb3", -.09)
            continue
        entry = index == 1
        bays = 1 if entry else 3
        pitch = (length-.76)/bays
        for i in range(bays):
            opening(m, w, .38+pitch*(i+.5), True, entry)
            opening(m, w, .38+pitch*(i+.5), False, entry)
        if not entry:
            w.box(mid, -.1, length, .19, .39, "938d85", .035)
            for i in (1, 2):
                x = .38+i*pitch
                for base, top in ((.29, 6.84), (7.57, 13.54)):
                    w.box(x, base, .43, .21, top-base, "eeeae2", .075)
                    w.box(x, top-.24, .61, .32, .24, IVORY, .12)
                    if m.detail:
                        w.box(x, base, .56, .31, .28, BODY, .125)
                        w.box(x, top-.33, .5, .24, .09, SHADOW, .115)
        # Broad rusticated corner piers and projecting paired console blocks.
        for sign in (-1, 1):
            width = .28 if entry else .61
            x = mid+sign*(mid-width/2)
            for base, top in ((0, 6.84), (7.57, 13.54)):
                w.box(x, base, width, .26, top-base, "d7d2c9", .105)
                if m.detail:
                    for j in range(12):
                        step = (top-base)/12
                        w.box(x, base+j*step+.028, width-.02, .12,
                              step-.056, IVORY, .234)
                        w.panel(x, base+j*step+.14, width*.65, .21, BODY, .314)
            w.box(x, 13.31, width, .44, 1.23, IVORY, .19)
            if m.detail:
                for dx in (-.16, .16) if not entry else (0,):
                    w.box(x+dx, 13.6, .145, .49, .96, "ede8dd", .28)
        for z, height, depth, paint in (
                (6.84, .12, .28, IVORY), (6.96, .44, .17, BODY),
                (7.4, .17, .37, IVORY), (13.54, .16, .25, IVORY),
                (13.7, .45, .21, BODY), (14.15, .27, .4, IVORY)):
            w.box(mid, z, length, depth+.07, height, paint, (depth-.07)/2)
        if m.detail:
            n = round(length/.23)
            for j in range(n):
                for z, d in ((7.27, .23), (14.02, .29)):
                    w.box(length*(j+.5)/n, z, .114, .145, .13, IVORY, d)

    # Rear exhaust run and grouped low mechanical housings.
    zinc = metal("858789")
    for x, y, a, b, h in [(-1.7, 4.4, 2.6, 1.7, 1.16), (.38, 6.8, 1.68, 1.4, .81),
                          (-.34, 2.22, 4.5, .56, .52), (3.97, 1.32, .73, 2.45, .68)]:
        m.box(x, y, 14.05, a, b, h, zinc, .405, top="d2d0c8")
    for x, y, r, h in [(-3.65, 3.35, .34, 1.84), (.8, 4.8, .26, 1.4),
                       (4.64, -.32, .21, .86)]:
        m.column(x, y, 14.05, r, h, zinc, 8)
        m.column(x, y, 14.05+h, r*1.19, .14, "656467", 8)
    if m.detail:
        for x, y in [(-2.24, 4.17), (-1.16, 4.63)]:
            m.column(x, y, 15.21, .43, .09, "515356", 12)
        for i in range(6):
            m.box(-3+i*1.35, -2.75+i*.58, 14.05, .048, 4.55, .044, "96938e", .405)
