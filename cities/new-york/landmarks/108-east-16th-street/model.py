"""108 East 16th Street, facing local north."""
from math import cos, sin, pi
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="108 East 16th Street", at=[-73.98882893, 40.73546641],
             group="building", angle=-28.45, replace=[[0, 0, 2, 2]],
             view=[0, 11.1, 11.5, 20.72, 30, -155], frame=345)

F = 13.241
plan = [(-5.192, -13.338), (4.795, -13.338), (4.795, -10.819),
        (5.232, -10.82), (5.232, -7.1), (5.232, F),
        (-5.193, F), (-5.192, 2.631)]
buff = brick("d3b78f")
stone = ashlar("deceb2")
cream = "efdfbe"
shadow = "a18c72"
iron = metal("343438")
wine = "722f38"
sash = "493f39"


def build(m):
    m.prism(plan, 0, 23.63, brick("a17b64"), "ada59b")
    box = m.box
    fine = m.detail

    def front(x, z, w, h, reach, paint, start=-.03):
        assert w > 0 and h > 0 and reach > start
        box(x, F+(reach+start)/2, z, w, reach-start, h, paint)

    def pane(x, z, w, h, out, paint):
        assert w > 0 and h > 0
        y = F+out
        m.quad((x+w/2, y, z), (x-w/2, y, z),
               (x-w/2, y, z+h), (x+w/2, y, z+h), paint)

    def arch(x, z, r, rise, thickness, out, fill):
        # Fanlights and concentric archivolts in the facade plane.
        n = 12 if fine else 5
        y = F+out
        def point(i, t, d):
            a = pi*i/n
            return x+(r+t)*cos(a), y+d, z+(rise+t)*sin(a)
        for i in range(n):
            m.tri((x, y, z), point(i+1, 0, 0), point(i, 0, 0), fill)
            a, b = point(i, 0, .06), point(i+1, 0, .06)
            c, d = point(i+1, thickness, .06), point(i, thickness, .06)
            m.quad(a, b, c, d, cream if i%3 else stone)
            m.quad(a, point(i, 0, -.03), point(i+1, 0, -.03), b, shadow)
            if fine:
                m.quad(c, point(i+1, thickness, -.09), point(i, thickness, -.09), d, stone)
        front(x, z+rise-.05, thickness*.94, thickness+.11, out+.11, stone)

    front(.02, 0, 10.38, 23.65, .055, buff)
    for x in (-4.82, 0, 4.82):
        front(x, 0, .69, 4.38, .28, stone)
        front(x, 3.62, .75, .53, .36, cream)
        front(x, 4.38, .59, 15.4, .19, buff)
        for z in (6.83, 8.13, 12.1, 16.07, 19.66) if fine else (8.13,):
            front(x, z, .7, .22, .31, stone)
        if fine:
            for z in (1.05, 2.64, 4.14, 5.44, 6.07, 9.8, 11, 13.46, 14.65, 17.37):
                front(x, z, .72, .095, .33, shadow)
            for i in range(-2, 3):
                pane(x+i*.105, 7.16, .045, .81, .208, shadow)

    for x in (-2.41, 2.41):
        front(x, .02, 4.12, 4.25, .13, sash)
        front(x, 2.97, 4.14, .84, .245, wine)
        front(x, 3.84, 4.1, .54, .22, iron)
        if x > 0:
            front(x, 2.81, 4.2, .28, .61, wine)
        # Two outside entry doors flank the display glazing.
        sign = 1 if x > 0 else -1
        for offset, w in ((1.36, 1.09), (-.64, 2.65)):
            u = x+sign*offset
            front(u, .06, w, 2.8, .17, wine)
            pane(u, .32, w-.19, 1.88, .195, room_window("554446", u, F, .32))
            pane(u, 2.31, w-.19, .46, .195, glass("736056"))
            if fine:
                for j in range(1, round(w*3)):
                    front(u-w/2+w*j/round(w*3), 2.29, .04, .51, .24, sash)
                if w < 1.2:
                    front(u-.32, .92, .052, .44, .265, cream)
                else:
                    front(u, .26, .07, 2, .23, sash)
        paint = room_window("514d50", x, F, 4.47)
        pane(x, 4.47, 3.94, 1.32, .115, paint)
        arch(x, 5.79, 1.97, 1.95, .32, .115, paint)
        for dx in (-.84, .84):
            front(x+dx, 4.45, .12, 3.06, .182, sash)
        front(x, 5.71, 3.92, .09, .18, sash)

    for z, h, d in ((4.29, .16, .34), (8.27, .23, .38), (12.39, .16, .33),
                    (16.21, .24, .35), (19.57, .25, .39), (20.06, .26, .54)):
        front(.015, z, 10.36, h, d, stone)
        if fine:
            front(.015, z-.09, 10.31, .08, d-.035, shadow)
    for i in range(15) if fine else ():
        front(-4.8+i*.69, 19.81, .225, .235, .44, cream)

    # Four flat heads, four round heads, then paired triplets.
    for level, (z, h, centers, w, rise) in enumerate((
            (8.65, 2.92, (1.24, 3.51), 1.85, 0),
            (12.64, 1.96, (1.24, 3.51), 1.84, 1.03),
            (16.59, 2.51, (.97, 2.47, 3.97), 1.16, 0),
            (20.42, 1.88, (1.46, 3.32), 1.45, .74))):
        for sign in (-1, 1):
            for i, center in enumerate(centers):
                x = sign*center
                out = .215 if level == 3 else .125
                paint = room_window(("52616a", "596369", "475660")[(level+i)%3], x, F, z)
                pane(x, z, w, h, out, paint)
                if rise:
                    arch(x, z+h, w/2, rise, .18, out, paint)
                else:
                    front(x, z+h, w+.17, .24, .24, stone)
                if fine:
                    for dx in (-w/2, w/2):
                        front(x+dx, z, .079, h, out+.05, sash)
                    front(x, z+h*.56, w-.08, .063, out+.056, sash)
                    front(x, z-.09, w+.13, .105, out+.14, cream)
                    if level == 0:
                        for dx in (-.43, .43):
                            front(x+dx, 11.94, .58, .34, .165, stone)
                    if sign == -1 and i == len(centers)-1 and level != 2:
                        front(x+.29, z, .68, .42, .55, "cbc6b9")
                        pane(x+.29, z+.06, .55, .29, .57, iron)
            for u in ((1.72, 3.22) if level == 2 else (2.39,)):
                if level:
                    m.column(sign*u, F+.19, z-.08, .124, h+.08, stone, 8 if fine else 5)
                    front(sign*u, z+h-.18, .32, .19, .35, cream)

    # Shouldered, segmental pediments above the top arcade.
    for x in (-2.39, 2.39):
        front(x, 20.32, 4.05, 3.39, .15, buff)
        front(x, 23.6, 2.02, .86, .17, buff)
        for s in (-1, 1):
            a, b = x+s*1.01, x+s*2.02
            m.tri((a, F+.15, 23.71), (b, F+.15, 23.71), (a, F+.15, 24.22), buff)
            m.beam((a, F+.18, 24.22), (b, F+.18, 23.71), .088, stone, 5)
        front(x, 24.38, 2.26, .14, .33, stone)
        arch(x, 24.52, 1.03, .32, .15, .18, shadow)

    # Narrow service court at the back.
    for j in range(6):
        for x in (-3.86, -2.05, -.19, 1.67, 3.48):
            z = .98+j*3.78
            if fine:
                box(x, -13.36, z, 1.24, .11, 2.37, sash)
            box(x, -13.42, z+.09, 1.07, .04 if fine else .2, 2.18, room_window("4a575d", x, -13.4, z))
            if fine:
                box(x, -13.45, z+1.23, 1.14, .05, .07, sash)
                box(x, -13.43, z-.08, 1.42, .28, .13, shadow)

    roof(m)
    escape(m)


def roof(m):
    b = m.box
    curb = "d7cbb7"
    for x in (-5.07, 5.11):
        b(x, 1.25, 23.61, .22, 23.94, .48, curb)
    b(-5.07, -12, 23.61, .22, 2.54, .49, curb)
    b(4.66, -12, 23.61, .22, 2.59, .48, curb)
    b(-.2, -13.2, 23.61, 9.95, .23, .51, curb)
    b(.02, 13, 23.61, 10.32, .31, .45, curb)
    b(-3.77, 6.42, 23.6, 2.31, 5.42, 1.97, "988976")
    b(-3.77, 6.42, 25.56, 2.46, 5.57, .17, "d3cabe")
    b(.11, .43, 23.6, 3.02, 5.21, .34, curb)
    for s in (-1, 1):
        x = .11+1.4*s
        m.quad((x, -2.05, 23.94), (x, 2.91, 23.94),
               (.11, 2.91, 24.61), (.11, -2.05, 24.61), glass("514e4c"))
        y = .43+2.48*s
        m.tri((-1.29, y, 23.94), (1.51, y, 23.94), (.11, y, 24.61), iron)
        if m.detail:
            for i in range(7):
                y = -2.05+i*4.96/6
                m.beam((x, y, 23.94), (.11, y, 24.61), .045, iron, 4)
    b(.11, .43, 24.56, .12, 5.04, .11, curb)
    for x, y in ((-3.6, -10.85), (3.21, -11.8), (-3.4, 1.61)):
        b(x, y, 23.6, 1.08, 1.32, .69, "847a70")
        m.column(x, y, 24.28, .31, .51, iron, 8)
        if m.detail:
            m.column(x, y, 24.77, .37, .1, curb, 10)


def escape(m):
    b = m.box
    y = F+1.54
    levels = (4.48, 8.57, 12.63, 16.54, 20.4)

    def rod(a, c, r=.035):
        m.beam(a, c, r, iron, 4)

    for i, z in enumerate(levels):
        for x in (1.67, -2.04):
            if i == 4 and x > 0:
                continue
            width = 5.53 if x > 0 else 1.76
            lo, hi = x-width/2, x+width/2
            if m.detail:
                for u in (lo, x, hi):
                    b(u, F+.76, z-.132, .072, 1.62, .113, iron)
                for j in range(7):
                    b(x, F+.12+j*.205, z-.038, width, .065, .045, iron)
                b(x, y, z-.15, width+.08, .087, .156, iron)
            else:
                b(x, F+.76, z-.12, width, 1.62, .125, iron)
            b(x, y, z+.98, width+.06, .071, .073, iron)
            count = round(width*4) if m.detail else (4 if x > 0 else 2)
            for j in range(count+1):
                u = lo+j*width/count
                rod((u, y, z-.055), (u, y, z+1.02), .028)
            for u in (lo, hi):
                rod((u, F+.04, z+1), (u, y, z+1))
                rod((u, F+.07, z-.94), (u, y, z-.1), .052)
                if m.detail:
                    for d in (.35, .65, .95, 1.25):
                        rod((u, F+d, z), (u, F+d, z+1))
        if i == 4:
            break
        h = levels[i+1]-z
        for d in (.48, 1.28):
            rod((3.1, F+d, z-.06), (-1.42, F+d, z+h-.06), .093)
            rod((3.1, F+d, z+.98), (-1.42, F+d, z+h+.98), .044)
            for j in range(0, 13, 1 if m.detail else 4):
                u, v = 3.1-4.52*j/12, z+h*j/12
                rod((u, F+d, v-.06), (u, F+d, v+1))
        if m.detail:
            for j in range(1, 19):
                b(3.1-4.52*j/19, F+.88, z+h*j/19-.073, .262, .84, .066, iron)
        else:
            m.quad((3.1, F+.48, z), (3.1, F+1.28, z),
                   (-1.42, F+1.28, z+h), (-1.42, F+.48, z+h), iron)
    if m.detail:
        for x in (-2.44, -1.94):
            rod((x, y+.07, 2.89), (x, y+.07, 9.46))
        for j in range(19):
            b(-2.19, y+.07, 3+j*.35, .52, .052, .047, iron)
