"""MacIntyre Building, northeast corner of Broadway and East 18th."""
from math import cos, sin, pi
from art import ashlar, brick, metal, glass, room_window, shingle

PLACE = dict(name="MacIntyre Building", group="building",
             at=[-73.98977181, 40.73783328], angle=0,
             replace=[[0, 0, 3, 3]], view=[-3, -2, 26, 19.23, 61, 52])

# Follow 18th east, then the party wall and the jogs around the light well.
A = (-18.2423, 1.2314)
B = (5.7975, -12.1816)
C = (17.0577, 8.0006)
D = (11.1081, 11.3202)
E = (5.1768, .6894)
F = (1.3445, 2.8289)
G = (2.0388, 4.0725)
H = (-17.097, 7.4373)
plan = [A, (-17.7837, .9754), B, C, D, E, F, G, H]
cream = ashlar("e2cfb2")
buff = brick("c99769")
trim = "efd7b3"
ochre = "b37a52"
shadow = "705042"
sash = metal("403837")
tile = shingle("494752")
copper = metal("639587")


def build(m):
    m.prism(plan, 0, 45.2, brick("a77156"), "938e87")
    street = m.wall(A, B)
    west = m.wall(H, A)
    # Survey tower shoulder follows the short return into the rear roof.
    tower = [A, street.xy(7.18), (-11.02, 1.44), (-9.45, 1.38),
             (-9.02, 6.018), H]
    m.prism(tower, 45.2, 49.25, buff, "74594b")
    apex = (-13.83, 2.73, 53.45)
    for p, q in zip(tower, tower[1:]+tower[:1]):
        m.tri((*p, 49.25), (*q, 49.25), apex, tile)
        if m.detail:
            m.beam((*p, 49.25), apex, .085, copper)
    m.column(*apex, .31, .35, copper, 8, upper=.13)

    def arc(w, x, z, r, rise, depth, color, band=0):
        n = 12 if m.detail else 6
        def point(i, d):
            a = i*pi/n
            return w.pt(x+(r+d)*cos(a), z+(rise+d)*sin(a), depth)
        for i in range(n):
            if band:
                m.quad(point(i, 0), point(i, band), point(i+1, band),
                       point(i+1, 0), color)
            else:
                points = [point(i, 0), point(i+1, 0)]
                m.tri(w.pt(x, z, depth), *(points if rise > 0 else points[::-1]), color)

    def opening(w, x, z, width, height, rise=0, divide=False):
        pane = room_window("425364", *w.pt(x, z))
        h = height-rise
        w.panel(x, z, width, h, pane, .105)
        if rise:
            arc(w, x, z+h, width/2, rise, .105, pane)
            arc(w, x, z+h, width/2, rise, .14, trim, .14)
        if m.detail:
            for side in (-1, 1):
                w.box(x+side*(width/2+.055), z, .11, .18, h, ochre, .095)
            w.panel(x, z+height*.53, width, .095, sash, .15)
            w.box(x, z-.13, width+.27, .33, .14, trim, .09)
        if divide:
            w.panel(x, z, .16, height, sash, .17)

    for w, bounds in [(street, [0, 7.18, 11.85, 16.52, 21.19, street.length]),
                      (west, [0, west.length])]:
        L = w.length
        w.panel(L/2, 0, L, 18.3, cream, .026)
        w.panel(L/2, 18.3, L, 26.9, buff, .026)
        for z, h, d, col in [(5,.36,.4,trim), (17.88,.24,.48,shadow),
                             (18.12,.4,.68,trim), (36.05,.38,.43,ochre),
                             (40.62,.24,.44,shadow), (40.86,.29,.55,trim),
                             (44.75,.45,.64,trim)]:
            w.box(L/2, z, L, d, h, col, .07)
        if m.detail:
            for i in range(round(L/.44)):
                w.box((i+.5)*L/round(L/.44), 17.74, .22, .35, .34, trim, .16)
        for j, (left, right) in enumerate(zip(bounds, bounds[1:])):
            x = (left+right)/2
            span = right-left
            end = j in (0, 4)
            width = span-1.32
            # Storefront ironwork and a blank folding canopy.
            shop = span-(.55 if j == 0 else 1.1)
            w.panel(x, .23, shop, 4.34, glass("344753"), .12)
            w.box(x, 4.46, shop+.16, .52, .32, sash, .16)
            for i in range(1, 4):
                w.panel(x+shop*(i/4-.5), .23, .115, 4.34, sash, .19)
            w.panel(x, 3.07, shop, .16, sash, .18)
            if w is west or j in (3, 4):
                door = x+shop*.25
                w.box(door, .08, shop*.48, .28, 3.03, sash, .1)
                for s in (-1, 1):
                    w.panel(door+s*shop*.112, .35, shop*.194, 2.5, glass("64757a"), .27)
            if j != 4:
                a, b = x-shop/2, x+shop/2
                m.quad(w.pt(a,3.5,1), w.pt(b,3.5,1), w.pt(b,4.4,.24),
                       w.pt(a,4.4,.24), "883737")
                w.panel(x, 3.24, shop, .26, "642e2a", 1)
            count = 3 if end else 2
            for z in (6.05, 10.22, 14.39):
                step = width/count
                for k in range(count):
                    u = x+(k-(count-1)/2)*step
                    opening(w, u, z, step-.23, 3.02)
                    if m.detail:
                        w.panel(u, z-.8, step-.3, .48, "f7e8ce", .09)
                        if k:
                            m.column(*w.xy(u-step/2, .13), z, .14, 2.79, ochre, 8)
                            w.box(u-step/2, z+2.78, .42, .4, .24, trim, .13)
            # Two sash lights per group. Middle bays share one segmental head.
            for row, z in enumerate((19.2, 23.56, 27.92, 32.28)):
                if end:
                    for side in (-1, 1):
                        opening(w, x+side*width*.24, z, width*.41, 3.17,
                                1 if row == 3 else 0)
                else:
                    opening(w, x, z, width-.38, 3.17, .69 if row == 3 else 0, True)
                if m.detail and row < 3:
                    w.box(x, z+3.22, width+.1, .35, .2, trim, .09)
                    for side in (-1, 1):
                        w.panel(x+side*.24*width, z+3.61, width*.41, .42,
                                "d9b795" if row else trim, .085)
            r = (span-1.18)/2
            opening(w, x, 36.57, r*2, 3.41, r*.83, True)
            arc(w, x, 39.98-r*.83, r+.14, r*.83+.14, .19, ochre, .24)
            if m.detail:
                arc(w, x, 39.98-r*.83, r+.38, r*.83+.38, .21, trim, .105)
                for s in (-1,1):
                    w.panel(x+s*(span/2-.53), 39.49, .65, .71, trim, .105)
            for k in range(3):
                u = x+(k-1)*width/3
                opening(w, u, 41.45, width/3-.25, 2.81, .38)
                if m.detail and k:
                    m.column(*w.xy(u-width/6,.16), 41.42, .16, 2.61, "ae5944", 8)
            if j:
                w.box(left, 44.95, .91, .72, 1.45, buff, -.21)
                w.box(left, 46.4, 1.09, .93, .22, trim, -.21)
        for p in bounds:
            u = max(.29, min(p, L-.29))
            w.box(u, 5.36, .58, .41, 12.37, cream, .04)
            m.column(*w.xy(u), 18.52, .33, 17.5, buff, 10)
            w.box(u, 35.62, .83, .68, .38, trim, .07)

        # Twin street gables with oculi, shallow bow balconies and ridge finials.
        span = bounds[1]
        mid = span/2
        peak = w.pt(mid, 52.85, .17)
        m.tri(w.pt(0,49.22,.17), w.pt(span,49.22,.17), peak, cream)
        w.panel(mid, 49.16, span, .1, cream, .175)
        for s in (-1,1):
            u = mid+s*(mid-.36)
            m.column(*w.xy(u), 44.65, .46, 5.12, cream, 8)
            m.column(*w.xy(u), 49.77, .51, .52, ochre, 8, upper=.09)
            m.beam(w.pt(mid+s*mid,49.22,.25), peak, .2, trim, 6)
            arc(w, mid, 50.3, .57, s*.57, .22, glass("433d40"))
        if m.detail:
            for i in range(16):
                a = i*pi/8
                m.column(*w.xy(mid+.7*cos(a),.24),50.3+.7*sin(a)-.125,.14,.25,ochre,6)
        w.box(mid, 52.73, .29, .3, 1.05, ochre, .16)
        w.box(mid, 53.21, .96, .3, .26, ochre, .16)
        for i in (-1, 0, 1):
            u = mid+i*(span-1.48)/3
            opening(w, u, 45.68, (span-1.48)/3-.29, 3.13, .72)
            m.column(*w.xy(u),45.49,.76,.29,trim,10)
            if m.detail:
                for k in range(7):
                    a = k*pi/6
                    m.column(*w.xy(u+.72*cos(a), .72*sin(a)),45.78,.06,.7,cream,5)
                m.column(*w.xy(u),46.48,.78,.1,ochre,10)

    for a, b, n in [(C,D,3), (D,E,5), (E,F,2)]:
        w = m.wall(a,b)
        for i in range(n):
            for j in range(10):
                x, z = (i+.5)*w.length/n, 1.1+4.45*j
                w.panel(x,z,1.2,2.64,room_window("394850",*w.pt(x,z)),.06)
                if m.detail:
                    w.box(x,z-.13,1.46,.29,.15,cream)
                    w.panel(x,z+1.33,1.2,.1,sash,.11)

    # Registered east service house, pale street-side roof cover and rear plant.
    m.prism([(5.48,-6.12),(8.3,-7.68),(10.23,-4.18),(7.48,-2.62)],
            45.2,47.1,brick("976b58"),"d9d3c4")
    w = street
    w.box(14.64,45.2,12.65,3.46,.72,"dedacf",-2.18)
    for x in (7.8, 10.7):
        m.column(x,2.1 if x<9 else .5,45.2,1.28,1.45,metal("766756"),12)
        m.column(x,2.1 if x<9 else .5,46.65,1.38,.4,"b59477",12,upper=.14)
    for i in range(4):
        w.box(10+i*1.8,45.2,1.31,1.8,.49,metal("645f56"),-6.1)
        w.box(10+i*1.8,45.69,1.14,1.64,.09,glass("839298"),-6.1)
    for a,b in [(C,D),(D,E),(E,F),(F,G),(G,H)]:
        w = m.wall(a,b)
        w.box(w.length/2,45.2,w.length,.24,.45,"b2957a",-.13)
