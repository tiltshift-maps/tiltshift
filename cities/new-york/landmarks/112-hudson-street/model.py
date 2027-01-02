"""Hudson wing of the Berger & Baylies loft, west front first."""
from art import brick, glass, metal, room_window

# Local x runs back into the block. The small diagonal is the rear court.
plan = [(-11.036, -3.234), (12.171, -3.234), (12.173, -.652),
        (9.940, .395), (9.940, 3.400), (-11.036, 3.400)]
PLACE = dict(name="112 Hudson Street", at=[-74.00836086, 40.71957615],
             angle=-7.3033, group="building", view=[-11.1, .08, 12.9, 20.64, 43, 106],
             replace=[[0, 0, 2, 2]])

iron = metal("333741")
edge = metal("555760")
sand = "d5af8b"
red = brick("b8543d")


def build(m):
    m.prism(plan, 0, 22.86, brick("974d40"), cap="827e7b")
    w = m.wall(plan[-1], plan[0])
    mid = w.length / 2
    # Recessed shop, plate window, paired residential doors.
    w.box(mid, .01, 6.58, .12, 4.36, iron)
    bays = [mid-1.72, mid, mid+1.72]
    for i, s in enumerate(bays):
        sill = (.18, .66, .85)[i]
        w.panel(s, sill, 1.39, 3.51-sill, room_window("53717c", *w.pt(s, sill)), .083)
        w.box(s, 2.73, 1.47, .09, .11, iron, .095)
        if i != 1:
            w.box(s, .07, .075, .1, 2.65, iron, .11)
        if m.detail:
            w.box(s, sill-.09, 1.43, .18, .09, edge, .13)
            if i == 2:
                for dx in (-.34, .34):
                    w.panel(s+dx, .17, .51, .48, edge, .08)
                    w.panel(s+dx, .23, .4, .36, iron, .1)
                for dx in (-.1, .1):
                    w.box(s+dx, 1, .038, .08, .28, "d7aa69", .16)
    for s in (mid-.86, mid+.86):
        m.column(*w.xy(s, .12), .03, .155, 3.62, iron, 12 if m.detail else 6)
        for z, h, r in [(0, .35, .21), (3.35, .29, .23)]:
            w.box(s, z, r*2, r*2, h, edge, .12)
        if m.detail:
            for z in (.44, 1.99, 2.1, 3.16, 3.26):
                m.column(*w.xy(s, .12), z, .18, .055, edge, 12)
    ends = [.37, w.length-.37]
    for s in ends:
        w.box(s, 0, .69, .29, 3.61, edge, .05)
        if m.detail:
            for z in (.38, 1.35, 2.32):
                w.panel(s, z, .54, .82, iron, .21)
                w.panel(s, z+.1, .42, .62, edge, .23)
                w.box(s, z-.12, .7, .35, .09, iron, .08)
    w.box(mid, 3.61, 6.6, .39, .5, iron, .125)
    w.box(mid, 4.11, 6.62, .65, .19, edge, .21)
    if m.detail:
        for i in range(24):
            w.box(.21+i*.27, 3.91, .118, .24, .2, edge, .36)

    w.box(mid, 4.31, 6.61, .08, 18.84, red)
    for s in ends:
        w.box(s, 4.32, .71, .32, 18.8, red, .05)
        for z in (5.14, 6.23, 7.32, 8.18, 9.21, 11.45, 12.58, 15.46, 18.31, 19.4, 21.71):
            w.box(s, z, .73, .37, .16, iron if z < 8 else sand, .06)
        for z in (8.32, 18.48, 21.88):
            w.box(s, z, .74, .43, .3, sand, .08)
            if m.detail:
                w.box(s, z+.3, .74, .51, .075, "eed0a6", .09)
                w.panel(s, z+.055, .47, .19, "a87c60", .31)
        if m.detail:
            for dx in (-.16, 0, .16):
                w.panel(s+dx, 15.92, .056, 2.16, "733930", .225)
    w.box(mid, 23.15, 6.63, .39, .105, iron, .04)

    floors = [(4.54, 3.24), (8.85, 2.45), (12.75, 2.35), (15.93, 2.18), (19.06, 2.31)]
    for j, (z, h) in enumerate(floors):
        w.box(mid, z-.14, 5.16, .38, .14, edge, .105)
        w.box(mid, z+h, 5.17, .33, .3, iron, .096)
        for i, s in enumerate(bays):
            color = ("678392", "4c6978", "79929b")[(j+i*2) % 3]
            w.panel(s, z, 1.72, h, iron, .064)
            w.panel(s, z+.09, 1.4, h-.18, room_window(color, *w.pt(s, z)), .087)
            w.box(s, z+h*.49, 1.46, .075, .073, iron, .106)
            if m.detail:
                w.box(s, z+.04, .038, .045, h-.08, iron, .104)
                for dx in (-.73, .73):
                    w.box(s+dx, z, .063, .12, h, edge, .079)
        for s in (mid-.86, mid+.86):
            w.box(s, z, .19, .31, h, iron, .073)
            if m.detail:
                for a in (z, z+h-.21):
                    w.box(s, a, .28, .36, .21, edge, .09)
                w.box(s, z+.23, .05, .065, h-.46, edge, .215)
        escape(m, w, mid, j, z, floors)

    # Windows onto the light courts only, clear of the Franklin return.
    for wall, slots in [(m.wall(plan[0], plan[1]), [15.1, 16.85, 18.6, 20.35, 22.1]),
                        (m.wall(plan[3], plan[4]), [.78, 2.23]),
                        (m.wall(plan[2], plan[3]), [1.22])]:
        for z, h in floors:
            for s in slots:
                wall.panel(s, z, 1.12, 1.91, iron, .026)
                wall.panel(s, z+.08, .96, 1.75, room_window("57717b", *wall.pt(s, z)), .049)
                if m.detail:
                    wall.box(s, z-.09, 1.24, .21, .1, sand, .04)
                    wall.panel(s, z+.95, 1, .08, iron, .068)

    for wall in list(m.walls(plan))[:-1]:
        wall.box(wall.length/2, 22.86, wall.length, .16, .29, "795451", -.09)
    m.box(-6.36, .12, 22.86, 7.98, 5.34, .12, "aa9180")
    if m.detail:
        for i in range(15):
            m.box(-9.9+i*.51, -.01, 22.98, .026, 5, .018, "806957")
    m.box(6.88, .68, 22.86, 4.12, 3.56, 2.16, brick("815448"))
    m.box(6.88, .68, 25.02, 4.37, 3.8, .16, "989390")
    m.box(4.79, .58, 22.86, .1, 1.09, 1.93, iron)
    for x in (.15, 2.08):
        m.box(x, 2.04, 22.86, 1.46, 1.38, .78, "b1b0a7")
        m.column(x, 2.04, 23.64, .49, .09, iron, 12)
        if m.detail:
            for i in range(5):
                m.box(x, 1.33, 22.98+i*.105, 1.24, .06, .054, edge)


def escape(m, w, mid, j, z, floors):
    # Broader third-floor landing, then narrow baskets on the middle sash.
    span = 3.23 if j == 1 else 1.74
    c = mid+.67 if j == 1 else mid
    w.box(c, z-.09, span, 1.03, .1, iron, .67)
    for level in ([.19, .93] if m.detail else [.93]):
        w.box(c, z+level, span, .065, .064, iron, 1.15)
        for s in (c-span/2+.03, c+span/2-.03):
            w.box(s, z+level, .06, 1.11, .064, iron, .6)
    n = int(span*6) if m.detail else 4
    for k in range(n+1):
        s = c+(span-.06)*(k/n-.5)
        w.box(s, z, .04, .04, .94, iron, 1.15)
        if k in (0, n):
            w.box(s, z, .046, .046, .94, iron, .19)
            m.beam(w.pt(s, z-.69, 0), w.pt(s, z-.06, 1.04), .043, iron, 4)
            if m.detail:
                for out in (.45, .68, .91):
                    w.box(s, z, .035, .035, .94, iron, out)
    a, b = (mid-.55, mid+.41) if j else (mid-.76, mid-.76)
    low = floors[j-1][0] if j else 1.98
    out = .77 if j else 1.19
    for dx in (-.25, .25):
        m.beam(w.pt(a+dx, low, out), w.pt(b+dx, z, out), .044, iron, 4)
    count = 11 if m.detail else 6
    for k in range(1, count):
        t = k/count
        w.box(a+(b-a)*t, low+(z-low)*t, .52, .14, .046, edge, out)
