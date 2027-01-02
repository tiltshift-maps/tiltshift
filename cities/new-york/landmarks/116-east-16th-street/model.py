"""116 East 16th Street. Local north points across the sidewalk."""
from art import brick, glass, metal, room_window

PLACE = dict(name="116 East 16th Street", group="building",
             at=[-73.98847126, 40.73533413], angle=-28.45136,
             replace=[[0, 0, 2, 2]], frame=350, view=[0, 6, 22, 19.13, 21, -178])

W, E, R, F, J, P = -8.684, 8.42, -14.092, 13.355, 1.801, 15.188
stone, buff, shadow = "b29a81", "dac5a7", "725e51"
iron, copper = metal("383b3c"), metal("528479")


def build(m):
    def plan(x):
        return [(x, R), (E, R), (E, P), (J, P), (J, F), (x, F)]

    # Fit the generated western wall below its roof only.
    m.prism(plan(-8.12), 0, 23, brick("806354"), cap=False)
    m.prism(plan(W), 23, 44.9, brick("866959"), cap="817976")
    m.cap([(W, R), (-8.12, R), (-8.12, F), (W, F)], 23, shadow)

    for a, b, y, n in [(W, J, F, 6), (J, E, P, 4)]:
        # Working from the outer edge of each bank toward the viewer's right.
        wall = m.wall((b, y), (a, y))
        step = 1.47
        start = .18 if n == 6 else .35
        span = n*step
        mid = start + span/2
        for i in range(n+1):
            wall.box(start+i*step, 5.6, .17, .22, 38.1, stone, .08)
        for k in range(11):
            z = 5.95 + 3.44*k
            h = 2.76 if k == 0 else 2.36
            wall.box(mid, z-.24, span+.24, .34, .19, buff, .13)
            if m.detail:
                wall.box(mid, z+h, span+.21, .25, .12, stone, .12)
            for i in range(n):
                s = start+(i+.5)*step
                pane = room_window("536779", *wall.pt(s, z))
                wall.panel(s, z, 1.27, h, pane, .065)
                if m.detail:
                    wall.panel(s, z+h*.51, 1.29, .105, iron, .095)
                    for side in [-.61, .61]:
                        wall.panel(s+side, z, .06, h, iron, .095)
                    if k < 10:
                        # Relief panels and simplified terracotta bosses.
                        t = z+3.0
                        wall.panel(s, t-.17, 1.18, .34, stone, .07)
                        wall.panel(s, t-.115, 1.03, .23, shadow, .1)
                        m.quad(wall.pt(s-.24,t,.14), wall.pt(s,t-.17,.14),
                               wall.pt(s+.24,t,.14), wall.pt(s,t+.17,.14), buff)
        # Separate copper crowns, bracket rhythm aligned with the stone dividers.
        wall.box(mid, 43.44, span+.43, .54, .62, copper, .23)
        wall.box(mid, 44.06, span+.52, 1.04, .26, copper, .46)
        if m.detail:
            for i in range(n+1):
                wall.box(start+i*step, 43.61, .24, .76, .44, "699589", .52)
            wall.box(mid, 44.32, span+.5, 1.08, .09, "82aa96", .47)
        # Tall stone base with a dark divided transom and double doors.
        wall.box(mid, 4.59, span+.5, .43, .86, stone, .18)
        wall.box(mid, 5.45, span+.57, .75, .2, buff, .31)
        wall.box(mid, .05, span, .21, .37, shadow, .08)
        for i in range(n+1):
            wide = i in (0, n, 2)
            wall.box(start+i*step, 0, .33 if wide else .11, .28, 4.57,
                     buff if wide else iron, .125)
        for i in range(n):
            s = start+(i+.5)*step
            door = n == 4 and i < 2
            wall.panel(s, .08 if door else .42, 1.34, 4.47 if door else 4.13,
                       glass("354956" if door else "607580"), .05)
            if m.detail:
                wall.box(s, 3.06, 1.36, .16, .14, iron, .10)
                if door:
                    wall.box(s+(.43 if i == 0 else -.43), .91, .055, .22, .88, buff, .14)

    # Windows on the short west return, the rear and the exposed upper flank.
    for wall, bays, first, width in [
        (m.wall((J,P),(J,F)), [.91], 0, .86),
        (m.wall((W,R),(E,R)), [1.6,3.36,5.12,7.56,9.5,11.94,13.7,15.46], 0, 1.14),
        (m.wall((W,F),(W,R)), [2,4,6,8,10,12,23.7,25.6], 5, 1.18)
    ]:
        for k in range(first,11):
            z = 6.12+3.44*k
            for s in bays:
                wall.panel(s,z,width,2.17,room_window("465869",*wall.pt(s,z)),.045)
                if m.detail:
                    wall.panel(s,z+1.04,width,.095,iron,.08)
                    wall.box(s,z-.16,width+.22,.21,.14,stone,.065)
    for i in range(4):
        m.box(2.15,15.24,6.04+i*.82,.65,.18,.21,buff)
        m.box(1.75,14.3,6.04+i*.82,.16,1.75,.21,buff)

    # Low perimeter curb and the raised west service house.
    for wall in m.walls(plan(W)):
        wall.box(wall.length/2,44.9,wall.length,.23,.55,shadow,-.12)
    m.box(-7.13,-4.97,44.9,3.02,10.09,3.9,brick("75564a"))
    m.box(-7.13,-4.97,48.8,3.08,10.17,.11,"595558")
    m.box(-3.87,-5.68,44.9,3.23,3.06,.64,iron)
    for i in range(3):
        m.box(-4.91+i*1.04,-5.68,45.54,.94,2.89,.17,glass("68808a"))
    for x in (2.24, 5.95):
        n = 16 if m.detail else 8
        for dx in (-1,1):
            for dy in (-1,1):
                m.box(x+dx,-4.7+dy,44.9,.26,.26,2.3,iron)
        m.box(x,-4.7,47.2,3.23,3.23,.32,iron)
        m.column(x,-4.7,47.52,1.58,3.7,"a17854",n)
        if m.detail:
            for i in range(5):
                m.column(x,-4.7,47.73+i*.79,1.62,.085,iron,n)
        m.column(x,-4.7,51.22,1.74,.83,"b99974",n,upper=.12)
    for x in (-7,-5.5,3.6,5.1,6.6):
        m.box(x,-11.77,44.9,1.24,2.38,1.08,"bdb5a8")
        if m.detail:
            for dy in (-.56,.56):
                m.column(x,-11.77+dy,45.98,.45,.09,iron,10)
    m.box(5.76,6.47,44.9,1.77,7.63,1.02,"99958d")
    if m.detail:
        for i in range(14):
            m.box(5.76,3.04+i*.52,45.92,1.52,.27,.09,iron)

    # Lighter rear roofing and raised supply runs to the front plant.
    m.box(.03,-10.98,44.9,16.17,5.62,.04,"beb5a7")
    m.box(-3.92,5.85,44.9,.43,12.12,.32,"c7bba9")
    m.box(.83,11.73,44.9,9.04,.36,.29,"c7bba9")
    m.box(5.52,11.06,44.9,.4,1.55,.35,"c7bba9")
    for i in range(3):
        m.box(3.12+1.74*i,13.36,44.9,1.53,1.22,.83,"b1afa6")
        if m.detail:
            m.column(3.12+1.74*i,13.36,45.73,.47,.12,iron,10)
