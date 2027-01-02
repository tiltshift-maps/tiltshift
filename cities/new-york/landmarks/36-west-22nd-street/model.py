"""Pelham's narrow two-bay loft on the south side of West 22nd."""
from art import brick, glass, metal, room_window

PLACE = dict(name="36 West 22nd Street", at=[-73.99212522, 40.74151661],
             angle=-29.01236, group="building", replace=[[0, 0, 2, 3]],
             view=[0, 12.8, 12.7, 20.85, 29, -156], frame=320, detail=52)

F = 13.535
stone, edge, shade = "eee8da", "fff6e6", "c4b8a5"
iron, sash, crown = metal("ece3cd"), metal("363436"), metal("302e32")
sills = (4.65, 8.45, 11.73, 15.01, 18.29, 21.7)


def escape(m):
    # The flights all climb toward the west. The first landing is wider.
    for i, z in enumerate(sills):
        left = -2.86
        right = .68 if not i else .36
        mid = (left + right) / 2
        w = right - left
        m.box(mid, F+.53, z-.11, w, 1.14, .11, metal("b6ac94"))
        m.box(mid, F+1.08, z+.85, w+.05, .06, .06, iron)
        n = 16 if m.detail else 5
        for j in range(n+1):
            x = left+w*j/n
            m.box(x, F+1.08, z-.02, .036, .036, .89, iron)
        for x in (left, right):
            m.box(x, F+.52, z+.85, .05, 1.1, .05, iron)
            if m.detail:
                m.beam((x, F-.03, z-.63), (x, F+.88, z-.08), .04, iron, 4)
        if m.detail:
            m.box(mid, F+1.08, z+.09, w, .05, .04, iron)
            for j in (4, 10):
                x = left+w*j/n
                for sign in (-1, 1):
                    for dz in (.23, .55):
                        m.beam((x, F+1.08, z+dz), (x+sign*w/n, F+1.08, z+dz+.17),
                               .019, iron, 4)
        if i:
            low = sills[i-1]
            for y in (.26, .86):
                m.beam((-.16, F+y, low-.03), (-2.24, F+y, z-.04), .072, iron, 4)
            if m.detail:
                for j in range(1, 12):
                    m.box(-.16-2.08*j/12, F+.56, low+(z-low)*j/12-.07,
                          .17, .62, .055, iron)


def arch(m, x, z):
    # Segmental head and deep intrados over the sixth-floor sash.
    steps = 12 if m.detail else 6
    def point(i, y, top=False):
        t = 2*i/steps-1
        return (x+1.175*t, F+y, z+(.59 if top else .29*(1-t*t)))
    for i in range(steps):
        a, b = point(i, 0), point(i+1, 0)
        m.quad(b, a, point(i, 0, True), point(i+1, 0, True), stone)
        m.quad(a, b, point(i+1, -.19), point(i, -.19), shade)
    m.box(x, F+.035, z+.27, .28, .11, .32, edge)
    if m.detail:
        m.box(x, F+.065, z+.49, .39, .16, .095, shade)


def build(m):
    m.box(0, -.1, 0, 6.388, 2*F-.2, 25.1, brick("a17c69"), top="d9d7cb")
    # Stone outer piers and broad shop opening with separate lobby to the east.
    for x in (-2.947, 2.947):
        m.box(x, F-.1, 0, .494, .2, .68, "716961")
        m.box(x, F-.1, .68, .494, .2, 23.32, stone)
    m.box(0, F-.1, 3.88, 5.4, .2, .77, stone)
    m.box(1.19, F-.1, 0, .22, .2, 3.88, stone)
    for x, w, sill, h, trim, y in ((2, 1.4, .13, 3.62, metal("bdbbb1"), -.09),
                                   (-.21, 2.58, .56, 3.09, sash, .12),
                                   (-2.1, 1.2, .1, 3.44, sash, -.125)):
        assert w > .2 and h > .18
        m.box(x, F+(y-.2)/2, 0, w, .2+y, 3.88, trim)
        m.box(x, F+y+.013, sill, w-.2, .026, h, glass("57717b"))
        if x != -.21:
            m.box(x, F+y+.03, 2.37, w-.1, .05, .1, trim)
            if m.detail:
                m.box(x+.19, F+y+.035, sill, .065, .045, h, trim)
                m.box(x-.28, F+y+.05, 1, .04, .06, .46, metal("d6bb88"))
    m.box(0, F-.1, 4.65, .7, .2, 19.35, stone)
    for i, z in enumerate(sills):
        h = (2.82, 2.32, 2.32, 2.32, 2.48, 2.3)[i]
        top = sills[i+1] if i < 5 else 24
        for x in (-1.525, 1.525):
            m.box(x, F-.156, z, 2.35, .088, h, sash)
            if i == 4:
                arch(m, x, z+h-.3)
            if i < 5:
                base = z+h+(.29 if i == 4 else 0)
                assert top > base
                m.box(x, F-.1, base, 2.35, .2, top-base, stone)
                if m.detail and i in (1, 2, 3):
                    for dz in (.21, .3):
                        m.box(x, F+.018, base+dz, 2.34, .05, .04, shade)
            paint = room_window("546578" if i%2 else "485967", x, F, z)
            for dx in (-.56, .56):
                m.box(x+dx, F-.095, z+.09, 1.0, .04, h-.18, paint)
                if m.detail:
                    for level in ((.45, .77) if not i else (.53,)):
                        m.box(x+dx, F-.064, z+h*level, 1.04, .044, .07, sash)
            if m.detail:
                m.box(x, F-.063, z, .088, .115, h-.02, sash)
                m.box(x, F+.025, z-.08, 2.42, .18, .08, edge)
                if (x > 0 and i in (1, 2, 3, 5)) or (x < 0 and i in (1, 2)):
                    u = x+(.56 if i != 1 else -.56)
                    m.box(u, F+.08, z+.05, .61, .36, .38, "847b70")
                    m.box(u, F+.27, z+.09, .52, .035, .29, sash)
        # Plain rear elevation facing the court.
        for x in (-2, 0, 2):
            m.box(x, -F-.03, z, 1.24, .08, 1.93, sash)
            m.box(x, -F-.08, z+.09, 1.07, .04, 1.75, room_window("596572", x, -F, z))
            if m.detail:
                m.box(x, -F-.1, z+.93, 1.12, .05, .07, sash)
                m.box(x, -F-.09, z-.08, 1.42, .22, .11, shade)
    for z in (8.45, 21.7):
        m.box(0, F+.085, z-.24, 6.36, .25, .13, shade)
        m.box(0, F+.13, z-.11, 6.38, .34, .11, edge)
    m.box(0, F-.025, 24, 6.388, .35, 1.1, crown)
    for z, d, h in ((24, .25, .12), (24.78, .56, .17), (24.95, .68, .15)):
        m.box(0, F+d/2, z, 6.37, d, h, metal("464247"))
    for j in range(-6, 7):
        big = j%6 == 0
        m.box(j*.5, F+.29, 24 if big else 24.5, .27 if big else .15,
              .45, .78 if big else .28, crown)
    if m.detail:
        for j in range(-24, 25):
            m.box(j*.125, F+.18, 24.4, .077, .09, .09, metal("60595b"))
    escape(m)
    # Registered L-shaped roof house, with low parapets along the party lines.
    house = [(.1, 4), (1.1, 4), (1.1, -.36), (3.194, -.36), (3.194, 6.6), (.1, 6.6)]
    m.prism(house, 25.1, 28, "aca394", cap="eae6d9")
    for x, a, b in ((-3.11, -F, F-.2), (3.11, -F, -.36), (3.11, 6.6, F-.2)):
        m.box(x, (a+b)/2, 25.1, .168, b-a, .24, shade)
    if m.detail:
        m.box(.08, 5.25, 25.1, .08, 1.04, 2.12, metal("776e67"))
        for y in (1.2, 2.5):
            m.box(1.07, y, 26.4, .1, .91, .69, sash)
            for j in range(4):
                m.box(1.01, y, 26.47+j*.15, .055, .86, .05, "888682")
