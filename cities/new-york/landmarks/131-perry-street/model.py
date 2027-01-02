"""Perry Street lofts. Local axes follow the party walls and rear parapet."""
from art import brick, glass, metal, room_window

W, E, C = -6.96, 8.717, 3.868
A, B = (W, -13.391), (E, -13.314)
RING = [A, B, (E, -5.535), (C, -5.535), (C, 6.53),
        (E, 6.53), (E, 13.485), (W, 13.485)]

PLACE = dict(name="131 Perry Street", at=[-74.00762214, 40.7351144],
             angle=10.829, group="building", view=[0, -11, 13, 20.52, 36, -10], frame=340,
             replace=[[0, 0, 3, 3]])

terra = brick("b46c52")
side = brick("a16b56")
shadow = "503931"
iron = metal("344040")
copper = metal("547569")
sand = "daa57b"
roof = "d9d5c8"


def build(m):
    front = m.wall(A, B)
    m.prism(RING, 0, 26.2, side, roof)
    front.panel(7.838, 0, 15.676, 26.2, terra, .025)

    # Segmental openings with a separate brick archivolt.
    def arch(x, z, w, h, rise, color, out, border=0):
        n = 12 if m.detail else 6
        spring = z+h-rise
        front.panel(x, z, w, h-rise, color, out)
        for j in range(n):
            def point(k, extra=0):
                t = 2*k/n-1
                return front.pt(x+t*(w/2+extra), spring+(rise+extra)*(1-t*t),
                                out if not extra else out+.005)
            a, b = point(j), point(j+1)
            m.tri(front.pt(x, spring, out), b, a, color)
            if border:
                m.quad(a, b, point(j+1, border), point(j, border),
                       "99533e" if j % 2 else "a65c43")

    def opening(x, z, w, h, rise=.19, divisions=2, door=False):
        tone = room_window("57707a", *front.pt(x, z))
        arch(x, z, w+.21, h+.1, rise+.05, shadow, .07, .21)
        arch(x, z+.08, w, h-.08, rise, tone, .11)
        if not door:
            front.box(x, z-.11, w+.35, .32, .14, "b69a7b", .12)
        trim = metal("99663b") if door else iron
        for i in range(1, divisions):
            front.panel(x+w*(i/divisions-.5), z+.08, .083 if door else .055,
                        h-.08-rise*.5, trim, .15)
        for fraction in ([.64] if door else [.51]):
            front.panel(x, z+h*fraction, w, .12 if door else .065, trim, .18)
        if m.detail:
            for sign in [-1, 1]:
                front.box(x+sign*(w/2-.03), z+.06, .07, .22, h-rise-.06, trim, .09)
            for f in (.24, .78):
                front.panel(x, z+h*f, w-.16, .04, trim, .17)

    # Three carriage openings and the projecting verdigris lintel.
    for x, w in [(2.55, 3.03), (7.84, 3.52), (13.13, 3.03)]:
        door = x == 2.55
        opening(x, .04 if door else .68, w, 4.23 if door else 3.59, .49,
                4 if door else 6, door)
        if door:
            front.box(x, .02, 3.36, .58, .13, "958676", .25)
            front.panel(x, .15, 2.88, .39, metal("795339"), .21)
            for dx in (-.64, .64):
                front.box(x+dx, .54, .105, .22, 2.21, "bc8d54", .15)
        elif m.detail:
            for i in range(13):
                front.panel(x+(i-6)*w/14, .76, .038, 3.02, iron, .23)
    front.box(7.84, 5.04, 15.66, .56, .45, copper, .25)
    front.box(7.84, 5.49, 15.66, .69, .09, "8a9c80", .3)
    for x in (.46, 5, 10.68, 15.2):
        front.box(x, 4.39, .36, .46, .65, copper, .22)
        front.box(x, 4.84, .6, .62, .2, "87927a", .29)

    # The middle triplet repeats, flanked by narrow stair lights.
    for i in range(5):
        z = 5.85+3.99*i
        for x in (5.45, 7.84, 10.23):
            opening(x, z, 1.53, 2.85 if i < 4 else 2.52)
        for x in (2.28, 13.4):
            if i == 4 and x < 3:
                continue
            opening(x, z, 1.53 if i == 0 else .76, 2.82 if i < 4 else 2.38,
                    .18, 2 if i == 0 else 1)
    opening(2.28, 21.79, .76, 4.44, .37, 1)
    arch(2.28, 20.99, 2.87, 6.05, .72, brick("854633"), .052, .22)
    front.panel(2.28, 21, 2.32, 5.23, terra, .061)
    for x, width, z in [(2.28, 3.02, 20.83), (13.4, 2.95, 20.83),
                        (7.84, 7.12, 25.05)]:
        front.box(x, z, width, .39, .16, sand, .17)
        count = 13 if width > 4 else 6
        for j in range(count):
            s = x+width*((j+.5)/count-.5)
            front.box(s, z-.34, .22, .28, .34, "93503d", .14)
            if m.detail:
                front.box(s, z-.16, .32, .38, .16, "c78056", .18)
    front.box(9.87, 26, 11.54, .44, .2, "864937", .16)
    if m.detail:
        for j in range(28):
            front.box(4.38+.405*j, 25.79, .18, .25, .21, "cc875e", .12)

    # Solid curved west gable, capped on both sides.
    for j in range(12):
        def crest(k, d, offset=0):
            t = k/6-1
            return front.pt(2.28+1.82*t, 28.2-1.01*t*t+offset, d)
        for d in (.04, -.48):
            p, q = crest(j, d), crest(j+1, d)
            face = [(p[0], p[1], 26.2), (q[0], q[1], 26.2), q, p]
            m.quad(*(face if d > 0 else reversed(face)), terra)
        m.quad(crest(j, .04), crest(j+1, .04), crest(j+1, -.48), crest(j, -.48), sand)
        m.quad(crest(j, .09, -.2), crest(j+1, .09, -.2),
               crest(j+1, .04), crest(j, .04), "753f31")
        if j in (0, 11):
            k = 0 if j == 0 else 12
            p, q = crest(k, .04), crest(k, -.48)
            face = [p, q, (*q[:2], 26.2), (*p[:2], 26.2)]
            m.quad(*(face if not k else reversed(face)), terra)

    def row(a, b, n, z, height, width):
        wall = m.wall(a, b)
        for i in range(n):
            s = wall.length*(i+.5)/n
            wall.panel(s, z, width+.2, height+.16, iron, .05)
            wall.panel(s, z+.08, width, height, room_window("536977", *wall.pt(s, z)), .09)
            wall.panel(s, z+.08, .08, height, iron, .13)
            if m.detail:
                wall.panel(s, z+height*.57, width, .07, iron, .16)
                wall.box(s, z-.1, width+.4, .27, .12, "baa184", .1)

    for i in range(6):
        z = 1.19+4.09*i
        row(RING[6], RING[7], 6, z, 2.55, 1.58)
        row(RING[3], RING[4], 4, z, 2.57, 1.75)
        row(RING[2], RING[3], 2, z, 2.52, 1.32)
        row(RING[4], RING[5], 2, z, 2.52, 1.32)

    # Setback penthouse, front lift overrun and rear stair.
    def tier(x, y, u, v, top, paint):
        m.prism([(x,y), (u,y), (u,v), (x,v)], 26.2, top, paint, roof)
    tier(W, -8.15, C, 6.53, 31.8, brick("ae7761"))
    tier(W, -10.71, -2.58, -8.15, 34.7, brick("a65e49"))
    tier(W, 6.53, -4.29, 13.485, 28.9, "917469")
    row((-2.58,-8.15), (C,-8.15), 3, 27, 3.54, 1.7)
    row((C,-8.15), (C,6.53), 5, 27, 3.54, 2.23)
    row((C,6.53), (-4.29,6.53), 3, 27, 3.54, 2.04)
    for x,y,w,d in [(-5.38,4.41,1.44,1.7), (.27,2.74,2.68,2.65),
                    (-4.94,-3.85,2.42,2.16), (.47,-5.44,3.65,2.45)]:
        m.box(x,y,31.8,w,d,.32,metal("817873"),bottom=False)
        m.box(x,y,32.12,w-.22,d-.22,.14,glass("485560"),bottom=False)
        if m.detail:
            for i in (-1,0,1):
                m.box(x+i*w/4,y,32.26,.055,d-.22,.06,"aaa79c",bottom=False)
    for x,y in [(-2,1),(-2.45,1.6),(1.8,5.3)]:
        m.column(x,y,31.8,.18,.79,iron,8)
    for x,y,w,d in [(1.35,-13.03,14.4,.22),(8.52,-9.26,.22,7.28),
                    (2.12,13.32,13.05,.24),(8.52,9.85,.22,6.5)]:
        m.box(x,y,26.2,w,d,.77,side,bottom=False)
