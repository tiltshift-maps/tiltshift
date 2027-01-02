from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Mercantile Building at 33 Irving Place", group="building",
             at=[-73.98825004, 40.73518137], angle=-28.45,
             replace=[[0, 0, 3, 3]], frame=420, view=[3, 3, 22, 19.02, 46, -97])

E, N, W, S = 13.869, 21.201, -16.091, -23.673
U, V = -9.861, -5.195
plan = [(U, S), (13.870, S), (E, N), (W, N), (W, V), (-9.862, V)]
cream = "efe3cc"
stone = ashlar("d9c9b4")
shade = "ab947f"
iron = metal("34343a")
copper = metal("42796c")
roof = "d6d2c7"


def elevation(m, wall, count, irving):
    step = (wall.length - .5) / count
    span = step - .94
    # Raised pilasters link the two shop levels. Shallow capitals on the attic.
    for i in range(count + 1):
        s = .25 + step*i
        width = .50 if i in (0, count) else .86
        wall.box(s, 0, width, .32, 1, "867969", .13)
        wall.box(s, 1, width-.06, .26, 7.16, cream, .11)
        wall.box(s, 8.16, width, .43, .38, "dccbb3", .19)
        wall.box(s, 37.2, width-.05, .3, 6.4, cream, .115)
        if m.detail:
            wall.panel(s, 1.44, width-.26, 6.33, "ded1be", .265)
            wall.panel(s, 37.58, width-.27, 5.8, "c3ad96", .29)
            wall.box(s, 36.43, width, .44, .46, cream, .2)
            wall.box(s, 11.95, width-.1, .31, .42, cream, .14)
    for i in range(count):
        s = .25 + step*(i+.5)
        door = i == (4 if irving else 5)
        wall.panel(s, .05, span, 4.42, iron, .055)
        for j in (-1, 0, 1):
            wall.panel(s+j*span/3, .32, span/3-.12, 3.85,
                       glass("49545a" if not door else "916c48"), .095)
        wall.box(s, 4.48, span, .31, .86, "d6c5ad", .125)
        if m.detail:
            for z in (4.48, 5.24):
                wall.box(s, z, span+.04, .39, .1, cream, .18)
            for j in (-1, 0, 1):
                wall.panel(s+j*1.14, 4.72, .39, .39, cream, .31)
            wall.panel(s, 3.07, span, .12, iron, .14)
        if door and irving:
            x, y = wall.xy(s, .13)
            m.column(x, y, 0, 1.03, 2.94, glass("423f38"), 16)
            m.column(x, y, 2.94, 1.09, .34, iron, 16)
            m.dome(x, y, 3.28, 1.07, 1.02, iron, 16, 4 if m.detail else 2)
            for off in (-.73, 0, .73):
                wall.box(s+off, 0, .095, .18, 2.94, iron, 1.14 if not off else .86)
        elif door or (irving and i%2) or (not irving and i<3):
            color = iron if irving or door else "743844"
            wall.box(s, 3.34, span, 1.25, .27, color, .61)
            m.quad(wall.pt(s-span/2, 3.61, 1.235), wall.pt(s+span/2, 3.61, 1.235),
                   wall.pt(s+span/2, 4.24), wall.pt(s-span/2, 4.24), color)

        for level in range(1, 12):
            if level == 1:
                z, h, w = 5.42, 2.86, span
            elif level == 2:
                z, h, w = 9.34, 2.68, span-.35
            elif level < 10:
                z, h, w = 13.13+(level-3)*3.37, 2.28, span-.53
            else:
                z, h, w = 37.39+(level-10)*3.26, 2.52, span-.42
            vent = not irving and i == 5 and level in (1, 2, 3, 6)
            pane = (w-.24)/2
            for side in (-1, 1):
                u = s+side*(pane+.24)/2
                tint = room_window("495968" if level%3 else "566673", *wall.pt(u, z))
                wall.panel(u, z, pane, h, iron if vent else tint, .066)
                if m.detail:
                    wall.panel(u, z+h*.53, pane, .084, iron, .104)
                    wall.panel(u, z+h, pane+.12, .11, shade, .055)
                    wall.box(u, z-.115, pane+.14, .22, .115, cream, .08)
                    if vent:
                        for j in range(1, 10):
                            wall.panel(u, z+j*h/10, pane, .05, "66605a", .13)
                    elif 3 <= level < 10:
                        wall.panel(u, z-.55, .63, .19, "c2ad96", .05)
            if level in (1, 2, 10, 11):
                wall.panel(s, z, .24, h, iron if level == 1 else cream, .088)
        if m.detail:
            for j in range(5):
                u = s+(j-2)*step/5
                wall.box(u, 8.39, .32, .66, .43, cream, .32)
                wall.box(u, 43.38, .35, .98, .61, metal("34594f"), .48)


def tank(m, x, y, z, r, h):
    n = 16 if m.detail else 10
    m.box(x, y, z, r*2.05, r*2.05, .34, iron)
    m.column(x, y, z+.34, r, h-.93, "997453", n)
    if m.detail:
        for f in (.15, .45, .76):
            m.column(x, y, z+.34+f*(h-.93), r+.045, .09, iron, n)
    m.column(x, y, z+h-.59, r+.1, .59, "79614f", n, upper=.12)


def build(m):
    m.prism(plan, 0, 43.6, brick("ad9179"), roof)
    m.prism(plan+[(U, -6.7), (-6.64, -10.93), (-6.64, -17.47), (U, -17.47)],
            43.6, 44.8, "baa58d", roof)
    for i, count in ((1, 9), (2, 6)):
        wall = m.wall(plan[i], plan[i+1])
        for z, h, paint in [(0, 12.53, cream), (12.53, 24.48, stone), (37.01, 7.2, "e7d7bf")]:
            wall.panel(wall.length/2, z, wall.length, h, paint, .024)
        elevation(m, wall, count, i == 1)
    # Continuous L-shaped mouldings, stopping flush at both party lines.
    for z, h, d, paint in [(8.8,.24,.69,cream), (9.04,.15,.47,shade),
                            (12.36,.36,.49,cream), (36.89,.31,.49,cream),
                            (43.73,.23,.61,iron), (43.96,.49,1.08,copper),
                            (44.45,.18,1.21,"679a87"), (44.63,.54,.32,cream)]:
        m.prism([(E-.06,S),(E+d,S),(E+d,N+d),(W,N+d),(W,N-.06),(E-.06,N-.06)],
                z,z+h,paint,bottom=True)
    # Secondary windows facing the open part of the rear court.
    back = m.wall((U,-5.2),(U,-22.85))
    for k in range(2,12):
        z = 9.48 + (k-2)*3.41
        for j in range(6):
            s = 1.42 + 2.78*j
            back.panel(s,z,1.29,2.06,room_window("494e54",*back.pt(s,z)),.05)
            if m.detail:
                back.panel(s,z+1,1.29,.09,iron,.09)
                back.panel(s,z-.15,1.48,.15,"dfcfb9",.06)

    service = [(W,V),(-5.05,V),(-5.05,.3),(-8.81,.3),(-8.81,7.78),
               (-13.82,7.78),(-13.82,12.3),(W,12.3)]
    m.prism(service,44.8,48.6,brick("baa28a"),roof)
    m.box(11.84,-21.2365,44.8,4.06,4.873,3.1,"bea993",top=roof)
    m.box(6.51,-21.2365,44.8,6.6,4.873,8.9,brick("bba593"),top=roof)
    m.box(1,4.2,44.8,9.05,7.2,4.5,"b6ac9f",top=roof)
    tank(m,1,4.2,49.3,2.17,4.4)
    m.box(-4.1,-20.8,44.8,4,4,1.48,"b4a898")
    tank(m,-4.1,-20.8,46.28,1.51,3.5)
    for x,y,w,d in [(1,-4,5,2.4),(1,-10,5,2.4),(7,-15,2.4,4.35),(-6,10,4.4,2)]:
        m.box(x,y,44.8,w,d,.65,iron,top=glass("667579"))
        if m.detail:
            for j in range(-2,3):
                m.box(x+j*w/6,y,45.45,.07,d,.08,"b4b2a5")
    if m.detail:
        for x,y,z in [(-11,4,48.6),(-10,-2,48.6),(12,-21,47.9),(8,4,44.8)]:
            m.box(x,y,z,1.5,1.62,.9,"a19e91")
            m.column(x,y,z+.9,.52,.1,iron,10)
        for x in (4.9,8.1):
            for z in (46,50):
                m.wall((9.81,-18.8),(3.21,-18.8)).panel(9.81-x,z,1.44,1.65,iron,.05)
