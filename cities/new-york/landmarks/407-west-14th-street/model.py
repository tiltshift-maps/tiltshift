"""407 W 14th. Local -Y faces the street, +X points toward 405."""
from art import brick, glass, metal, room_window

PLACE = dict(name="407 West 14th Street", at=[-74.00585063, 40.74149953],
             angle=-29.145286, group="building", view=[0, -15, 10, 20.65, 43, 34],
             detail=52, replace=[[0, 0, 3, 5]])

W = 6.973
F = -17.6914
stone = "f8f3e7"
render = "d1bda1"
iron = metal("393b42")
zinc = metal("939895")
roof = "686668"
masonry = brick("956556")


def build(m):
    def box(x, y, z, w, d, h, tint):
        assert min(w, d, h) > 0
        m.box(x, y, z, w, d, h, tint)

    def front(x, z, w, h, tint, depth=.18, out=0):
        box(x, F - out + depth/2, z, w, depth, h, tint)

    # Full-depth base with a lower service wing and a shallow facade reveal.
    # Behind 409, the surviving taller survey wall turns into the wing.
    # Keep the return on the inside of both edges on the 5 mm mesh grid.
    jog = [(-2.920, 17.693), (-2.910, 13.915), (-W/2, 13.915)]

    def wing(start):
        return [(-W/2, start), (W/2, start), (W/2, 17.693)] + jog

    m.prism(wing(F+.14), 0, 10.2, masonry, cap=False)
    box(0, (6+F+.14)/2, 10.2, W, 6-F-.14, 6.8, masonry)
    m.prism(wing(6), 10.2, 10.29, "aba399")
    box(0, -5.775, 17, W, 23.55, .08, roof)

    # Three glazed storefront lights and exposed masonry in the fourth.
    front(2.285, 0, 2.33, 5.25, brick("866f5f"), .12, -.07)
    for x in (-2.61, -1.14, .33):
        for z, h in ((.08, 2.19), (2.58, 1.18), (3.91, 1.30)):
            front(x, z, 1.45, h, room_window("42545d", x, F, z), .12, -.065)
    for x in (-3.37, -1.875, -.405, 1.10, 3.36):
        wide = x in (-3.37, 1.10, 3.36)
        front(x, 0, .22 if wide else .115, 5.28, iron, .23, .065)
        if m.detail and wide:
            for z in (.06, 2.34, 5.02):
                front(x, z, .23, .16, metal("51535a"), .10, .12)
    for z, h, out in ((2.26,.33,.09),(3.75,.17,.08),(5.2,.31,.13),(5.51,.14,.29)):
        front(0, z, W, h, iron, out+.16, out)
    front(-1.13, 0, 4.37, .1, iron, .21, .04)
    if m.detail:
        for x in (-2.61, -1.14, .33):
            front(x, .1, .055, 2.16, iron, .12, .028)
            front(x, 4.55, 1.34, .04, iron, .09, 0)
        for x in (.18,.48):
            front(x, .82, .04, .55, zinc, .2, .125)

    # Three blind arches above the infilled eastern part of the storefront.
    for level, z in enumerate((5.95, 9.32, 12.69)):
        front(0, z-.30, W, .30, render)
        for x, width in ((-3.09325,.7865),(-1.06,.96),(1.06,.96),(3.09325,.7865)):
            front(x, z, width, 2.18, render)
        front(0, z+2.18, W, .89, render)
        for x in (-2.12, 0, 2.12):
            blind = x > 1
            pane = "c6b299" if blind else room_window("506674", x, F, z)
            front(x, z, 1.18, 2.18, pane, .115, -.075)
            front(x, z-.1, 1.36, .11, stone, .31, .135)
            if not blind:
                for dz in (0, 1.03, 2.07):
                    front(x, z+dz, 1.16, .085, iron, .075, -.032)
                for side in (-1,1):
                    front(x+.54*side, z+.085, .08, 1.985, iron, .075, -.032)
                    if m.detail:
                        front(x+.17*side, z+.085, .033, 1.985, zinc, .045, -.057)
                if m.detail:
                    for dz in (.55, 1.59):
                        front(x, z+dz, 1, .033, zinc, .045, -.057)
            # Segmental stone hood with dropped ends and proud central key.
            count = 8 if m.detail else 4
            def arch(i, upper):
                t = 2*i/count-1
                return (x+t*(.75 if upper else .59), z+2.17+.23*upper-.15*t*t)
            for i in range(count):
                a,b,c,d = arch(i,False),arch(i+1,False),arch(i+1,True),arch(i,True)
                def point(p, y):
                    return p[0], F+y, p[1]
                m.quad(*(point(p,-.1) for p in (a,b,c,d)), stone)
                for p,q in ((a,b),(c,d)):
                    m.quad(point(q,-.1),point(p,-.1),point(p,.1),point(q,.1),stone)
            for side in (-1,1):
                front(x+.67*side, z+1.84, .16, .4, stone, .2, .12)
            front(x, z+2.14, .245, .35, "fffaf0", .23, .155)

    # Run of paired mouldings and tapered brackets shared visually with 409.
    front(0, 15.76, W, 1.24, "c6b9a3")
    for z,h,out in ((15.81,.09,.12),(15.96,.12,.21),(16.73,.15,.35),(16.88,.12,.49)):
        front(0, z, W, h, stone, out+.16, out)
    for i in range(9):
        x = (i-4)*.78
        front(x,16.08,.16,.65,stone,.34,.21)
        if m.detail:
            front(x,16.41,.20,.22,stone,.38,.285)
            front(x,16.63,.26,.1,"ede3d3",.45,.36)
            if i < 8:
                front(x+.39,16.24,.43,.31,"ac9e8c",.1,.045)
                front(x+.39,16.28,.35,.23,"dacdb8",.09,.07)

    # Copings, raised street-end enclosure, duct runs and service plant.
    for x in (-3.395,3.395):
        box(x,-5.775,17.08,.18,23.55,.29,"ccc0ac")
    box(3.395,11.846,10.29,.18,11.69,.27,"bda997")
    coping = [(-W/2,6), (-W/2+.18,6), (-W/2+.18,13.735),
              (-2.730,13.735), (-2.740,17.693)] + jog
    m.prism(coping, 10.29, 10.56, "bda997")
    box(1.59,-15.83,17.08,3.32,3.55,2.06,render)
    box(1.59,-15.83,19.14,3.42,3.63,.13,stone)
    box(1.59,-15.83,19.27,2.17,2.22,.08,roof)
    for x,y,z,length in ((-2.56,-7,17.08,16),(2.64,-4,17.08,15),(-2.33,11.65,10.29,10)):
        box(x,y,z,.64,length,.58,zinc)
        if m.detail:
            for j in range(int(length/2)):
                box(x,y-length/2+1+j*2,z+.58,.68,.09,.055,iron)
    for x,y,z,n in ((.5,-10.5,17.08,2),(-.78,-4,17.08,3),(.47,2.74,17.08,2),
                    (-.34,9.4,10.29,2),(1.35,14,10.29,2)):
        box(x,y,z,2.1,n*1.55,.24,iron)
        box(x,y,z+.24,1.95,n*1.55-.14,1.03,"c9c6b8")
        for j in range(n):
            cy = y+(j-(n-1)/2)*1.55
            m.column(x,cy,z+1.27,.58,.1,iron,12 if m.detail else 6)
            if m.detail:
                m.column(x,cy,z+1.37,.36,.055,zinc,10)
                for k in (-.18,.18):
                    box(x+k,cy,z+1.425,.06,.88,.04,iron)
    for x in (-1.7,0,1.7):
        for z in (2,5.3,8.3):
            box(x,17.67,z,.95,.11,1.36,room_window("485763",x,17.69,z))
            if m.detail:
                box(x,17.72,z-.09,1.14,.23,.09,"b59d84")
                box(x,17.735,z+.67,.94,.06,.06,iron)
