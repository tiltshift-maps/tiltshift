"""Greenwich Street loft. Local x runs north along the facade."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="474 Greenwich Street", at=[-74.00962254, 40.72447546],
             angle=82.353334, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -5, 13, 19.7, 58, -102])

X, Y = 8.631, 11.642
buff = brick("c99a72")
stone = "dfb991"
iron = metal("343237")
wood = "a56132"
roof = "716d69"


def build(m):
    ring = [(-X, -Y), (X, -Y), (X, Y), (-X, Y)]
    m.prism(ring, 0, 24.67, buff, roof)
    front, north, back, _ = m.walls(ring)
    storefront(m, front)
    loft(m, front)
    for side in (-1, 1):
        escape(m, side)
    # Windows clear of the low adjoining shop and the Canal Street returns.
    for wall, centers in [(north, [2.2, 6.1, 10.1, 14, 18.2, 21.1]),
                          (back, [1.6, 3.4, 6, 7.8, 9.5, 11.3, 13.9, 15.7])]:
        for floor in range(5):
            for s in centers:
                if wall is north and (floor < 2 or (floor == 2 and s > 11)):
                    continue
                z = 5.66 + floor * 3.91
                pane = room_window("46515b", *wall.pt(s, z))
                wall.panel(s, z, 1.09, 2.14, pane, .045)
                if m.detail:
                    wall.panel(s, z-.07, 1.26, 2.28, "725543", .018)
                    wall.panel(s, z+1.04, 1.12, .08, iron, .075)
                    wall.box(s, z-.13, 1.33, .18, .13, stone, .06)
    rooftop(m)


def storefront(m, w):
    w.panel(X, 0, 17.18, 4.64, "30282a", .035)
    w.box(X, 4.57, 17.24, .41, .18, iron, .17)
    for i in range(7):
        s = X + (i-3)*2.41
        door = i in (3, 6)
        w.panel(s, .07, 2.04, 4.4, wood, .07)
        pane = room_window("405051", *w.pt(s, .71))
        for dx in (-.47, .47):
            w.panel(s+dx, .71, .83, 2.14, pane, .11)
            w.panel(s+dx, 3.07, .83, 1.24, glass("536163"), .11)
            if m.detail:
                w.panel(s+dx, .19, .77, .38, "804626", .12)
                w.box(s+dx, 2.9, .94, .18, .11, "c4874b", .11)
                if door:
                    w.box(s+dx*.37, .98, .053, .16, .58, stone, .17)
        if door:
            w.box(s, 0, 2.09, .53, .09, stone, .29)
        if m.detail:
            for dx in (-1.10, 1.10):
                w.box(s+dx, .11, .12, .23, 4.35, iron, .12)
                w.box(s+dx, 4.29, .16, .28, .15, "685246", .16)


def loft(m, w):
    for i in range(5):
        s = X + (i-2)*4.17
        w.box(s, 5.04, .53, .19, 19.57, brick("d3a67c"), .075)
        if m.detail:
            for z in (6.3, 14.55):
                for dx in (-.15, 0, .15):
                    w.panel(s+dx, z, .065, 1.15, "a57553", .20)
                w.box(s, z+1.18, .62, .32, .19, stone, .11)
    for z, h, d, color in [(8.57,.38,.21,stone), (16.04,.21,.26,"aa7851"),
                            (16.31,.24,.39,stone), (23.79,.13,.27,stone)]:
        w.box(X, z, 17.25, d+.05, h, color, (d-.05)/2)
    if m.detail:
        for i in range(44):
            w.box(.24+i*.39, 15.87, .19, .27, .16, stone, .09)
            w.panel(.24+i*.39, 8.66, .19, .21, "b47e56", .24)
    for pier in range(4):
        mid = X + (pier-1.5)*4.17
        for j in (-1, 1):
            s = mid+j*.86
            for level in range(5):
                if level == 0 and pier == 2 and j == -1:
                    continue
                z = 5.48 + level*3.91 - (.27 if level == 4 else 0)
                pane = room_window(("465365", "53616b", "404553")[int(s+level)%3],
                                   *w.pt(s, z))
                if level == 4:
                    w.arch(s,z,1.53,2.56,"76503a",.034,8)
                    w.arch(s,z+.07,1.34,2.35,pane,.076,8)
                    if m.detail:
                        def arc(k, r):
                            a = k*pi/10
                            return w.pt(s+r*cos(a), z+1.75+r*sin(a), .133)
                        for k in range(10):
                            m.quad(arc(k,.75), arc(k,.86), arc(k+1,.86),
                                   arc(k+1,.75), stone)
                else:
                    w.panel(s,z,1.51,2.37,"6d4b39",.035)
                    w.panel(s,z+.08,1.32,2.21,pane,.076)
                    if m.detail:
                        w.box(s,z+2.37,1.68,.19,.19,stone,.076)
                if m.detail:
                    w.box(s,z-.09,1.61,.22,.105,"ae8060",.089)
                    w.panel(s,z+1.21,1.38,.092,iron,.108)
                    if level == 4:
                        w.panel(s,z+1.68,1.4,.085,iron,.108)
        # Recessed parapet tablets
        for i in range(4):
            s = mid + (i-1.5)*.82
            w.panel(s,23.94,.61,.52,"ae7954",.04)
            if m.detail:
                w.panel(s,23.97,.54,.39,stone,.08)


def escape(m, side):
    x = side*6.25
    for floor in range(5):
        z = 5.12 + floor*3.91
        m.box(x,-Y-.59,z,3.68,1.24,.105,iron)
        for h in (.55,1.08):
            m.box(x,-Y-1.17,z+h,3.64,.064,.064,iron)
        for k in range(5):
            m.box(x+(k-2)*.89,-Y-1.17,z+.09,.056,.056,1,iron)
        for sign in (-1, 1):
            end = x+sign*1.78
            m.box(end,-Y-.59,z+1.08,.061,1.15,.064,iron)
            if m.detail:
                m.beam((end,-Y,z-.8),(end,-Y-1.1,z),.046,iron,4)
                for k in range(2):
                    a = x+sign*k*.89
                    b = a+sign*.89
                    for p,q in [(a,b),(b,a)]:
                        m.wire((p,-Y-1.19,z+.1),(q,-Y-1.19,z+1.08),.022,iron)
        if floor == 4:
            for dx in (-.23,.23):
                m.box(x+dx,-Y-.19,z,.065,.065,4.91,iron)
            if m.detail:
                for k in range(15):
                    m.box(x,-Y-.19,z+.35*k,.44,.06,.048,iron)
            continue
        for y in (-Y-.41,-Y-1.01):
            m.beam((x-side*1.34,y,z+.1),(x+side*1.34,y,z+3.94),.078,iron,4)
        if m.detail:
            for k in range(1,16):
                m.box(x+side*2.68*(k/16-.5),-Y-.71,z+.08+3.85*k/16,
                      .21,.65,.047,iron)


def rooftop(m):
    # Surveyed elevator overrun, flush to the street elevation.
    m.box(1.19,-Y+2.30,24.67,2.84,4.6,4.31,buff)
    m.box(1.19,-Y+2.30,28.98,3,4.79,.22,metal("534c46"))
    for side in (-1,1):
        m.box(side*8.50,0,24.67,.25,23.28,.47,buff,top=stone)
    m.box(0,11.5,24.67,16.74,.27,.47,buff,top=stone)
    for x,w in [(-4.29,8.04),(5.48,5.7)]:
        m.box(x,-11.51,24.67,w,.26,.79,buff,top=stone)
    for x,y,w,d in [(-4.9,-5.3,5.6,8),(5.3,-6.9,4.6,6.8),(4.8,7.5,6,6)]:
        m.box(x,y,24.67,w,d,.18,"947969")
        if m.detail:
            for k in range(1,10):
                m.box(x,y+d*(k/10-.5),24.85,w-.12,.045,.03,"755e51")
    for x,y in [(1.75,1),(-3.6,2.6)]:
        m.box(x,y,24.67,3.75,1.72,.59,"544f4c")
        m.box(x,y,25.26,3.58,1.54,.14,glass("66808c"))
        if m.detail:
            for k in range(5):
                m.box(x+(k-2)*.7,y,25.4,.075,1.51,.07,iron)
    for x,y,n in [(-6.72,7,3),(-4.74,7,3),(4.9,-.96,4)]:
        m.box(x,y,24.67,1.6,n*1.16,.23,iron)
        for i in range(n):
            cy = y+(i-(n-1)/2)*1.16
            m.box(x,cy,24.90,1.16,.95,.74,"b5afa4")
            if m.detail:
                m.column(x,cy,25.64,.36,.076,iron,10)
