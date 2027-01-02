"""76 Madison, southwest corner of East 28th."""
from art import brick, metal, glass, room_window

PLACE = dict(name="76 Madison Avenue", at=[-73.9860556, 40.74399698],
             group="building", angle=-29.41077, view=[0, 0, 29, 19.20, 48, -124],
             frame=320, detail=55, replace=[[0, 0, 3, 3]])

X, Y = 14.932, 7.7696
lime, ivory, shadow = "e6dbcb", "fff2db", "ad9986"
iron, zinc = metal("38383b"), metal("878785")
clay = brick("c9b9a8")


def frontage(m, wall, avenue):
    mid = wall.length / 2
    # Each elevation has a different spacing of masonry piers.
    groups = ([(-5.55, 1), (0, 4), (5.55, 1)] if avenue else
              [(-11.8, 2), (-5.98, 3), (0, 3), (5.98, 3), (11.8, 2)])
    def belt(z, h, d, color):
        wall.box(mid+(d/4 if avenue else -d/4), z, mid*2+d/2, d+.04, h, color, d/2-.02)

    belt(0, .64, .1, shadow)
    belt(9.0, .46, .34, lime)
    belt(13.02, .42, .28, ivory)
    belt(38.98, .4, .32, lime)
    belt(46.41, .36, .4, lime)
    belt(47.06, .32, .69, ivory)
    if m.detail:
        for z in (8.79, 12.88, 38.85, 46.28):
            belt(z, .13, .23, shadow)
        for z in (9.49, 39.46, 46.83):
            belt(z, .13, .46, ivory)
        n = round(mid*2/.57)
        for j in range(n):
            wall.box((j+.5)*mid*2/n, 46.78, .23, .45, .27, lime, .28)
            wall.panel((j+.5)*mid*2/n, 9.3, .22, .22, shadow, .36)

    for c, count in groups:
        s = mid+c
        end = abs(c) > (5 if avenue else 10)
        width = (1.72 if avenue else 3.26) if end else (6.42 if avenue else 4.58)
        wall.panel(s, 9.68, width+.18, 3.04, iron)
        for j in range(count):
            u = s+(j-(count-1)/2)*width/count
            wall.panel(u, 9.8, width/count-.13, 2.78,
                       room_window("616975", *wall.pt(u, 9.8)), .075)
        if m.detail:
            wall.panel(s, 11.65, width, .09, iron, .12)

        portal = end and (avenue or c < 0)
        if portal:
            wall.panel(s, .06, 2.34, 4.27, iron, .13)
            wall.panel(s, 4.56, 1.44, 3.6, iron)
            wall.panel(s, 4.7, 1.22, 3.36, glass("52606b"), .08)
            for sign in (-1, 1):
                wall.panel(s+sign*.5, .2, .89, 3.46, glass("384c54"), .18)
                wall.box(s+sign*1.32, 0, .31, .32, 4.47, lime, .13)
            wall.box(s, 4.2, 3.45, .52, .25, ivory, .21)
            m.tri(wall.pt(s-1.8, 4.45, .25), wall.pt(s+1.8, 4.45, .25),
                  wall.pt(s, 5.32, .25), shadow)
            if m.detail:
                for sign in (-1, 1):
                    m.beam(wall.pt(s+sign*1.82, 4.45, .33), wall.pt(s, 5.32, .33),
                           .15, ivory, 4)
                wall.box(s, 4, 2.43, .77, .15, iron, .41)
                wall.box(s, 3.71, 2.43, .11, .31, iron, .76)
                wall.box(s, 4.44, .68, .34, .49, lime, .29)
        else:
            wall.panel(s, .45, width+.22, 7.98, iron, .13)
            for j in range(count):
                u = s+(j-(count-1)/2)*width/count
                for z,h in ((.63, 3.36), (5.27, 2.99)):
                    wall.panel(u, z, width/count-.13, h, glass("577079"), .17)
                wall.panel(u, 4.19, width/count-.13, .88, "92b6b6", .17)
            if m.detail:
                for j in range(5):
                    wall.panel(s, 7.6+j*.14, width, .063, iron, .21)

        pitch = 1.68 if avenue else 1.61
        for j in range(count):
            u = s+(j-(count-1)/2)*pitch
            w = 1.78 if avenue and end else 1.27
            for level in range(9):
                z = 13.87 + level*3.69
                pane = room_window(("465463", "59646a", "4d5760")[(level+j)%3],
                                   *wall.pt(u, z))
                wall.panel(u, z, w, 2.72, iron)
                wall.panel(u, z+.12, w-.19, 2.47, pane, .081)
                if m.detail:
                    wall.panel(u, z+1.25, w, .1, iron, .128)
                    wall.panel(u, z+2.5, w, .22, iron, .124)
                    wall.box(u, z-.15, w+.24, .26, .16, ivory, .09)
                    wall.panel(u, z+2.73, w+.24, .21, lime)
                    wall.panel(u, z-.41, .38, .24, lime)
    # Projecting consoles flank the bays of the two-storey crown.
    for offset in ([-7.24,-3.95,3.95,7.24] if avenue else
                   [-14.4,-8.98,-2.99,2.99,8.98,14.4]):
        s = mid+offset
        wall.box(s, 39.4, .52, .25, 6.9, lime, .1)
        wall.box(s, 38.33, .78, .52, 1.26, ivory, .23)
        if m.detail:
            for k in range(8):
                wall.box(s, 42+k*.53, .37, .15, .32, ivory, .26)
            for z,w in ((37.86,.38),(38.08,.57),(39.24,.96),(46.1,.92)):
                wall.box(s, z, w, .63, .24, lime, .25)


def build(m):
    b,c,d = (X,-Y),(X,Y),(-X,Y)
    # Follow 3/0_1/147, including both bends and the short return
    # behind the original 28th Street pier. Snap to the 5 mm mesh grid.
    south = (-14.400, -Y)
    low = (-14.395, -5.89)
    bend = (-14.390, -2.535)
    split = (-14.365, .87)
    high = (-14.345, 3.88)
    end = (-14.390, 7.01)
    street = [d, (-X, 7.01), end, high, split]
    plan = [south, b, c, *street, bend, low]
    m.prism(plan, 0, 13.25, lime, cap=False)
    m.prism(plan, 13.25, 42.3, clay, cap="88827a")
    m.prism([(-12.43,-Y), b,c,*street,bend,low,(-12.43,-5.89)],
            42.3, 47.3, clay, cap="a99d91")
    frontage(m, m.wall(b,c), True)
    frontage(m, m.wall(c,d), False)

    # Registered CityGML in local axes, with shared edges snapped together.
    m.prism([split,(-12.85,.87),(-12.85,3.47),(-10.44,3.47),
             (-10.44,Y),*street[:-1]],47.3,51.4,clay,cap=zinc)
    m.prism([low,(-12.43,-5.89),(-12.43,-Y),(8.69,-Y),
             (8.69,-5.56),(11.66,-5.56),(11.66,-1.05),
             (9.15,-1.05),(9.15,1.09),(-.95,1.09),(-.95,3.47),
             (-12.85,3.47),(-12.85,.87),split,bend],47.3,54.5,
            "c1b5a6",cap="bba48b")
    m.prism([(-.95,1.09),(9.15,1.09),(9.15,-1.05),(10.8,-1.05),
             (10.8,2.8),(-.95,2.8)],47.3,52.3,iron,cap=zinc)
    m.box(6.46,-1.63,54.5,4.3,5.46,3.1,zinc)
    m.box(-8.36,-6.42,54.5,6.14,2.68,3.1,"968c80")
    m.prism([low,(-11.65,-5.89),(-11.65,-.075),(-14.37,-.075),bend],
            54.5,62.1,"ada598")
    for p,q,z,n in [((10.8,2.8),(-.95,2.8),47.3,7),
                    ((-.95,3.47),(-12.85,3.47),47.3,7),
                    ((9.15,1.09),(-.95,1.09),52.3,6),
                    ((11.66,-5.56),(11.66,-1.05),47.3,3)]:
        wall=m.wall(p,q)
        for j in range(n):
            u=(j+.5)*wall.length/n
            for sill in ([z+.45,z+3.89] if n==3 or p[1]==3.47 else [z+.29]):
                wall.panel(u,sill,wall.length/n-.22,1.68 if z>50 else 2.65,
                           room_window("455864", *wall.pt(u,sill)), .065)
    for p,q,z in [(b,c,47.3),(c,(-10.44,Y),47.3),
                  ((-.95,3.47),(-12.85,3.47),54.5)]:
        wall=m.wall(p,q)
        wall.box(wall.length/2,z,wall.length,.18,.82,lime,-.1)
    for x in (-11,-9,-7,-5,-3):
        m.box(x,2.69,54.5,1.38,.72,.48,"806e59")
        m.box(x,2.69,54.98,1.24,.61,.59,"667745")
    if m.detail:
        for x in (-3,-1,1,3):
            m.box(x,-6.54,54.5,1.52,1.62,1.06,zinc)
            m.column(x,-6.54,55.56,.58,.09,iron,10)
        for j in range(7):
            m.box(6.46,-4+j*.74,57.6,4.27,.09,.12,"c2bbb0")
        for j in range(8):
            m.box(-13.01,-.05,59+j*.22,2.44,.13,.12,iron)
