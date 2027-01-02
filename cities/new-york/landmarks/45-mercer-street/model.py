"""Mercer runs along local X, with increasing house numbers to the right."""
from art import brick, glass, metal, room_window

PLACE = dict(name="45 Mercer Street", at=[-74.00141183, 40.72168576],
             angle=57.2033, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -14.9, 10.6, 20.54, 40, -48], frame=345)

buff = brick("dfbd86")
side = brick("a8755f")
cream = "ebd29e"
sash = metal("534238")
slate = metal("333639")
roof = "b7afa4"
front = -15.12
right = 3.714


def build(m):
    # The low deck wraps around the inset SW wall and returns across the rear.
    south = [(-3.694, front), (-3.737, -.092), (-3.72, 12.113), (-3.715, 15.12)]
    lower = [south[0], (right, front), (right, 15.12), *south[:0:-1]]
    upper = [(-3.695, -14.92), (right, -14.92), (right, 12.54),
             (-2.55, 12.54), (-2.55, -1.82), (-3.732, -1.82)]
    m.prism(lower, 0, 8.3, side, cap=roof)
    m.prism(upper, 8.3, 18.15, side, cap=roof)

    def face(x, z, w, h, tint, out, back):
        assert w > 0 and h > 0 and out > back
        m.box(x, front-(out+back)/2, z, w, out-back, h, tint)

    # Shallow brick reveals around the paired picture windows and narrow sash.
    def field(z, h, spans, back):
        start = -3.694
        for x, w in spans:
            edge = x-w/2
            face((start+edge)/2, z, edge-start, h, buff, .015, back)
            start = x+w/2
        face((start+right)/2, z, right-start, h, buff, .015, back)

    def pane(x, z, w, h, back, color, large=False):
        pane_out = back+.027
        face(x, z, w, h, room_window(color, x, front, z), pane_out, back)
        if large:
            for sign in (-1, 1):
                face(x+sign*1.075, z, .125, h, cream, back+.155, pane_out)
        if m.detail:
            for sign in (-1, 1):
                face(x+sign*(w/2-.038), z, .076, h, sash, back+.085, pane_out)
            for level in (0, h-.075):
                face(x, z+level, w-.152, .075, sash, back+.085, pane_out)
            if large:
                for offset in (-.35, .35):
                    face(x+offset, z+.075, .036, h-.15, sash, back+.06, pane_out)
                for level in (.18, .84):
                    face(x, z+h*level, 2.03, .039, sash, back+.078, back+.045)
            else:
                face(x, z+h*.49, w-.152, .065, sash, back+.084, pane_out)

    openings = [(-2.54, .87), (0, 3.19), (2.54, .87)]
    base = 4.76
    for i, (z, h) in enumerate([(5.06, 2.67), (8.73, 2.24),
                                 (12.02, 2.22), (15.24, 2.05)]):
        back = -.2 if i else 0
        if i == 1:
            field(base, 8.3-base, [], 0)
            base = 8.3
        field(base, z-base, [], back)
        field(z, h, openings, back)
        for j, (x, w) in enumerate(openings):
            pane(x, z, w, h, back, ("425461", "52666c", "384752")[(i+j)%3], j == 1)
        face(0, z-.125, 7.39, .125, "bc925c", .095, .015)
        if m.detail:
            face(0, z-.054, 7.4, .054, cream, .131, .095)
            for n in range(25):
                face((n-12)*.29, z-.267, .135, .13, "d2ad75", .035, .015)
        base = z+h
    field(base, 18.15-base, [], -.2)
    # Stepped brick crest with central shallow gable and raised end blocks.
    face(0, 18.15, 7.39, 1.07, buff, .015, -.33)
    face(0, 17.96, 7.39, .14, cream, .105, .015)
    face(0, 19.22, 7.39, .08, "91755a", .06, -.355)
    for s in (-1, 1):
        face(3.46*s, 19.30, .47, .49, buff, .018, -.32)
        face(3.46*s, 19.79, .49, .08, cream, .06, -.36)
    face(0, 19.30, 4.26, .47, buff, .02, -.32)
    for y, sign in ((front-.02, 1), (front+.32, -1)):
        m.tri((-2.13*sign, y, 19.77), (2.13*sign, y, 19.77), (0, y, 20.1), buff)
    for s in (-1, 1):
        a, b = sorted([(0, 20.1), (s*2.13, 19.77)])
        m.quad((a[0], front-.02, a[1]), (b[0], front-.02, b[1]),
               (b[0], front+.32, b[1]), (a[0], front+.32, a[1]), cream)

    # Side entry, two tall shop openings, recessed decorative brick panels.
    shop = [(-2.56, 1.04), (-.62, 1.65), (1.31, 1.31)]
    field(0, 3.55, shop, 0)
    field(3.55, 1.21, [], 0)
    for x, w in shop:
        face(x, 0, w, 3.55, slate, .044, 0)
        face(x, .45, w-.21, 2.92, room_window("374849", x, front, .45), .071, .044)
        face(x, 2.52, w-.21, .11, sash, .11, .071)
        if m.detail:
            face(x, .48, .062, 2.04, sash, .105, .071)
            face(x, .07, w-.18, .29, "584539", .075, .044)
            face(x+.14, .93, .05, .4, cream, .16, .071)
    for x in (-2.56, 2.77):
        for offset in (-.53, .53):
            face(x+offset, 2.72, .072, .98, cream, .064, .015)
        face(x, 3.70, 1.132, .075, cream, .064, .015)
    face(0, 3.94, 6.26, .62, slate, .107, .015)
    face(-1.74, 3.61, .06, .065, slate, .95, .015)
    face(-1.74, 2.99, .088, .62, slate, .91, .18)

    # The light court faces the lower red brick neighbor.
    for wall, bays in [(m.wall(upper[2], upper[3]), [1.12, 3.12, 5.12]),
                       (m.wall(upper[3], upper[4]), [2, 5.25, 9, 12.35])]:
        for z in (9.05, 12.33, 15.52):
            for u in bays:
                wall.panel(u, z, 1.04, 1.91, room_window("46535a", *wall.pt(u, z)))
                if m.detail:
                    wall.box(u, z-.09, 1.26, .2, .09, "d2b393")
                    wall.panel(u, z+.89, 1.04, .079, sash, .052)

    # Low parapets, access bulkhead, rooflights and service plant.
    m.box(3.565, -.99, 18.15, .23, 26.95, .37, side)
    m.box(-2.41, 5.42, 18.15, .23, 14.16, .4, side)
    m.box(.61, 12.4, 18.15, 5.79, .21, .4, side)
    m.box(-3.52, -8.42, 18.15, .24, 12.72, .41, side)
    m.box(.84, -8.05, 18.15, 3.68, 4.1, 1.65, "988a7d")
    m.box(.84, -8.05, 19.8, 3.88, 4.3, .13, "786f69")
    for x, y, z, w, d in [(.54, -12.35, 18.15, 3.3, 1.85),
                           (-.2, -3.45, 18.15, 3.6, 3.52),
                           (.6, 13.84, 8.3, 3.4, 1.6)]:
        m.box(x, y, z, w, d, .36, "ede5d7")
        m.box(x, y, z+.36, w-.23, d-.23, .09, glass("839697"))
        if m.detail:
            for n in (-1, 0, 1):
                m.box(x+n*w/4, y, z+.45, .07, d-.15, .055, cream)
    for y in (2.3, 4.12, 10.6):
        m.box(1.9, y, 18.15, 1.35, 1.45, .78, "978d83")
        if m.detail:
            m.column(1.9, y, 18.93, .48, .09, slate, 10)
            for n in range(4):
                m.box(1.9, y-.732, 18.32+n*.13, 1.13, .06, .05, slate)
