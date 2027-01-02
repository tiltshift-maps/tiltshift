"""9 N Moore. Local south is the storefront, west is the wall against No. 11."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="9 North Moore Street", at=[-74.00632528, 40.71993219],
             angle=-8.35, group="building", replace=[[0, 0, 2, 3]],
             view=[0, -9.8, 12, 20.05, 52, 2], frame=345)

F = -11.16
buff = brick("c18e68")
side = brick("a97859")
cream = "e9dbb5"
stone = "cfb792"
iron = metal("37383b")
roof = "bcb6aa"


def build(m):
    # Preserve the neighbor's projecting belt at the west corner.
    for low, high, west in [(0, 7.55, -3.375), (7.55, 8.21, -3.22),
                            (8.21, 21.8, -3.375)]:
        ring = [(west, F), (3.375, F), (3.375, 10.235), (-3.37, 10.25),
                (-3.37, 6.47), (-3.375, -10.73)]
        if west > -3.3:
            ring.append((west, -10.73))
        m.prism(ring, low, high, side, cap=roof, bottom=low == 8.21)

    # Thin party wall packing behind the street edge up to the two east roofs.
    for y, end, width, z in [(F+.06, 4.81, .255, 16.4), (4.81, 10.23, .245, 9.6)]:
        m.box(3.375+width/2, (y+end)/2, 0, width, end-y, z, side)

    def front(x, z, w, h, color, out, depth=.05):
        assert min(w, h, depth) > 0
        m.box(x, F-out+depth/2, z, w, depth, h, color)

    def pane(x, z, w, h, color, out):
        assert min(w, h) > 0
        a, b, y = x-w/2, x+w/2, F-out
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), color)

    # Tall fluted shop frame. Separate black apartment entry on the left.
    front(0, 0, 5.62, 4.06, "d4c39d", .075, .09)
    front(-2.08, 0, 1.42, 3.98, iron, .11)
    for x, w, n, sill in [(-2.08, 1.17, 2, .39), (.03, 2.37, 4, 1.01),
                           (2.06, 1.38, 3, 1.09)]:
        tint = iron if x < -1 else cream
        pane(x, 3.19, w, .62, glass("758283"), .12)
        front(x, 3.02, w+.09, .12, tint, .175, .115)
        for i in range(n):
            u = x+w*((i+.5)/n-.5)
            pane(u, sill, w/n-.085, 2.94-sill, glass("34454b" if i%3 else "566469"), .13)
            if m.detail:
                for j in range(1, 4):
                    pane(u, sill+j*(2.94-sill)/4, w/n-.08, .03, tint, .145)
                pane(u, .28, w/n-.15, sill-.32, "ab9879" if x > -1 else "292929", .14)
        if m.detail:
            for i in range(n+1):
                front(x-w/2+i*w/n, sill-.05, .065, 3.03-sill, tint, .16, .095)
    for x in (-2.88, -1.31, 1.36, 2.86):
        front(x, 0, .19, 4.05, cream, .235, .26)
        for z, h in [(0,.29), (3.76,.27)]:
            front(x, z, .255, h, stone, .28, .16)
        if m.detail:
            for dx in (-.045, .045):
                front(x+dx, .39, .026, 3.25, "c9b68f", .255)
    front(.03, .92, 2.5, .09, cream, .21, .18)
    front(0, 4.04, 6.65, .22, stone, .24, .28)
    front(0, 4.26, 6.7, .085, iron, .29, .32)
    if m.detail:
        for i in range(-4, 5):
            m.beam((i*.71,F-.23,4.15), (i*.71,F-.305,4.15), .08, cream, 8)
        front(3.15, 1.4, .37, .43, "ac4139", .085, .09)
        front(.56, .45, .74, .32, iron, .12)
        for i in range(4):
            pane(.56, .48+i*.075, .67, .023, "9a9590", .14)
        for x in (1.94, -1.97):
            front(x, .95, .04, .3, metal("c0a877"), .205, .15)

    # Paired bays and recessed diaper panels under continuous stone heads.
    front(.08, 4.36, 6.54, 17.44, buff, .03, .045)
    for x in (-3.01, 0, 3.01):
        front(x, 4.37, .39, 13.45, buff, .15, .17)
        front(x, 17.43, .46, .29, stone, .19, .18)
    for floor in range(4):
        z = 4.88+3.27*floor
        for x in (-1.505, 1.505):
            front(x, z-.13, 2.62, .13, stone, .195, .21)
            front(x, z+2.17, 2.62, .265, stone, .13, .155)
            if floor < 3:
                pane(x, z+2.46, 2.59, .66, brick("996344"), .05)
                if m.detail:
                    for row in range(5):
                        for i in range(10):
                            pane(x-1.21+i*.25+.125*(row%2), z+2.475+.13*row,
                                 .12, .102, "d3a277", .067)
            for u in (x-.735, x+.735):
                front(u, z, 1.045, 2.17, cream, .083, .075)
                pane(u, z+.075, .91, 2.015, room_window("516975",u,F,z), .092)
                front(u, z+1.05, .96, .072, cream, .119, .055)
                if m.detail:
                    front(u, z+2.085, 1.06, .077, "a28967", .116)
                    if floor == 1:
                        for dx in (-.39,.39):
                            front(u+dx, z-.045, .026, .31, iron, .225, .075)
                        front(u, z+.17, .86, .028, iron, .23)
    for z,w,h,d in [(17.78,6.66,.25,.18),(18.03,6.71,.105,.26),
                    (18.135,6.51,.17,.155),(18.305,6.6,.09,.235)]:
        front(0,z,w,h,stone if d>.17 else buff,d,d+.02)

    # Five round-headed sashes with concentric moulded archivolts.
    for i in range(5):
        x = (i-2)*1.18
        z, spring = 18.41, 19.94
        light = room_window("61808a",x,F,z)
        front(x,z,.84,spring-z,cream,.079,.065)
        pane(x,z+.035,.714,spring-z-.035,light,.092)
        front(x,19.16,.78,.065,cream,.117)
        n = 12 if m.detail else 6
        for j in range(n):
            def point(t,r,d):
                return (x+r*cos(t*pi/n),F-d,spring+r*sin(t*pi/n))
            m.tri((x,F-.092,spring),point(j,.357,.092),point(j+1,.357,.092),light)
            for r,R,d,color in [(.357,.42,.092,cream),(.42,.545,.115,"b37e54"),
                                (.545,.59,.145,stone)]:
                m.quad(point(j,r,d),point(j,R,d),point(j+1,R,d),point(j+1,r,d),color)
                if m.detail:
                    m.quad(point(j,R,d),point(j,R,.025),point(j+1,R,.025),point(j+1,R,d),color)
    front(0,20.62,5.88,.39,brick("945d41"),.075,.085)
    if m.detail:
        for j in range(3):
            for i in range(23):
                pane(-2.81+i*.25+.125*(j%2),20.64+j*.12,.13,.1,"dfb883",.091)
    front(0,21.02,6.08,.69,brick("d5b694"),.105,.12)
    front(0,21.71,6.72,.55,buff,.16,.39)
    front(0,22.26,6.74,.12,stone,.21,.49)

    # Registered survey tiers. High dogleg along the west and a darker east block.
    m.box(0,5.785,21.8,6.74,8.89,.4,side,top=roof)
    m.prism([(-3.37,-7.93),(-.27,-7.93),(-.27,-5.13),(-.76,-5.13),
             (-.76,5.67),(-3.37,5.67)],21.8,27.215,brick("a48b72"),cap="cdc7ba")
    m.box(1.305,.93,21.8,4.13,4.36,3.3,"706865",top="534f50")
    m.box(-2.065,-1.13,27.215,2.61,13.6,.12,"dfd9c8")
    m.box(-.515,-6.53,27.215,.49,2.8,.12,"dfd9c8")
    for x in (-3.27,3.27):
        m.box(x,-.38,21.8,.18,21.18,.77,side,top=stone)
    m.box(0,10.13,22.2,6.37,.17,.44,side,top=stone)
    for i in range(4):
        x = (i-1.5)*1.42
        m.box(x,10.255,18.36,1.06,.075,2.29,stone)
        m.box(x,10.3,18.45,.9,.035,2.1,room_window("485963",x,10.25,18.45))
        m.box(x,10.33,19.46,.97,.04,.08,cream)
    for x,y,z in [(-1.48,-9.35,21.8),(2.1,6.46,22.2),(-1.52,7.54,22.2)]:
        m.box(x,y,z,1.42,1.52,.23,iron)
        m.box(x,y,z+.23,1.26,1.36,.67,metal("908f88"))
        m.column(x,y,z+.9,.48,.09,iron,12)
        if m.detail:
            m.column(x,y,z+.99,.17,.06,metal("afaea3"),8)
            for j in range(-3,4):
                m.box(x+j*.107,y,z+.99,.026,.7,.03,"797e79")
    for x in (-2.46,-1.65):
        m.box(x,-1.2,27.335,.12,11,.065,"b5aea1")
    if m.detail:
        for x in (.52,2.1):
            m.box(x,.93,25.1,.055,4.32,.04,"84807d")
