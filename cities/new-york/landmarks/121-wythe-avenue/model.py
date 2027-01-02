from art import brick, glass, lit, metal, room_window

PLACE = dict(name="121 Wythe Avenue · Heatonist Brooklyn",
             at=[-73.95947707, 40.72018015], angle=-129.346,
             group="building", replace=[[0, 0, 2, 2]],
             view=[0, -7.44, 5.62, 21.04, 59, 125], frame=350)

# Local x points to 123. Follow the taller tile wall on the other side
# except at its light well and ahead of its street return.
F = -7.458
R = 7.458
PLAN = [(-3.879, F), (3.875, F), (3.879, R), (-3.876, R),
        (-3.876, 7.152), (-3.877, 1.733), (-3.878, -1.185)]
FIT = PLAN[:3] + [(-3.25, R), (-3.25, 2.38), (-3.877, 2.38),
                  (-3.878, -.49), (-3.23, -.49), (-3.23, -6.81),
                  (-3.879, -6.81)]
iron = metal("32343a")
edge = metal("535256")
stone = "d8c7ae"
hood = "955c48"


def build(m):
    m.prism(FIT, 0, 10.78, brick("ae6048"), cap="b3b1a8")
    front = m.wall((-4, F), (4, F))
    rear = m.wall((4, R), (-4, R))

    def face(x, z, width, height, depth, tint, out=0):
        assert min(width, height, depth) > 0
        front.box(4+x, z, width, depth, height, tint, out)

    # Black glazed brick, separate residential passage, folding shop lights.
    face(0, 0, 7.74, 3.54, .07, brick("29282c"))
    face(0, 3.48, 7.74, .37, .19, iron)
    face(0, 3.83, 7.74, .095, .32, edge)
    face(0, 3.43, 7.73, .065, .21, edge)
    for x, width, sill in [(-2.77, 1.25, .13), (-.65, 1.31, .55),
                           (.59, 1.11, .12), (1.83, 1.31, .55)]:
        entry = sill < .2
        face(x, sill, width, 2.62-sill, .078, iron, .066)
        front.panel(4+x, sill+.075, width-.14, 2.47-sill,
                    glass("283440" if entry else "526675"), .117)
        face(x, sill-.08, width+.06, .08, .36 if entry else .23, stone, .08)
        if not entry:
            face(x, sill, .05, 2.04, .11, iron, .098)
        if m.detail:
            for i in range(1, 5):
                if .51*i > sill:
                    face(x, .51*i, width-.09, .043, .095, iron, .09)
            if entry:
                face(x-.37, .96, .045, .29, .13, "b39b72", .15)
    face(-2.77, 2.62, 1.25, .62, .15, iron, .03)
    front.panel(1.23, 2.67, 1.09, .49, glass("465057"), .12)
    for x in (-.79, 1.97):
        face(x, 2.927, .17, .16, .16, iron, .085)
        m.ellipsoid(x, F-.20, 3.01, .109, .109, .109, lit("fff4db"),
                    8 if m.detail else 5, 5 if m.detail else 3)

    # Shallow segmental hoods and a two-light sash.
    for z in (4.4, 7.4):
        for x in (-2.48, 0, 2.48):
            paint = room_window("485766", x, F, z)
            face(x, z, 1.12, 1.92, .105, "503f38")
            front.panel(4+x, z+.06, .966, 1.795, paint, .068)
            face(x, z-.103, 1.32, .107, .26, hood)
            face(x, z+.96, 1, .066, .078, "d6c9b6", .062)
            if m.detail:
                for sign in (-1, 1):
                    face(x+sign*.493, z+.03, .057, 1.84, .09, stone, .064)
                    face(x+sign*.48, z-.21, .128, .127, .17, hood)
                face(x, z+1.825, 1, .052, .10, stone, .067)
            n = 8 if m.detail else 4
            for i in range(n):
                def point(j, rise, out):
                    t = 2*j/n - 1
                    return x+.694*t, F-out, z+1.866+.118*(1-t*t)+rise
                a, b = i, i+1
                m.quad(point(a, 0, .13), point(b, 0, .13),
                       point(b, .17, .13), point(a, .17, .13), hood)
                for level in (0, .17):
                    m.quad(point(a, level, 0), point(b, level, 0),
                           point(b, level, .13), point(a, level, .13), "794938")
                if m.detail:
                    m.beam(point(a, .16, .13), point(b, .16, .13), .046, "cf9171", 5)
            for j in (0, n):
                m.quad(point(j, 0, 0), point(j, 0, .13),
                       point(j, .17, .13), point(j, .17, 0), hood)

    for z in (.83, 4.4, 7.4):
        for x in (-2, -.35, 1.25, 2.8):
            s = 4-x
            rear.box(s, z, 1, .076, 1.72, "59483f")
            rear.panel(s, z+.07, .862, 1.58, room_window("50606a", x, R, z), .058)
            rear.box(s, z-.1, 1.14, .21, .105, stone)
            if m.detail:
                rear.box(s, z+.84, .94, .094, .06, stone, .046)
                rear.box(s, z+1.69, 1.15, .14, .15, hood)

    # Pressed cornice with four deep consoles and three diamond panels.
    for z, h, depth, tint in [(9.8, .12, .26, edge), (9.92, .53, .17, iron),
                              (10.45, .2, .59, edge), (10.65, .18, .84, iron)]:
        face(0, z, 7.746, h, depth, tint)
    for x in (-3.56, -1.19, 1.19, 3.56):
        face(x, 9.69, .235, .89, .39, iron, .08)
        face(x, 10.31, .321, .26, .48, edge, .142)
        if m.detail:
            for z, d in [(9.76, .26), (10.18, .316), (10.42, .397)]:
                face(x, z, .285, .087, .17, "726862", d-.06)
    if m.detail:
        for x in (-2.38, 0, 2.38):
            face(x, 10.01, 1.865, .34, .122, edge, .048)
            for sign in (-1, 1):
                for end in (-1, 1):
                    m.beam((x+.248*sign, F-.113, 10.18),
                           (x, F-.113, 10.18+.161*end), .039, "aca18e", 5)
        for i in range(29):
            face((i-14)*.23, 10.355, .105, .11, .18, edge, .14)

    escape(m)
    # Low coping returns stop at the taller adjoining walls.
    m.box(.31, R-.085, 10.76, 7.09, .159, .26, "897366")
    for x, y, length in [(3.78, 0, 14.55), (-3.14, -3.63, 6.24),
                         (-3.16, 4.85, 4.9), (-3.78, .945, 2.84)]:
        m.box(x, y, 10.75, .165, length, .29, "906f60")
    m.box(-2.56, .55, 10.76, 1.02, 1.44, .24, edge)
    m.box(-2.56, .55, 11, .91, 1.31, .114, glass("62727a"))
    m.box(-2.57, 2.47, 10.75, .76, .85, .43, "a59d90")
    m.box(-2.57, 2.47, 11.18, .85, .94, .092, "e7e3da")
    for x, y in [(-2.93, -3.62), (3.37, 3.7), (3.37, 5.85)]:
        m.box(x, y, 10.74, .53, .79, .73, brick("8a5142"))
        m.box(x, y, 11.47, .61, .87, .09 if m.detail else .112, "cab8a3")
        if m.detail:
            m.box(x, y, 11.56, .34, .53, .022, iron)
    if m.detail:
        for j in range(3):
            m.box(-2.56, .55+(j-1)*.405, 11.095, .96, .046, .045, edge)


def escape(m):
    for x, z in [(-1.96, 4.22), (0, 7.22)]:
        m.box(x, F-.48, z, 2.44, 1.03, .108, iron)
        count = 15 if m.detail else 5
        for i in range(count+1):
            m.box(x-1.18+2.36*i/count, F-.948, z+.1, .042, .045, .86, iron)
        m.box(x, F-.948, z+.94, 2.45, .084, .075, iron)
        for side in (-1, 1):
            u = x+side*1.18
            m.box(u, F-.46, z+.94, .07, .976, .075, iron)
            m.beam((u, F+.02, z-.61), (u, F-.84, z+.03), .047, iron, 4)
            if m.detail:
                for j in range(1, 5):
                    m.box(u, F-.18*j, z+.094, .043, .041, .87, iron)
    for d in (.24, .81):
        m.beam((-1.71, F-d, 4.27), (.44, F-d, 7.26), .063, iron, 4)
    if m.detail:
        for i in range(1, 15):
            m.box(-1.71+2.15*i/15, F-.525, 4.27+2.99*i/15, .183, .63, .047, iron)
        for x in (-2.68, -2.22):
            m.box(x, F-1, 3.25, .049, .063, 2.05, iron)
        for j in range(7):
            m.box(-2.45, F-1, 3.33+j*.307, .5, .051, .044, iron)
