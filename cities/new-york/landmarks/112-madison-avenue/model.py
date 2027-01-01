"""Madison and East 30th. Local x runs out to Madison, y up the avenue."""
from art import brick, glass, metal, room_window, window
from math import sin, cos, pi

PLACE = dict(name="112 Madison Avenue", at=[-73.98517802, 40.74520384],
             angle=-28.98, group="building", view=[2, 2, 23, 19.28, 33, -114],
             replace=[[0, 0, 3, 3]])

X, Y = 14.448, 11.478
buff = brick("d3c4ac")
trim = "efdfc3"
shadow = "827669"
iron = metal("302e35")
patina = metal("49645b")
rear = brick("a4735d")


def boss(m, w, s, z, r, color):
    def point(i, radius):
        a = i*pi/5
        return w.pt(s+radius*cos(a), z+radius*sin(a), .265)
    for i in range(10):
        m.quad(point(i, r), point(i+1, r), point(i+1, r*.68), point(i, r*.68), color)


def frontage(m, w, bays, lights):
    pitch = (w.length-.96)/bays
    length = w.length
    # The third showroom floor and the tenth floor have rounded shoulders.
    def shoulders(s, z, width, radius, color, out):
        for sign in [-1, 1]:
            x = s+sign*width/2
            m.tri(w.pt(x, z, out), w.pt(x, z-radius, out),
                  w.pt(x-sign*radius, z, out), color)

    w.panel(length/2, 0, length, 12.55, iron, .025)
    for j in range(bays+1):
        s = .48+j*pitch
        w.box(s, 0, .98, .34, 1.57, "bbb4a8", .065)
        w.box(s, 1.57, .93, .32, 10.85, iron, .055)
        w.box(s, 12.55, .94, .28, 24.43, buff, .045)
        w.box(s, 37, 1.04, .34, 7.36, trim, .055)
        if m.detail:
            boss(m, w, s, 11.47, .39, "585052")
            boss(m, w, s, 36.26, .44, trim)
            for z in [35.51, 43.35]:
                w.box(s, z, 1.12, .39, .24, trim, .1)
                w.box(s, z+.24, 1.28, .44, .18, "d3b998", .12)

    for i in range(bays):
        s = .48+(i+.5)*pitch
        span = pitch-1.04
        for level, (z, h) in enumerate([(0.1, 3.87), (4.92, 2.85), (8.64, 2.89)]):
            service = not level and bays == 5 and i == 4
            entry = not level and bays == 3 and i == 0
            color = room_window("63585a", *w.pt(s, z))
            if not level:
                color = glass("272533") if service else (
                    window("976f4a") if i%2 == 1 else glass("76645b"))
            w.panel(s, z, span, h, color, .058)
            if level == 2:
                shoulders(s, z+h, span, .56, iron, .09)
            if m.detail:
                for k in range(1, lights):
                    w.panel(s+span*(k/lights-.5), z, .095, h, iron, .105)
                w.panel(s, z+h*.57, span, .095, iron, .11)
                if level:
                    w.box(s, z-.18, span+.06, .26, .15, "191c25", .075)
                    for k in range(8):
                        w.panel(s+span*((k+.5)/8-.5), z-.68, span/8-.07, .45, "413d41", .08)
                if entry or service:
                    w.panel(s, .05, 2.25, 2.92, iron, .125)
                    for dx in [-.51, .51]:
                        w.panel(s+dx, .16, .92, 2.62, glass("51494a"), .16)
                        w.panel(s+dx*.27, 1, .06, .69, "cab291", .19)
        if m.detail:
            w.box(s, 11.56, .25, .52, .78, iron, .12)

        for floor in range(9):
            z = 13.03+floor*3.49
            count = lights if floor < 7 else lights-1
            step = span/count
            for k in range(count):
                u = s+step*(k+.5-count/2)
                width = step-(.48 if floor >= 7 else .27)
                tint = ("53616a", "63747b", "465461")[(k+floor+i*2)%3]
                pane = room_window(tint, *w.pt(u, z))
                if floor == 8:
                    w.arch(u, z, width+.26, 2.86, trim, .06, 8)
                    w.arch(u, z, width, 2.65, pane, .094, 8)
                    if m.detail:
                        w.box(u, z+2.53, .24, .3, .41, "c4aa87", .07)
                else:
                    if m.detail:
                        w.panel(u, z-.07, width+.16, 2.54, "534e4b", .038)
                    w.panel(u, z, width, 2.32, pane, .075)
                if m.detail:
                    w.panel(u, z+1.02, width, .092, "272c32", .12)
            if floor == 6:
                shoulders(s, z+2.33, span, .54, trim, .14)
            if m.detail:
                w.box(s, z-.16, span+.09, .23, .13, shadow, .04)
                if floor < 8:
                    w.box(s, z+2.42, span+.1, .22, .22, trim, .035)
    for z, depth, h, color in [(12.23,.48,.32,iron), (36.8,.45,.27,trim),
                                (43.96,.59,.45,"364b43"), (44.38,.91,.65,patina),
                                (45.02,1.03,.24,"718576")]:
        w.box(length/2, z, length, depth, h, color, depth*.4)
    if m.detail:
        for j in range(2*bays*lights):
            w.box((j+.5)*length/(2*bays*lights), 43.72, .24, .56, .45, patina, .24)


def build(m):
    # The west end of the south wall stops two storeys below the main roof.
    plan = [(-X,-Y),(X,-Y),(X,Y),(-X,Y)]
    high = [(-9.39,-Y),(X,-Y),(X,Y),(-X,Y),(-X,-4.28),(-9.39,-4.28)]
    m.prism(plan, 0, 38.5, rear, cap=False)
    m.cap([(-X,-Y),(-9.39,-Y),(-9.39,-4.28),(-X,-4.28)], 38.5, "bdb7ae")
    m.prism(high, 38.5, 45.2, rear, cap="bdbab2")
    for a,b,n,l in [(plan[1],plan[2],3,4),(plan[2],plan[3],5,3)]:
        w = m.wall(a,b)
        w.panel(w.length/2, 12.4, w.length, 32.7, buff, .018)
        frontage(m,w,n,l)
    # Secondary masonry above the low rear abutment.
    west = m.wall(plan[3],plan[0])
    for j in range(5,12):
        for i in range(9 if j < 10 else 6):
            s,z = 1.47+2.43*i, 13.03+(j-3)*3.49
            west.panel(s,z,1.12,2.06,room_window("495259",*west.pt(s,z)),.06)
            if m.detail:
                west.panel(s,z+.93,1.14,.1,"382f2d",.1)
                west.box(s,z-.15,1.36,.25,.15,"ccb59d")
    for a,b in zip(high,high[1:]+high[:1]):
        w = m.wall(a,b)
        w.box(w.length/2,45.2,w.length,.23,.39,"c9bfb0",-.12)

    # Registered survey headhouses around the tank court.
    for x,y,b,d,h in [(-13.3,2.77,2.29,8.57,3),(-6.21,.1,3.96,10.22,4.1),
                      (3.02,-9.93,8.56,3.09,3.8)]:
        m.box(x,y,45.2,b,d,h,rear,top="797877",bottom=False)
        if m.detail:
            for k in (-1,1):
                m.box(x+k*(b/2-.09),y,45.2+h-.15,.2,d,.15,"d3c6b1")
    x,y = -10.07,.67
    for dx in (-1.15,1.15):
        for dy in (-1.15,1.15):
            m.box(x+dx,y+dy,45.2,.24,.24,2.16,iron)
    m.column(x,y,47.36,1.91,3.65,"94755c",16,cap=False)
    m.column(x,y,51.01,2.03,.87,"605c59",16,upper=.13)
    if m.detail:
        for z in [47.55,48.45,49.49,50.76]:
            m.column(x,y,z,1.96,.09,iron,16,cap=False)
    m.box(2.13,.2,45.2,3.32,7.6,.68,"766c62",top="988778")
    if m.detail:
        for j in range(8):
            m.box(2.13,-3.27+j,45.88,3.34,.086,.09,"c7b7a0")
    for i in range(3):
        for j in range(2):
            x,y = 7.1+i*1.95, -.95+2.5*j
            m.box(x,y,45.2,1.62,2.12,1.18,"a29e94",top="e0dace")
            if m.detail:
                m.column(x,y,46.38,.58,.09,"515659",10)
