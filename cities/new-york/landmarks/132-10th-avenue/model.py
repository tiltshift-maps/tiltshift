"""132 Tenth Avenue. Local X runs from the shop towards the yard."""
from math import cos, sin, pi
from art import brick, metal, room_window, glass, window, leaf

F, B, E = -11.836, 7.016, 11.105
S, N, RETURN = -3.283, 3.610, -4.843
PLACE = dict(name="132 Tenth Avenue", at=[-74.00599356, 40.74469567],
             angle=-29.14656, group="building", view=[-9, .16, 5.6, 21.10, 54, 112], frame=320,
             replace=[[0, 0, 1.6, 1.6]])

IRON = metal("292730")
EDGE = metal("494750")
CLOTH = "24232c"


def hood(m, wall):
    # A shallow barrel with rounded returns at the sidewalk corners.
    def rim(depth):
        r = min(.55, depth)
        ring = [wall.xy(.04, 0), wall.xy(6.85, 0)]
        for side, centre in [(1, 6.85-r), (-1, .04+r)]:
            for i in range(5):
                a = (i if side == 1 else 4-i)*pi/8
                ring.append(wall.xy(centre+side*r*cos(a), depth-r+r*sin(a)))
        return ring

    profile = [(3.53, 1.09), (3.57, 1.09), (4.18, 1.09),
               (4.42, 1.02), (4.64, .81), (4.79, .5), (4.84, .18)]
    for (z, d), (top, end) in zip(profile, profile[1:]):
        m.sides(rim(d), z, rim(end), top, "c6ad8d" if z == 3.53 else CLOTH)
    m.cap(rim(.18), 4.84, CLOTH)
    m.cap(rim(1.09)[::-1], 3.53, IRON)


def shop(m, w):
    w.panel(3.446, 0, 6.89, 4.53, IRON)
    w.panel(.86, .06, .92, 2.42, "15141c", .065)
    for s in (.31, 1.41, 1.83, 4.94, 6.39):
        w.box(s, 0, .15, .22, 3.68, CLOTH, .13)
    w.box(.86, 2.46, 1.17, .23, .16, CLOTH, .13)
    w.box(4.12, .015, 4.48, .32, .105, "a19281", .15)
    for s, width, pane in [(2.4, .88, glass("85777a")), (3.91, 1.93, window("b89977")),
                            (5.67, .95, glass("b49b84"))]:
        w.panel(s, .27, width, 2.56, pane, .09)
        w.panel(s, 3, width, .65, pane, .09)
        if m.detail:
            for edge in (s-width/2, s+width/2):
                w.box(edge, .13, .054, .1, 3.45, IRON, .13)
            if s < 5:
                for z in (1.04, 1.21):
                    w.box(s, z, width, .08, .04, IRON, .16)
    if m.detail:
        for s in (2.76, 3.03, 6.08):
            w.box(s, .96, .032, .055, .52, metal("b39772"), .2)
        for s in (1.64, 5.12):
            x, y = w.xy(s, .45)
            m.box(x, y, 0, .42, .42, .78, IRON)
            m.column(x, y, .78, .034, .61, "594331", 6)
            for z, r, h, end in [(.74,.29,.24,.17),(1.13,.13,.32,.28),(1.45,.28,.29,.06)]:
                m.column(x, y, z, r, h, leaf("556440"), 8, end)
    hood(m, w)


def upper(m, w, front):
    for z in (4.86, 7.35):
        for s in (1.33, 3.446, 5.56):
            tint = room_window("53606b" if z < 7 else "698194", *w.pt(s, z+.90))
            w.panel(s, z, 1.14, 1.72, IRON)
            w.panel(s, z+.08, .98, 1.55, tint, .065)
            w.box(s, z-.055, 1.24, .17, .095, "c6b6a7", .075)
            w.panel(s, z+.78, 1.01, .073, IRON, .102)
            if m.detail:
                for jamb in (s-.54, s+.54):
                    w.box(jamb, z, .068, .103, 1.69, IRON, .073)
                if front:
                    drop = .37 if s < 2 else .22
                    w.panel(s, z+1.63-drop, .98, drop, "615657", .095)
            if front:
                w.box(s, z+1.67, 1.39, .47, .22, CLOTH, .23)
                if m.detail:
                    w.box(s, z+1.65, 1.4, .048, .028, "b6a796", .46)
    if front and m.detail:
        # Cast wall ties, raised boss and five short arms.
        for s, z in ((.29, 5.94), (6.60, 5.94), (.29, 7.85), (6.60, 7.85),
                     (2.37, 6.68), (4.52, 6.68)):
            points = [w.pt(s+r*sin(i*pi/5), z+r*cos(i*pi/5), .055)
                      for i in range(10) for r in [.148 if i%2 == 0 else .061]]
            for p, q in zip(points, points[1:]+points[:1]):
                m.tri(w.pt(s, z, .122), q, p, IRON)


def roof(m):
    for y in (S+.085, N-.085):
        m.box((F+B)/2, y, 10.24, B-F, .17, .19, "bcb4a9")
    m.box(B-.085, .163, 10.24, .17, 6.55, .19, "bcb4a9")
    # Service bank behind the cornice and a small raised rear roof light.
    m.box(-7.24, .1, 10.24, 2.28, 4.6, .14, "867e76")
    for y in (-1.26, .09, 1.44):
        m.box(-7.28, y, 10.38, 1.51, 1.08, .71, metal("aca799"))
        m.column(-7.1, y, 11.09, .407, .07, EDGE, 12)
        if m.detail:
            m.column(-7.1, y, 11.16, .115, .04, metal("aaa795"), 8)
            for i in range(-2, 3):
                m.box(-7.1+i*.125, y, 11.16, .038, .62, .025, "827e77")
    m.box(-5.36, -.84, 10.24, 2.45, .55, .36, metal("918e83"))
    m.box(1.2, 1.35, 10.24, 1.64, 1.18, .22, EDGE)
    m.box(1.2, 1.35, 10.46, 1.48, 1.02, .09, glass("809398"))
    m.box(4.79, -1.53, 10.24, 2.65, 2.51, 1.65, brick("938071"))
    m.box(4.79, -1.53, 11.89, 2.83, 2.69, .14, "797572")
    if m.detail:
        m.box(3.44, -1.53, 10.24, .07, .9, 1.44, EDGE)
        for x in (.84, 1.56):
            m.box(x, 1.35, 10.55, .053, 1.03, .042, EDGE)


def build(m):
    shell = [(F,S), (B,S), (B,RETURN), (E,RETURN), (E,N), (F,N)]
    m.prism(shell, 0, 4.1, brick("a17966"), cap=False)
    m.cap([(B,RETURN), (E,RETURN), (E,N), (B,N)], 4.1, "928c83")
    m.prism([(F,S), (B,S), (B,N), (F,N)], 4.1, 10.24,
            brick("a87c69"), cap="d1c9b9")
    front = m.wall((F,N), (F,S))
    front.panel(3.446, 4.53, 6.892, 5.71, brick("f0e5d9"), .015)
    shop(m, front)
    upper(m, front, True)
    upper(m, m.wall((B,S), (B,N)), False)
    for z, width, depth, h, finish in [(9.49,6.32,.095,.31,IRON),(9.8,6.88,.24,.13,EDGE),
                                       (9.93,6.89,.36,.26,IRON),(10.19,6.89,.48,.11,EDGE),
                                       (10.3,6.89,.52,.085,IRON)]:
        front.box(3.446, z, width, depth, h, finish, depth/2)
    roof(m)
