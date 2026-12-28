"""Lowell Building at the acute corner of Broadway and West 26th."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Lowell Building", at=[-73.98871142, 40.74393843],
             group="building", angle=0, replace=[[0, 0, 4, 4]],
             view=[-6, -2, 38, 18.93, 44, 112])

# Outer boundary and the three raised roofs of the CityGML survey.
nw, corner, se = (-9.20, 19.30), (-13.70, -13.14), (.30, -20.89)
step, court, elbow = (1.61, -18.45), (7.67, -7.51), (9.05, -5.01)
toe, east, ne = (5.61, -3.14), (14.23, -7.89), (20.23, 2.99)
joint, back, end = (11.61, 7.74), (4.86, 11.49), (-2.45, 15.55)
plan = [nw, corner, se, step, court, elbow, toe, east, ne, joint, back, end]
south = [(-3.14, -15.82), step, court, (2.92, -4.95)]
north = [end, (-4.95, 10.99), (2.36, 6.93), (3.17, 8.43),
         (9.92, 4.61), joint, back]
rear = [toe, east, ne, joint]
ivory = ashlar("eee7d9")
porcelain = "fff4df"
reveal = "afa696"
frame = metal("413e39")
plinth = ashlar("90877d")
roof = "d2cbbc"


def street(m, w, broadway):
    length = w.length
    def course(z, h, depth, color):
        w.box(length/2, z, length, depth+.04, h, color, depth/2)

    # A heavy three-storey order with wide showrooms between narrow end bays.
    course(0, 1.45, .12, plinth)
    spans = [6, 7, 7, 7, 6] if broadway else [4.8, 6.4, 4.8]
    x = 0
    for i, span in enumerate(spans):
        size = span*length/sum(spans)
        s = x+size/2
        outer = i in (0, len(spans)-1)
        width = size*(.55 if outer else .8)
        lobby = broadway and i == 0
        freight = not broadway and i == 2
        w.panel(s, .04, width, 5.68, frame, .17)
        w.panel(s, .33, width-.3, 4.48, glass("34474a"), .21)
        w.panel(s, 4.88, width-.24, .68, metal("52605e"), .21)
        if lobby:
            w.box(s, 3.25, width+.12, .51, 3.26, metal("484641"), .34)
        if freight:
            w.panel(s, .04, width-.23, 4.1, metal("665d52"), .24)
        if m.detail:
            for j in range(1, 4):
                w.panel(s+width*(j/4-.5), .14, .095, 4.68, frame, .26)
            w.panel(s, 3.12, width, .14, frame, .28)
            if lobby or freight:
                for j in range(12):
                    w.panel(s, (3.4 if lobby else .28)+j*.245, width-.2,
                            .055, "948b7e", .62 if lobby else .29)
            if lobby:
                for dx in (-.19, .19):
                    w.box(s+dx, .95, .06, .12, .93, metal("c89e60"), .32)
        for z in (6.42, 10.33):
            pane(m, w, s, z, width, 2.99, 3)
        x += size
        if i+1 < len(spans):
            width = 1.53 if i in (0, len(spans)-2) else .84
            w.box(x, 0, width, .42, 1.46, plinth, .12)
            w.box(x, 1.46, width, .43, 11.92, ivory, .12)
            w.box(x, 13.38, width+.36, .64, .46, porcelain, .2)
            if m.detail:
                w.panel(x, 2, width*.65, 10.98, "ded6c8", .36)
                w.box(x, 12.93, width*.79, .21, .26, porcelain, .36)
    course(13.82, .53, .39, ivory)
    course(14.35, .19, .66, porcelain)
    course(14.54, .12, .37, reveal)

    # Seven lights on Broadway, four on the short return. Side lights are triplets.
    n = 7 if broadway else 4
    widths = [6.4, 4, 4, 4, 4, 4, 6.4] if broadway else [4.6, 3.4, 3.4, 4.6]
    x = 0
    for i, span in enumerate(widths):
        size = span*length/sum(widths)
        s = x+size/2
        outer = i in (0, n-1)
        width = size*(.59 if outer else .73)
        for floor in range(13):
            z = 14.98+3.57*floor
            pane(m, w, s, z, width, 2.49, 3 if outer else 1)
            if m.detail and floor < 12:
                w.panel(s, z+2.69, width, .61, "c9bfaf", .077)
                w.panel(s, z+2.77, width-.17, .45, "ebe2d3", .1)
                # Lozenge relief on the recessed spandrel.
                w.model.quad(w.pt(s-.24,z+2.99,.13), w.pt(s,z+2.81,.13),
                             w.pt(s+.24,z+2.99,.13), w.pt(s,z+3.17,.13), reveal)
        x += size
        if i < n-1:
            thick = i in (0, n-2)
            p = (1.66 if broadway else 1.06) if thick else .74
            w.box(x, 14.66, p, .39, 39.06, ivory, .155)
            w.box(x, 53.72, p+.31, .54, .44, porcelain, .21)
            w.box(x, 54.16, p*.83, .48, 6.48, porcelain, .21)
            w.box(x, 60.64, p+.39, .69, .38, porcelain, .24)
            if m.detail:
                for sign in (-1, 1):
                    w.panel(x+sign*p*.32, 54.33, .083, 6.17, reveal, .47)
                    w.panel(x+sign*p*.43, 14.8, .083, 38.78, porcelain, .38)
    course(53.78, .28, .29, porcelain)
    course(60.99, .23, .42, reveal)
    course(61.22, .55, .56, ivory)
    course(61.77, .29, .87, porcelain)
    course(62.06, 1.29, .23, ivory)
    course(63.35, .16, .36, porcelain)
    if m.detail:
        for z, pitch, depth in ((14.07, .43, .47), (61.34, .72, .67)):
            count = round(length/pitch)
            for i in range(count):
                w.box((i+.5)*length/count, z, pitch*.47, .18, .27, porcelain, depth)


def pane(m, w, s, z, width, height, lights):
    tint = room_window("51616a", *w.pt(s, z))
    w.panel(s, z, width, height, tint, .07)
    if m.detail:
        w.panel(s, z-.09, width+.21, height+.18, frame, .039)
        w.panel(s, z+height*.61, width, .105, frame, .11)
        if lights == 3:
            for sign in (-1, 1):
                w.panel(s+sign*width*.24, z, .103, height, frame, .11)
        w.box(s, z-.16, width+.34, .25, .14, porcelain, .1)


def build(m):
    m.cap(plan, 62.6, roof)
    for w in m.walls(plan)[2:]:
        w.panel(w.length/2, 0, w.length, 62.6, brick("bda98f"), 0)
    for a, b in ((nw, corner), (corner, se)):
        w = m.wall(a, b)
        w.panel(w.length/2, 0, w.length, 62.6, ivory, 0)
        street(m, w, a == nw)
    # Carry the projecting mouldings around the street corner.
    west, short = m.wall(nw, corner), m.wall(corner, se)
    for z, h, depth, color in (
            (0, 1.45, .14, plinth), (13.82, .53, .41, ivory),
            (14.35, .19, .68, porcelain), (14.54, .12, .39, reveal),
            (53.78, .28, .31, porcelain), (60.99, .23, .44, reveal),
            (61.22, .55, .58, ivory), (61.77, .29, .89, porcelain),
            (62.06, 1.29, .25, ivory), (63.35, .16, .38, porcelain)):
        m.prism([corner, west.xy(west.length, depth), short.xy(0, depth)], z, z+h, color)
    for a, b, count in ((east, ne, 5), (toe, east, 4), (court, elbow, 1)):
        w = m.wall(a, b)
        for floor in range(13):
            z = 15.08+floor*3.57
            for i in range(count):
                s = (i+.5)*w.length/count
                w.panel(s, z, 1.26, 2.18, room_window("48565c", *w.pt(s,z)), .06)
                if m.detail:
                    w.panel(s, z-.15, 1.56, .16, "dac9b3", .09)
                    w.panel(s, z+1.17, 1.26, .1, frame, .1)
    for ring, z in ((south, 66.6), (north, 67.6), (rear, 69.7)):
        m.prism(ring, 62.6, z, brick("b09c86"), cap="c6bfb2")
        for w in m.walls(ring):
            w.box(w.length/2, z, w.length, .21, .28, "e4dac6", -.105)
            if m.detail and w.length > 4:
                w.panel(w.length/2, z-2.24, 2.37, 1.57, metal("585755"), .07)
                for j in range(5):
                    w.panel(w.length/2, z-2.1+j*.29, 2.37, .065, "969285", .1)
    # Raised ventilators and a long rooflight on the lower mechanical rooms.
    for ring, z, s, width in ((south,66.6,2.7,2.3), (north,67.6,3.9,5.8),
                              (rear,69.7,3.3,2.1)):
        w = m.wall(ring[0], ring[1]) if ring != north else m.wall(north[1], north[2])
        w.box(s, z, width, 1.93, .62, metal("867f73"), -2.3)
        w.box(s, z+.62, width-.17, 1.75, .20 if m.detail else .23, glass("566269"), -2.3)
        if m.detail:
            for i in (-1, 0, 1):
                w.box(s+i*width*.28, z+.62, .08, 1.76, .23, "ddd7ca", -2.3)
    if m.detail:
        for i in range(3):
            m.column(-2+i*1.55, 1, 62.6, .21, .64, metal("87837a"), 8)
