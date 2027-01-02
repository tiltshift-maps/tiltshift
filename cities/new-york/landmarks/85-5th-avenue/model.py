"""Annin Building, looking northeast from the Fifth Avenue crossing."""
from art import ashlar, brick, metal, room_window

PLACE = dict(name="Annin Building (85 Fifth Avenue)", at=[-73.99214453, 40.73731331],
             angle=-28.905, group="building", replace=[[0, 0, 2, 2]],
             view=[-20, -5, 24, 19.23, 37, 62], frame=350, detail=58)

stone = ashlar("dfd1ba")
cream = "f5e6cd"
clay = brick("b44f39")
trim = "b49779"
bronze = metal("384244")
copper = metal("46716b")
slate = "78746e"
plan = [(-24.027, -8.726), (19.685, -8.726), (19.685, 17.379),
        (12.485, 17.379), (12.485, 5.621), (-24.027, 5.621)]


def build(m):
    m.prism(plan, 0, 54.4, brick("965543"), cap="e1dcd0")
    fifth = m.wall(plan[-1], plan[0])
    side = m.wall(plan[0], plan[1])
    for w in (fifth, side):
        avenue = w is fifth
        length = w.length
        mid = length/2
        bays = ([2.07 + 2.55*i for i in range(5)] if avenue else
                [2.47 + 4.53*i + j for i in range(9) for j in (-.86, .86)] + [42.04])
        center = mid if avenue else 20.59
        span = 12.2 if avenue else 13.32

        # Rusticated base, original shaft and two separate attic additions.
        for lo, hi, paint in [(0, 13.9, stone), (13.9, 30, clay), (30, 37.9, brick("ad4934")),
                              (37.9, 46, brick("c66043")), (46, 54.4, clay)]:
            w.panel(mid, lo, length, hi-lo, paint, .035)
        if m.detail:
            for i in range(1, 48):
                z = i*.625
                w.panel(mid, z, length, .037, "ad9984" if z < 13.9 else "853a2f", .061)

        # The northern office portal and the glazed corner shop have different heads.
        if avenue:
            for width, height, color, offset in [(3.69, 4.96, trim, .09), (3.34, 4.78, cream, .14),
                                                  (2.97, 4.55, trim, .18), (2.62, 4.36, bronze, .21),
                                                  (2.34, 4.2, room_window("415859", *w.pt(2.2, 0)), .25)]:
                w.arch(2.2, 0, width, height, color, offset)
            w.box(2.2, 3, 2.85, .34, .15, bronze, .15)
            w.box(2.2, 0, .12, .33, 3, bronze, .14)
            shops = [(5.95, 2.85), (9, 2.96), (12.05, 2.85)]
            second = [(1.53, 1.26), (3.03, 1.26)] + [(5.67+i*2.23, 1.97) for i in range(4)]
        else:
            shops = [(2.47+i*4.53, 3.63) for i in range(9)] + [(42.04, 2.15)]
            second = [(2.47+i*4.53, 3.32) for i in range(9)] + [(42.04, 1.55)]
        for i, (s, width) in enumerate(shops):
            door = i == (1 if avenue else 9)
            sill = .04 if door else .52
            w.panel(s, 0, width, 5.17, bronze, .093)
            w.panel(s, sill, width-.36, 4.32-sill, room_window("385662", *w.pt(s, 1)), .14)
            w.box(s, 4.51, width+.06, .36, .46, bronze, .135)
            if m.detail:
                w.box(s, 4.97, width+.08, .5, .13, copper, .18)
                w.panel(s, 3.47, width-.2, .12, bronze, .18)
                for dx in ([0] if door else [-.32, .32]):
                    w.box(s+dx*width, sill, .09, .28, 4.32-sill, bronze, .1)
                if door:
                    for dx in (-1, 1):
                        m.column(*w.xy(s+dx*(width/2-.16), .24), .18, .16, 4.25, trim, 8)
        for s, width in second:
            w.panel(s, 5.26, width, 3.99, bronze, .09)
            w.panel(s, 6.1, width-.21, 3, room_window("526871", *w.pt(s, 6)), .13)
            if m.detail or width > 3:
                w.panel(s, 7.92, width-.12, .095, bronze, .17)
                if width > 3:
                    w.box(s, 5.37, .18, .29, 3.8, bronze, .08)
                w.panel(s, 5.48, width-.4, .39, "53605c", .15)

        # Projecting central loggia, supported on paired consoles over the arches.
        w.panel(center, 30, span, 7.84, stone, .082)
        w.box(center, 29.88, span+.34, .81, .33, cream, .31)
        for i in range(6 if avenue else 4):
            s = center + span*((i+.5)/(6 if avenue else 4)-.5)
            w.box(s, 29.26, .44, .68, .62, trim, .24)
            if m.detail:
                w.box(s, 29.59, .63, .76, .24, cream, .3)

        for index, s in enumerate(bays):
            width = 1.45 if avenue else 1.22
            ornate = abs(s-center) < span/2
            for floor, z in enumerate((10.36, 14.38, 18.38, 22.38, 26.36, 30.66,
                                       34.46, 38.55, 42.41, 46.62, 50.42), 3):
                a = width + (.13 if floor >= 8 else 0)
                h = 2.68 if floor != 7 else 2.91
                pane = room_window(("4e636c", "59737b", "435664")[(floor+index)%3], *w.pt(s, z))
                if floor == 7:
                    w.arch(s, z-.1, a+.38, h+.31, cream, .098, 8)
                    w.arch(s, z, a, h, pane, .17, 8)
                else:
                    if m.detail:
                        w.panel(s, z-.09, a+.19, h+.2, bronze, .12)
                    w.panel(s, z, a, h, pane, .17)
                if m.detail:
                    w.panel(s, z+1.36, a+.04, .095, bronze, .21)
                    if floor >= 8:
                        w.box(s, z-.17, a+.24, .35, .13, stone if floor >= 11 or ornate else trim, .115)
                if 4 <= floor <= 6:
                    # Flared stone wedge heads with stepped shoulders.
                    for step, (b, t, rise) in enumerate(((a, a+.48, .57), (a*.68, a*.81, .16),
                                                        (.28, .36, .16))):
                        if not m.detail and step:
                            break
                        y = z+h+(.01, .58, .74)[step]
                        m.quad(w.pt(s-b/2, y, .154), w.pt(s+b/2, y, .154),
                               w.pt(s+t/2, y+rise, .154), w.pt(s-t/2, y+rise, .154), cream)
            if ornate:
                w.panel(s, 33.39, width, .78, trim, .119)
                if m.detail:
                    w.panel(s, 33.53, width-.26, .49, cream, .153)
                    w.panel(s, 33.65, .38, .25, trim, .19)
            if avenue or index%2 == 0:
                pier = s-(1.13 if avenue else 1.43)
                if ornate and pier > 0:
                    w.box(pier, 30.22, .32, .35, 7.05, cream, .14)
                    w.box(pier, 37.18, .63, .41, .34, trim, .16)
                w.box(pier, 45.12, .63, .34, .32, cream, .14)

        # Continue each ledge around the street corner only.
        for z, h, depth, color in [(5.12,.25,.29,trim), (9.38,.41,.48,cream), (13.66,.23,.34,stone),
                                   (17.9,.15,.23,cream), (21.9,.15,.23,cream), (25.9,.15,.23,cream),
                                   (37.55,.37,.58,cream), (45.62,.36,.42,stone),
                                   (53.22,.46,.36,cream), (53.68,.43,.72,copper), (54.11,.29,1,bronze)]:
            extra = depth if avenue else 0
            w.box(mid+extra/2, z, length+extra, depth+.04, h, color, depth/2-.02)
        if m.detail:
            for z in (9.22, 13.54, 37.32, 45.46, 53.06):
                w.box(mid, z, length, .43, .11, trim, .16)
            count = round(length/.88)
            for i in range(count):
                w.box((i+.5)*length/count, 53.39, .29, .78, .47, bronze, .39)
            w.box(mid, 54.21, length, 1.1, .1, copper, .5)

    rear = m.wall(plan[2], plan[3])
    for i in range(13):
        z = 1.1+i*4.09
        for j in range(4):
            s = 1.05+j*1.7
            rear.panel(s, z, 1.08, 2.43, room_window("44535a", *rear.pt(s, z)), .06)
            if m.detail:
                rear.panel(s, z+1.25, 1.1, .09, bronze, .11)
        rear.box(1.95, z-.36, 3.62, 1.04, .14, bronze, .46)
        rear.box(1.95, z+.76, 3.62, .08, .09, bronze, .92)
        for s in (.2, 1.96, 3.7):
            rear.box(s, z-.24, .08, .08, 1.03, bronze, .92)
        if m.detail and i < 12:
            for out in (.47, .79):
                m.beam(rear.pt(.38, z-.24, out), rear.pt(3.55, z+3.81, out), .075, bronze, 4)

    # CityGML upper planes registered onto the shared footprint lines.
    m.box(-10.86, 4.215, 54.4, 12.39, 2.79, 2.9, "8d6455", top=slate, bottom=False)
    m.box(15.27, 12.26, 54.4, 5.54, 10.21, 4.3, "91685b", top="696865", bottom=False)
    m.prism([(9.2,-8.71), (16.34,-8.71), (16.34,-5.12), (11.98,-5.12),
             (11.98,-5.85), (9.2,-5.85)], 54.4, 57.6, clay, cap=slate)
    for x, y in [(12.3, 1.1), (14.28, 1.1), (13.6, 3.25)]:
        m.box(x, y, 54.4, 1.72, 1.53, 1.15, "aba79e", top="ccc9bc", bottom=False)
        if m.detail:
            m.column(x, y, 55.55, .54, .14, bronze, 10)
    m.box(10.45, 4.09, 54.4, 2.22, 2.22, .9, bronze, bottom=False)
    m.column(10.45, 4.09, 55.3, 1.07, 2.45, "967055", 12)
    m.column(10.45, 4.09, 57.75, 1.14, .58, "ab8f72", 12, .1)
    if m.detail:
        for z in (55.35, 56.45, 57.58):
            m.column(10.45, 4.09, z, 1.1, .07, bronze, 12)
        for x in (-15.1, -11.8, -8.5, -5.2):
            m.box(x, 4.21, 57.3, .66, 2.32, .23, "a9a299", bottom=False)
        for y in (9, 11.2, 13.4, 15.6):
            m.box(15.27, y, 58.6, 5.6, .1, .1, "928e85", bottom=False)
