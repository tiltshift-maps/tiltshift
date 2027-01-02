"""Varick block front and the stepped cinema wing on West Houston."""
from art import ashlar, brick, metal, glass, room_window

PLACE = dict(name="200 Varick Street", group="building",
             at=[-74.00479437, 40.72826623], angle=-7.041,
             view=[0, 0, 24, 18.40, 50, 149],
             replace=[[0, 0, 3, 3]],
             buildingCut=[[-5.917, -20.95, .08, 32.49],
                          [1.90, -4.661, 15.55, .08],
                          [47.288, 13.405, .08, 17.05]])

# Local axes follow King. Start at the southwest corner and turn into the yard.
plan = [(-32.386, -38.307), (-20.747, -38.307), (-20.747, -37.199),
        (-5.877, -37.199), (-5.877, -4.701), (47.328, -4.701),
        (47.328, 21.934), (-32.386, 21.934), (-32.386, 10.972),
        (-31.589, 10.972), (-31.589, -26.792), (-32.386, -26.792)]
upper = plan[:6] + [(47.328, 16.96), (35, 16.96), (35, 15.75),
                    (10.8, 15.75), (10.8, 21.934)] + plan[7:]
buff = brick("c1aa91")
cream = ashlar("f2e3c9")
stone = "e1ccae"
iron = metal("343b44")
tar = "55565b"
roof = "c5bfb2"


def shops(w, s, width, kind, i):
    cinema = kind == "houston" and i in (1, 2, 3)
    loading = kind == "houston" and i in (0, 4, 5, 6)
    lobby = kind == "middle" and i == 1
    w.panel(s, .1, width, 5.17, iron, .07)
    if loading:
        if w.model.detail:
            for k in range(10):
                w.panel(s, .45+k*.42, width-.2, .08, "66686a", .13)
        return
    w.panel(s, .24, width-.28, 3.27, glass("354854"), .14)
    w.panel(s, 3.7, width-.28, 1.38, "9d9e93" if cinema else glass("50616b"), .14)
    if w.model.detail:
        for j in (-1, 0, 1):
            w.panel(s+j*width/4, .24, .11, 3.27, iron, .2)
    if cinema and i == 1:
        w.box(s, 3.55, 1.6, 3.2, 2.23, iron, 1.5)
        for side in (-1, 1):
            a, b = [w.xy(s+side*.8, d) for d in (.24, 3.04)]
            w.model.wall(a, b).panel(1.4, 3.81, 2.74, 1.3, "f6e6c7", -.055*side)
    elif lobby:
        w.box(s, 3.73, width+.55, 2.38, .32, stone, 1.12)
        if w.model.detail:
            for j in (-1, 0, 1):
                w.box(s+j*1.4, 4.05, .16, 2.2, .11, iron, 1.12)
    elif kind in ("king", "south"):
        w.box(s, 3.61, width, .54, .78, "355178", .23)
    elif not cinema:
        color = "983f3a" if i in (0, 4, 5, 6) else "403c39"
        w.model.quad(w.pt(s-width/2, 3.47, 1.26), w.pt(s+width/2, 3.47, 1.26),
                     w.pt(s+width/2, 4.4, .1), w.pt(s-width/2, 4.4, .1), color)
        w.panel(s, 3.2, width, .27, color, 1.26)


def elevation(m, a, b, count, kind, start=0, stop=12):
    w = m.wall(a, b)
    step = w.length/count
    street = kind != "court"
    width = step * (.77 if street else .65)
    if street:
        for i in range(count+1):
            s = min(w.length-.28, max(.28, i*step))
            if start == 0:
                w.panel(s, 0, .55, 1.23, stone, .08)
                if m.detail:
                    w.panel(s, 5.7, .15, 1.85, stone, .09)
                    m.quad(*[w.pt(s+x, z, .15) for x,z in
                             [(0, 7.1), (.27, 7.45), (0, 7.8), (-.27, 7.45)]], cream)
            crown = 30.3 if stop == 7 else 49.4
            rise = 4.4 if kind == "middle" else 8.25
            if stop == 7:
                rise = 3.9
            tip = .38 if kind == "middle" else 1.1
            w.box(s, crown-rise, .81, .38, rise+tip, cream, .13)
            if m.detail:
                w.box(s, crown-rise+.25, .31, .21, rise+tip, stone, .39)
                w.panel(s, crown-1.2, .09, 1.25, "b09b80", .55)
        w.panel(w.length/2, crown-rise-.29, w.length, .29, cream, .12)
        w.panel(w.length/2, crown-.45, w.length, .42, cream, .11)
    for i in range(count):
        s = (i+.5)*step
        if street and not start:
            shops(w, s, width, kind, i)
        for floor in range(max(1, start), stop):
            z = 6.52 + (floor-1)*3.945
            vent = kind == "houston" and floor == 1 and i in (2, 3)
            pane = iron if vent else room_window(("475969", "536779", "405466")[(i+floor//3)%3],
                                                 *w.pt(s, z))
            w.panel(s, z, width, 2.72, pane, .09)
            if not m.detail:
                continue
            for j in (-1, 1):
                w.panel(s+j*width/6, z, .11, 2.72, iron, .15)
            for h in (.86, 1.96):
                w.panel(s, z+h, width, .104, iron, .21)
            if street:
                w.panel(s, z-.14, width+.16, .14, stone, .16)
                for j in (-1, 1):
                    w.panel(s+j*width*.29, z-.74, .18, .54, stone, .08)
                w.panel(s, z-.71, .22, .23, "876c56", .1)


def services(m):
    # T-shaped service group with a lower west return and tank bench.
    def block(x, y, w, d, z, paint=buff):
        m.box(x, y, 49.4, w, d, z-49.4, paint, top=tar, bottom=False)

    block(-18.6, 3.3, 5.3, 11, 53.5)
    block(-17.7, -3.65, 6.1, 2.9, 53.5)
    block(-17.7, 10.2, 5.8, 2.8, 53.5)
    block(-7.74, -27.2, 3.35, 11.4, 53.6)
    block(45.7, 11.32, 2.9, 10.74, 52.7)
    block(-.5, 7.34, 20, 4.34, 53.3)
    block(17.05, 8.73, 15.1, 6.45, 54.1, "847267")
    for x, r in [(12.15, 2.38), (17.05, 2.02), (21.96, 2.34)]:
        n = 16 if m.detail else 10
        m.column(x, 8.7, 54.1, r, 1.32, "956f50", n, cap=False)
        m.column(x, 8.7, 55.42, r, .38, "c6a37a", n, upper=.18)
        if m.detail:
            for z in (54.29, 55.15):
                m.column(x, 8.7, z, r+.04, .09, iron, n, cap=False)
    m.box(33.05, 6.5, 49.4, 17, 17.4, .25, "aa5043", bottom=False)
    for x, sign in [(27.3, 1), (38.8, -1)]:
        ring = [(x+sign*u, v) for u,v in
                [(-2.6,-2), (2.6,-2), (2.6,1.15), (.45,3.25), (-2.6,3.25)]]
        if sign < 0:
            ring.reverse()
        m.prism(ring, 49.65, 52.3, "69453f", cap=False)
        m.prism(ring, 52.3, 53, "815953",
                roof=[(x+(u-x)*.72, .5+(v-.5)*.72) for u,v in ring])
    # Equipment on the shorter service run and on the inner return.
    m.box(-17.7, -3.55, 53.5, 3.6, 2, 1.16, "908d85", bottom=False)
    for x in (-18.48, -16.92):
        m.column(x, -3.55, 54.66, .68, .16, iron, 10)
    m.box(-12.73, 7.1, 49.4, 1.86, 2.12, 4.6, stone, top=iron, bottom=False)
    if m.detail:
        for i in range(4):
            m.box(-14.6+i*1.13, 10.05, 49.4, .73, .95, 1.15, "a6a098", top=tar, bottom=False)
        for i in range(5):
            m.box(i*1.15, 4.38, 49.4, .97, 1.31, .84, "a39f93", bottom=False)
            m.column(i*1.15, 4.38, 50.24, .39, .13, iron, 8)
        for x in (-13, -8, -3, 2, 7, 12, 17, 22):
            m.box(x, -2.9, 49.4, .52, .56, .71, "8d877e", bottom=False)


def build(m):
    m.prism(plan, 0, 30.3, buff, cap=False)
    m.cap([plan[6], upper[10], *upper[9:5:-1]], 30.3, "918f88")
    m.prism(upper, 30.3, 49.4, buff, cap=roof)
    for a,b,n,kind in [(0,1,2,"king"), (2,3,3,"king"), (7,8,2,"north"),
                       (9,10,7,"middle"), (11,0,2,"south")]:
        elevation(m, plan[a], plan[b], n, kind)
    elevation(m, plan[6], upper[10], 6, "houston", 0, 7)
    elevation(m, upper[10], plan[7], 8, "west")
    elevation(m, upper[6], upper[7], 2, "setback", 7)
    elevation(m, upper[8], upper[9], 4, "setback", 7)
    elevation(m, upper[9], upper[10], 1, "setback", 7)
    elevation(m, plan[3], plan[4], 6, "court", 3)
    elevation(m, plan[4], plan[5], 10, "court", 3)
    elevation(m, plan[5], upper[6], 4, "court", 3)
    elevation(m, upper[6], plan[6], 1, "court", 3, 7)
    for a,b in zip(upper, upper[1:]+upper[:1]):
        w = m.wall(a,b)
        w.box(w.length/2, 49.4, w.length, .24, .59, stone, -.12)
    services(m)
