"""Broadway shops, lofts and glass-roofed fifth floor."""
from art import brick, glass, metal, room_window

NW = (-11.4009, 15.417)
SW = (-14.4863, -5.2982)
NE = (20.8312, -2.3751)
# Follow the short return of the Gilsey House trim at the street.
PLAN = [NW, SW, (-14.19, -5.462), (-13.86, -5.53), (-13.87, -5.62),
        (-13.54, -5.67), (-13.56, -5.81), (-12.45, -6.42),
        (-11.72, -6.52), (-11.76, -6.8), (-5.68, -10.15),
        (12.07, -7.90), (18.2073, -7.1275), NE, (7.4815, 4.994)]
PLACE = dict(name="1204–1210 Broadway", at=[-73.98824974, 40.746297],
             angle=0, group="building", view=[-8, 4, 11, 20.15, 43, 112], frame=320,
             replace=[[0, 0, 3, 3]],
             buildingCut=[[(7.61, 4.07), (20.46, -3.045), NE, (7.971, 4.723)]])

iron = metal("30333a")
stone = "efe7d9"
shade = "a99d8e"
cream = "ded7cb"


def build(m):
    m.prism(PLAN, 0, 16.99, brick("a18370"), "827d76")
    w = m.wall(NW, SW)
    w.panel(w.length/2, 0, w.length, 16.99, cream, .025)
    for z, h, depth in [(4.77, .16, .24), (12.31, .1, .19),
                        (12.69, .13, .22), (16.88, .25, .29)]:
        w.box(10.47, z, 20.93, depth, h, stone, depth/2-.01)
    for s in (4.07, 12.88, 18.15):
        w.box(s, 8.91, 1.49, .13, 7.96, "e8e1d6")
        for z in (8.72, 12.26, 12.72):
            w.box(s, z, 1.58, .29, .15, stone, .11)
        if m.detail:
            for k in range(5):
                w.box(s-.56+k*.28, 8.54, .16, .2, .18, shade, .08)

    def opening(s, z, width, h, divisions):
        w.panel(s, z, width+.19, h+.21, shade, .08)
        w.panel(s, z+.05, width+.09, h+.08, iron, .111)
        w.panel(s, z+.11, width, h-.04,
                room_window("42535b", *w.pt(s, z+.2)), .142)
        w.box(s, z-.07, width+.34, .31, .14, stone, .124)
        w.box(s, z+h+.2, width+.35, .26, .12, stone, .09)
        if m.detail:
            if divisions == 1:
                w.panel(s, z+.72, width, .086, iron, .17)
            for k in range(1, divisions):
                w.panel(s+width*(k/divisions-.5), z+.1, .095, h, iron, .17)

    for s, width, panes in [(2.23, 1.16, 1), (5.46, 1.18, 1),
                            (8.45, 1.72, 2), (12.72, 4.12, 3), (18.12, 4.12, 3)]:
        opening(s, 5.09, width, 2.76, panes)
    for z in (8.94, 12.96):
        for s in (2.23, 5.46, 11.22, 13.98, 16.5, 19.39):
            opening(s, z, 1.1, 2.44, 1)
        w.panel(8.45, z, 1.84, 2.58, shade, .067)
        w.panel(8.45, z+.05, 1.7, 2.43, "cec6b9", .098)
        w.box(8.45, z+2.57, 2, .25, .14, stone, .07)

    # Shutter, paired jewellery shops, bakery and south lobby.
    for i, (left, right, breaks) in enumerate([
            (.09, 2.31, []), (2.41, 6.23, [5.05]), (6.35, 12.46, [9.99, 11.22]),
            (12.58, 18.2, [15.1, 16.78]), (18.36, 20.8, [18.76, 20.39])]):
        s, width = (left+right)/2, right-left
        w.panel(s, .04, width, 3.67, iron, .071)
        w.box(s, 3.72, width, .51, .97, "29282a" if i else "807970", .23)
        if i == 0:
            w.panel(s, .1, width-.2, 3.36, metal("707071"), .107)
            if m.detail:
                for j in range(16):
                    w.panel(s, .18+j*.2, width-.25, .037, iron, .14)
        else:
            for a, b in zip([left]+breaks, breaks+[right]):
                base = .11 if b-a < 1.85 else .44
                w.panel((a+b)/2, base, b-a-.14, 3.38-base,
                        room_window("455762", *w.pt((a+b)/2, base)), .115)
                if m.detail:
                    w.panel((a+b)/2, 3.41, b-a-.08, .11, metal("8d8173"), .152)
                    if 1 < b-a < 1.85:
                        w.box(b-.24, 1, .05, .21, .63, "c7b393", .094)
    w.box(19.58, 3.57, 2.52, 1.59, .57, "e6a337", .76)
    escape(m, w)
    # Exposed painted brick above the one-storey shops.
    side = m.wall((7.4815, 4.994), NW)
    side.panel(side.length/2, 6.23, side.length, 10.75, brick("b69e88"), .028)
    for s in (1.6, 6.7, 12.4, 17.9):
        side.box(s, 6.26, .54, .075, 10.66, brick("a88e79"))
    roof(m)


def escape(m, w):
    for j, z in enumerate((5.04, 8.86, 12.88)):
        a, b = 6.34, 10.17 if not j else 11.97
        w.box((a+b)/2, z, b-a, 1.28, .14, iron, .61)
        count = 14 if m.detail else 4
        for k in range(count+1):
            w.box(a+.04+(b-a-.08)*k/count, z+.13, .055, .06, 1, iron, 1.19)
        w.box((a+b)/2, z+1.1, b-a, .09, .068, iron, 1.19)
        for s in (a+.04, b-.04):
            w.box(s, z+1.1, .06, 1.16, .068, iron, .58)
            if m.detail:
                m.beam(w.pt(s, z-.8), w.pt(s, z+.04, 1.12), .061, iron)
        if j < 2:
            rise = (3.82, 4.02)[j]
            for out in (.37, .99):
                m.beam(w.pt(7.12, z+.1, out), w.pt(10.82, z+rise+.1, out), .095, iron)
                m.beam(w.pt(7.12, z+1.11, out), w.pt(10.82, z+rise+1.11, out), .04, iron)
                for k in range(5):
                    w.box(7.12+k*.925, z+.09+k*rise/4, .053, .055, 1.05, iron, out)
            if m.detail:
                for k in range(1, 16):
                    w.box(7.12+3.7*k/16, z+.1+rise*k/16, .25, .71, .052, iron, .68)


def roof(m):
    grid = m.wall((0, 0), (.8754, -.4833))
    def p(x, y, z):
        return grid.pt(x, z, -y)

    for a, b in zip(PLAN[10:], PLAN[11:]+[NW]):
        wall = m.wall(a, b)
        wall.box(wall.length/2, 16.96, wall.length, .21, .45, shade, -.11)
    # Twin glazed pitches stepping back along the skewed street edge.
    for y, x in [(-5.6, -10.36), (1.4, -12.92)]:
        end = 2.4
        ring = [p(u, v, 0)[:2] for u, v in
                [(x,y-3.5), (end,y-3.5), (end,y+3.5), (x,y+3.5)]]
        m.prism(ring, 16.95, 20, iron, cap=False)
        for a, b in ((ring[3], ring[0]), (ring[1], ring[2])):
            face = m.wall(a, b)
            for k in range(3):
                s = 1.23+2.27*k
                face.panel(s, 17.18, 2.09, 2.62, room_window("58717b", *face.pt(s,17.18)))
            m.tri((*a,20), (*b,20), face.pt(3.5,21.22), glass("597986"))
        for sign in (-1, 1):
            edge = y+sign*3.5
            a, b = (x, end) if sign == 1 else (end, x)
            m.quad(p(a,y,21.22), p(b,y,21.22), p(b,edge,20), p(a,edge,20),
                   glass("7697a3" if sign==1 else "526f80"))
            for k in range(11 if m.detail else 6):
                u = x+(end-x)*k/(10 if m.detail else 5)
                m.beam(p(u,y,21.22), p(u,edge,20), .063, iron, 4)
        m.beam(p(x,y,21.22), p(end,y,21.22), .106, iron, 6)
    for x, y, w, d, h in [(4.7,-3.4,3.8,4.6,3.3), (8,3.1,3,2,1.15),
                            (12,4,2.7,2.5,.86), (15.4,5,1.7,1.9,.98),
                            (5.1,5.4,1.35,1.6,.72)]:
        grid.box(x, 16.96, w, d, h, metal("928e84"), -y, top="bbb9ae")
        if m.detail:
            grid.box(x, 16.94+h, w*.78, d*.73, .09, iron, -y)
