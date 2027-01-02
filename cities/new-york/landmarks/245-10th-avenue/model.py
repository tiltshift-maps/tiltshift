"""245 Tenth. Block coordinates run east across the High Line and north up Tenth."""
from art import glass, metal, room_window

PLACE = dict(name="245 Tenth Avenue", at=[-74.00384442, 40.74875606],
             angle=-29, group="building", view=[3, 5, 22, 19.35, 58, -74],
             replace=[[0, 0, 1, 1]],
             buildingCut=[[(-4.75, 12.72), (17.804, 12.72),
                           (17.809, 13.509), (-4.758, 13.515)]])

# Start at the gallery roof and walk counterclockwise around both wings.
A, B = (-12.119, -9.89), (-3.795, -9.89)
C, D = (-3.82, 1.585), (17.788, 1.574)
E, F = (17.809, 13.509), (-4.758, 13.515)
G, H = (-4.749, 4.223), (-12.135, 4.214)
J, K = (-12.108, -22.396), (-3.767, -22.483)
RING = [A, B, C, D, E, F, G, H]
INK = metal("27343e")
EDGE = metal("e1e6ea")
SKIN = [metal(c) for c in ("bbc6cf", "ced5db", "adbcca", "dce1e5")]
PANES = ("446177", "668798", "344c61", "87a5af", "506f85")

# From lowest to highest apartment floor. A solid cell can interrupt
# either the sill or the head of a run of glass.
AVENUE = ["gSggggggg", "gSggggSgg", "ggggggggg", "gSggggggg", "gSggggSgg",
          "gSggSgSgg", "ggggggggg", "SgggggSgg", "gggSSgggg", "ggggggggg"]
END = ["ggggSS", "SSggSS", "SggSSS", "gggSSS", "ggSSSS",
       "SgggSS", "ggSSSS", "SggSSS", "gSggSS", "gSggSS"]


def build(m):
    # The one-storey gallery extends to 24th Street.
    m.prism([J, K, B, A], 0, 6.6, INK, cap="717b80")
    m.prism(RING, 0, 5.65, INK, cap=False)
    for a, b, openings in [(D, E, [(2, 2.55, 2), (8.48, 5.6, 4)]),
                           (J, K, [(4.1, 6.8, 4)])]:
        wall = m.wall(a, b)
        for s, width, n in openings:
            for i in range(n):
                x = s + width*((i+.5)/n-.5)
                wall.panel(x, .15, width/n-.075, 4.55, glass("48606c"), .045)
                if m.detail:
                    wall.panel(x, 2.95, width/n-.075, .075, EDGE, .08)
                    if i == 0:
                        wall.box(x+.42, .9, .055, .15, 1.1, EDGE, .10)
            for i in range(n+1):
                wall.box(s+width*(i/n-.5), .08, .065, .14, 4.7, EDGE, .055)
            wall.box(s, 4.8, width+.14, .22, .13, EDGE, .08)
        if m.detail:
            for i in range(11):
                wall.panel((3.6 if a == D else .1)+i*.16, .1, .045, 5.28, metal("42515a"))
    m.wall(D, E).box(2.04, 4.85, 3.0, 1.55, .32, SKIN[1], .72)

    # A shallow lean towards the park, kept clear of the viaduct and
    # tapered back into the surveyed street wall at the gallery.
    def corner(i, k):
        x, y = RING[i % 8]
        t = min(1, k/3)
        return x - (.78*t if i % 8 in (0, 7) else 0), y

    for side, count in enumerate([6, 8, 15, 9, 16, 7, 5, 10]):
        height = (38.6, 38.6, 39.3, 39.3, 39.3, 38.6, 38.6, 38.6)[side]
        for k in range(10):
            z = 5.65 + (height-5.65)*k/10
            h = (height-5.65)/10
            low = m.wall(corner(side, k), corner(side+1, k))
            high = m.wall(corner(side, k+1), corner(side+1, k+1))

            def point(u, v, offset=0):
                x, y = low.xy(u*low.length/count, offset)
                X, Y = high.xy(u*high.length/count, offset)
                return x+(X-x)*v, y+(Y-y)*v, z+h*v

            def panel(l, r, b, t, color, depth=0):
                m.quad(point(l, b, depth), point(r, b, depth),
                       point(r, t, depth), point(l, t, depth), color)

            # Continuous dark gasket bed. Party faces have only metal
            # except for the high punched lights above the inner court.
            party = side in (1, 2, 4)
            joint = metal("94a4b0") if party else INK
            if party and not m.detail and (side != 2 or k < 8):
                panel(0, count, 0, 1, SKIN[0])
                continue
            panel(0, count, 0, 1, joint if m.detail else SKIN[0],
                  -.06 if party else 0)
            for i in range(count):
                seed = 13*i + 23*k + 7*side
                if side == 3:
                    glazed = AVENUE[k][i] == "g"
                elif side == 0:
                    glazed = END[k][i] == "g"
                elif side == 2:
                    glazed = (k == 9 and i in (12, 13, 14)) or (k == 8 and i == 8)
                elif side in (1, 4):
                    glazed = False
                else:
                    glazed = (seed + i*k) % 11 < (7 if side != 6 else 5)
                if glazed:
                    bottom = .22 if seed % 4 == 0 else .02
                    top = .74 if seed % 3 == 0 else .975
                    paint = room_window(PANES[(seed//3) % 5], *point(i+.5, .5))
                    panel(i+.024, i+.976, bottom, top, paint, -.012 if party else .048)
                    if m.detail and seed % 3 != 1:
                        panel(i+.024, i+.976, top-.21, top-.185, INK, 0 if party else .087)
                    if not m.detail:
                        continue
                    if bottom > .1:
                        panel(i+.015, i+.985, .008, bottom-.012, SKIN[seed%4], 0 if party else .07)
                    if top < .9:
                        panel(i+.015, i+.985, top+.01, .992, SKIN[(seed+1)%4], 0 if party else .07)
                elif m.detail:
                    for j in range(4):
                        shade = (seed//4 + j//2 + k) % 4
                        panel(i+.013, i+.987, j/4+.007, (j+1)/4-.007,
                              SKIN[shade%2 if party else shade], 0 if party else .055)
                    if (side, i) in ((0, 5), (3, 4)) and k%3 != 0:
                        panel(i+.4, i+.6, .825, .91, INK, .10)

    # Join the split roof at the edges of the two mechanical risers.
    west = [corner(0, 10), B, C, (2.97, 1.582), (2.97, 7.6),
            (-2.52, 7.6), (-2.52, 13.514), F, G, corner(7, 10)]
    east = [(7.04, 1.58), D, E, (7.04, 13.512)]
    m.cap(west, 38.6, "878e90")
    m.cap(east, 39.3, "b9afa0")
    for a, b in [(C, (2.97, 1.582)), ((-2.52, 13.514), F)]:
        m.wall(a, b).box(m.wall(a, b).length/2, 38.6, m.wall(a, b).length, .14, .7, SKIN[0], -.1)
    # Service tower and U-shaped high screen with a recessed fan deck.
    m.box(5.005, 4.59, 38.6, 4.07, 6.02, 6.5, metal("43474d"),
          top="343940", bottom=False)
    screen = [(-2.52, 7.6), (7.04, 7.6), (7.04, 13.513), (6.41, 13.513),
              (6.41, 8.22), (-1.88, 8.22), (-1.88, 13.513), (-2.52, 13.513)]
    m.prism(screen, 38.6, 47.9, INK, cap=SKIN[1])
    m.box(2.265, 10.866, 38.6, 8.29, 5.292, 5.2, metal("535962"), bottom=False)
    for x in (-.52, 1.9, 4.32):
        m.box(x, 10.75, 43.8, 2.17, 3.8, 1.46, SKIN[0], bottom=False)
        for y in (9.9, 11.6):
            m.column(x, y, 45.26, .69, .17, INK, 10)
            if m.detail:
                m.column(x, y, 45.43, .23, .08, SKIN[1], 8)
    if m.detail:
        for i in range(14):
            m.box(2.24, 7.56, 45.24+i*.18, 8.48, .14, .075, metal("77838b"))
        for i in range(8):
            m.box(5, 1.53, 42.7+i*.26, 3.32, .13, .11, metal("687079"))

    # Two private roof terraces with trellises and supported perimeter rails.
    for x, y, z, w, d in [(-8.35, -2.9, 38.6, 8.45, 13.5), (12.35, 7.54, 39.3, 10.18, 11.26)]:
        for sign in (-1, 1):
            m.box(x, y+sign*d/2, z, w, .15, .34, EDGE, bottom=False)
            m.box(x+sign*w/2, y, z, .15, d-.15, .34, EDGE, bottom=False)
            m.box(x, y+sign*d/2, z+1, w, .09, .095, INK)
            m.box(x+sign*w/2, y, z+1, .09, d-.09, .095, INK)
            for j in range(5):
                m.box(x+w*(j/4-.5), y+sign*d/2, z+.34, .09, .09, .66, INK)
                if j:
                    m.box(x+sign*w/2, y+d*(j/5-.5), z+.34, .09, .09, .66, INK)
        for dx in (-1.45, 1.45):
            for dy in (-2.22, 2.22):
                m.box(x+dx, y+dy, z, .13, .13, 2.4, INK, bottom=False)
            m.box(x+dx, y, z+2.4, .15, 4.8, .16, INK)
        n = 14 if m.detail else 5
        for j in range(n):
            m.box(x, y+4.55*(j/(n-1)-.5), z+2.56, 3.36, .2 if m.detail else .62,
                  .12, metal("a69178"))
