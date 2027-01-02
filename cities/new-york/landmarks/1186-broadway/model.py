"""Hotel Breslin. Local X runs east along W 29th Street."""
from art import ashlar, brick, glass, metal, room_window, warm

PLACE = dict(name="Ace Hotel New York", at=[-73.98826287, 40.74567249],
             angle=-29.01164, group="building", replace=[[0, 0, 5, 5]],
             frame=320, view=[-9, 5, 25, 19.14, 51, 150])

# Photogrammetric outline in the street frame. Split off the low east tail.
toe = (24.413, -16.117)
notch = (24.413, -1.81)
heel = (19.84, -16.117)
front = [(24.413, 10.87), (2.047, 10.868), (2.047, 13.255), (-23.416, 13.253),
         (-25.098, 13.638), (-26.309, 13.001), (-27.238, 12.238),
         (-27.68, 10.59), (-27.367, 9.295), (-26.405, 8.051), (-16.954, -16.765)]
rear = [(-4.02, -16.764), (-9.709, -1.996), (8.223, -1.994), (8.223, -14.395),
        (12.703, -14.394), (12.703, -16.118), heel, (19.84, -1.81), notch]
stone, cream, trim = ashlar("d6c2a4"), "eedabb", "b79c7e"
red, back = brick("90584c"), brick("a16e59")
iron, slate = metal("30373a"), metal("505865")
sills = [5.95, 9.45, 13.18, 16.95, 20.52, 24.09, 27.66, 31.23, 34.8, 38.55, 42.38]


def band(w, z, h, d, paint):
    w.box(w.length/2, z, w.length, d, h, paint, d*.42)


def sash(w, s, z, width, h, depth=.1, fine=True, pane=None):
    if pane is None:
        pane = room_window("395367", *w.pt(s, z))
    if w.model.detail and fine:
        w.panel(s, z-.08, width+.2, h+.2, "493b34", depth)
        w.panel(s, z+h*.49, width, .085, iron, depth+.085)
        w.panel(s, z-.14, width+.29, .105, cream, depth+.045)
    w.panel(s, z, width, h, pane, depth+.04)


def lobby(w, door):
    # Tall iron storefronts and transom lights below the channelled stone.
    band(w, .12, 4.85, .09, iron)
    step = w.length/6
    for j in range(6):
        s = (j+.5)*step
        if j == door:
            w.panel(s, .15, step-.6, 5.2, "382e29", .15)
            for sign in (-1, 1):
                w.box(s+sign*(step/2-.21), 0, .48, .48, 5.55, stone, .22)
                w.box(s+sign*(step/2-.21), 5.08, .72, .72, .5, cream, .29)
                sash(w, s+sign*.59, .2, 1.09, 2.96, .21)
            w.box(s, 5.55, step+.57, .88, .32, cream, .36)
            w.box(s, 3.55, step-.22, 3.2, .44, iron, 1.59)
            if w.model.detail:
                for k in range(13):
                    w.panel(s+(k-6)*.24, 3.66, .105, .1, warm("ffd58e"), 3.24)
                for sign in (-1, 1):
                    w.model.beam(w.pt(s+sign*1.35, 3.97, 2.86),
                                 w.pt(s+sign*1.35, 5.45, .38), .045, iron)
            continue
        w.panel(s, .39, step-.38, 3.01, glass("34464b"), .16)
        w.panel(s, 3.63, step-.38, 1.02, glass("736652"), .16)
        w.box(s-step/2+.09, 0, .25, .34, 5, stone if j == 0 else iron, .1)
        if w.model.detail:
            w.panel(s, .35, .105, 3.09, iron, .22)
            for k in range(-4, 5):
                w.panel(s+k*.34, 3.6, .056, 1.1, iron, .22)
            w.panel(s, 4.12, step-.32, .074, iron, .22)


def facade(w, door, paired=False):
    lobby(w, door)
    for z, h, d in [(8.35, .38, .52), (16.05, .26, .32), (37.8, .3, .36),
                    (41.46, .57, .48), (45.14, .36, .6)]:
        band(w, z, h, d, cream)
    detail = w.model.detail
    if detail:
        for z in [5.06, 5.59, 6.19, 6.79, 7.39, 8, 8.75, 16.41, 34.07, 37.52, 41.23, 44.87]:
            band(w, z, .092, .19, trim if z < 8 else stone)
    for s in (.32, w.length-.32):
        w.box(s, 8.76, .61, .22, 36.36, stone, .07)
    pitch = (w.length-3.9)/4
    for j in range(5):
        x = 1.95+j*pitch
        span = 3.08 if paired else 1.96
        w.panel(x, 8.72, span, 36.36, stone, .075)
        if detail:
            for sign in (-1, 1):
                p = x+sign*span/2
                w.box(p, 8.78, .23, .28, 7, cream, .15)
                w.box(p, 15.47, .46, .45, .48, stone, .2)
                w.panel(p, 16.45, .12, 21.13, cream, .125)
            for z in sills[2:]:
                w.panel(x, z-.94, span-.53, .61, trim, .12)
                w.panel(x, z-.85, span-.74, .42, "d9bfa1", .17)
                w.panel(x, z-.8, .39, .33, cream, .21)
            for z in (37.24, 40.86, 44.68):
                w.box(x, z, span+.19, .45, .21, cream, .21)
                w.box(x, z-.21, .35, .49, .36, stone, .23)
            w.model.tri(w.pt(x-span*.55, 44.9, .48), w.pt(x+span*.55, 44.9, .48),
                        w.pt(x, 45.47, .48), cream)
        for k,z in enumerate(sills):
            for offset in ((-.68, .68) if paired else (0,)):
                sash(w, x+offset, z, 1 if paired or not k else 1.21, 1.73 if not k else 2.21, .2)
        if not paired and j < 4:
            s = x+pitch/2
            if detail:
                w.panel(s, 8.98, 2.24, 6.72, stone, .057)
                w.panel(s, 9.18, 1.95, 6.32, red, .114)
            for k,z in enumerate(sills[:-1]):
                sash(w, s, z+.12, .53 if k else .74, 1.53, .17, False)


def build(m):
    ring = front+rear
    m.prism(ring, 0, 8.7, stone, cap=False)
    m.prism(ring, 8.7, 45.5, red, cap=slate)
    m.prism([heel, toe, notch, rear[-2]], 0, 9.2, back, cap="706968")
    facade(m.wall(*front[:2]), -1, True)
    facade(m.wall(*front[2:4]), 0)
    facade(m.wall(*front[9:]), 5)
    band(m.wall(*front[1:3]), 0, 45.5, .08, stone)

    # Three divided lights around the six facets of the oriel.
    for j in range(6):
        w = m.wall(front[j+3], front[j+4])
        w.panel(w.length/2, 8.7, w.length, 36.8, stone, .04)
        for z in (8.4, 16.05, 37.8, 41.52, 45.17):
            band(w, z, .31, .42, cream)
        band(w, 8.75, .71, .22, iron)
        if j in (0, 1, 4, 5):
            w.panel(w.length/2, .22, w.length-.09, 4.67, iron, .08)
            w.panel(w.length/2, .46, w.length-.23, 3, glass("34464b"), .13)
        if j in (1, 4):
            sash(w, w.length/2, 5.95, .72, 1.74)
        for k,z in enumerate(sills[1:]):
            pane = room_window("3e5566", -26, 10+j//2*2, z)
            sash(w, w.length-.32 if j%2 == 0 else .32, z+.12 if k == 0 else z,
                 .63, 2.17, .16, False, pane)
            if m.detail:
                w.panel(w.length/2, z-.79, w.length*.68, .43, trim, .105)
                w.panel(w.length/2, z-.7, w.length*.53, .26, cream, .16)
        if m.detail:
            for i in range(4):
                w.panel((i+.5)*w.length/4, 8.75, .083, .7, "887663", .25)
                w.panel((i+.5)*w.length/4, 41.87, .15, .47, cream, .17)

    # Rear light court and east lot line. Leave the south party wall blind.
    for a,b,n,start in [(rear[0],rear[1],5,1), (rear[1],rear[2],6,1),
                        (rear[2],rear[3],4,1), (rear[5],rear[6],2,1),
                        (rear[6],rear[7],4,2), (notch,front[0],3,5)]:
        w = m.wall(a,b)
        for j in range(n):
            for z in sills[start:]:
                sash(w, (j+.5)*w.length/n, z, 1.08, 2.03, .06, True)
        band(w, 45.07, .26, .24, trim)

    # Inset penthouse, steep metal skirts and the separate corner cap.
    upper = [(24.413, 8.38), (-21.26, 8.38), (-15.65,-4.56), (-20.85,-6.52),
             front[-1]] + rear
    m.prism(upper, 45.5, 49, back, cap="605c5b")
    for i,n in [(0,17),(1,5),(3,4)]:
        w = m.wall(upper[i],upper[i+1])
        band(w, 45.51, 3.34, .18, slate)
        band(w, 48.83, .26, .44, iron)
        for j in range(n):
            s = (j+.5)*w.length/n
            w.box(s, 45.62, 1.49, .44, 2.88, stone, .22)
            sash(w, s, 46, 1, 1.97, .47)
            if m.detail:
                w.box(s, 48.42, 1.81, .67, .18, cream, .29)
    m.column(-24.55, 10.32, 45.5, 3.05, .41, trim, 16)
    m.lathe(-24.55, 10.32, [(3.03,45.91),(2.72,46.53),(1.65,49.42),
                            (.72,51.21),(.25,51.55),(0,51.6)], metal("81aaa5"), 16)
    m.prism([(9.87,-14.395),(12.703,-14.394),(12.703,-16.118),(18.3,-16.117),
             (18.3,-10.75),(13.57,-10.75),(13.57,-7.56),(9.87,-7.56)],
            49, 51.8, back, cap="97816b")
    for x,y in [(-15,4),(-7.8,3.6)]:
        m.column(x,y,49,1.76,2.71,metal("99958b"),12)
        m.column(x,y,51.71,1.87,1.22,"c3bfb1",12,upper=.19)
        if m.detail:
            for z in (49.32,50.51,51.53):
                m.column(x,y,z,1.8,.1,iron,12)
    m.box(-2,.21,49,7,3.65,1.83,"716961")
    m.box(7,6.1,49,4.53,2.7,1.35,"bcb7a8")
    m.box(12,-4.13,49,4.54,6.33,1.41,metal("999b92"))
    for j in range(3):
        m.column(12,-6.1+2*j,50.42,.91,.16,iron,10)
        if m.detail:
            m.column(12,-6.1+2*j,50.58,.53,.09,"777b78",8)
    if m.detail:
        for j in range(10):
            m.box(-19+j*4.42,7.53,49,.67,.78,.55,"bdb9b0")
        for y in (1.1,1.64):
            m.beam((-18,y,49.29),(-5,y,49.29),.15,"c8bfb4")
