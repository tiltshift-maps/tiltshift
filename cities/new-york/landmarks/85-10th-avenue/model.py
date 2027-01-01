"""85 Tenth Avenue. Local X follows West 15th toward Tenth."""
from math import atan2, cos, sin
from art import brick, glass, metal, room_window, circle

PLACE = dict(name="85 Tenth Avenue", at=[-74.00797302, 40.74338964],
             angle=-28.950288, group="building", replace=[[0, 0, 6, 6]],
             view=[-3, -2, 27, 18.23, 62, -5])

# Collinear survey points on the four street walls omitted.
PLAN = [(-21.685, -33.0225), (34.195, -33.0225),
        (34.1988, 29.3893), (-45.3308, 29.3891)]
STONE = "e5d4b8"
IRON = metal("383339")
COPPER = brick("ba654b")
SILL = "c59b7c"


def street(m, w, side, n):
    pitch = w.length/n
    mid = w.length/2
    w.box(mid, 10.2, w.length+.38, .65, .34, STONE)
    w.box(mid, 46.25, w.length+.25, .48, .55, STONE)
    if m.detail:
        for z in (10, 46.05, 52.55):
            w.box(mid, z, w.length+.16, .42, .14, SILL)
        for k in range(1, 13):
            w.panel(mid, .35+k*.74, w.length, .085, "763f34", .035)
        w.panel(mid, .05, w.length, .45, "ab9787")
    # Deep uninterrupted brick ribs, with a narrow return at each corner.
    for i in range(n+1):
        width = 1.44 if 0 < i < n else .84
        x = i*pitch + (.42 if i == 0 else -.42 if i == n else 0)
        w.box(x, 10.54, width, .28, 42.55, COPPER, .06)
        if m.detail:
            w.panel(x, 13.15, width, .14, STONE, .23)
    for i in range(n):
        x = (i+.5)*pitch
        width = pitch-1.98
        if side == 1 and i == 4:
            # Double glass portal immediately south of the bridge.
            w.panel(x, .04, pitch+.86, 10.05, IRON, .11)
            w.panel(x, .08, pitch+.72, 6.5, glass("374953"), .15)
            w.box(x, 6.55, pitch+.9, 2.15, .24, IRON, .97)
            for dx in (-3.28,-1.7,0,1.7,3.28):
                w.panel(x+dx, 0, .16, 6.5, IRON, .21)
            w.panel(x, 3.6, pitch+.82, .22, IRON, .21)
            if m.detail:
                for j in range(16):
                    w.panel(x+(j-7.5)*.44, 6.9, .055, 3, "66524b", .19)
        elif side == 1 and i == 5:
            w.panel(x, 18.7, pitch, 1.1, IRON, .08)
        elif side == 0 and i == 3:
            w.arch(x, .05, 4.1, 6.6, STONE)
            w.arch(x, .05, 3.55, 6.3, IRON, .1)
            w.panel(x, 7, width, 2.7, glass("51606a"))
            if m.detail:
                w.box(x, 6.95, 5, .65, .26, STONE)
                for dx in (-1, 1):
                    w.panel(x+dx, .1, 1.38, 4.2, glass("38444b"), .15)
        elif side == 2 and i in (4,5,6,9):
            w.panel(x, 0, width+.65, 6, metal("645958"), .065)
            w.panel(x, 7, width, 2.75, glass("435564"))
            if m.detail:
                for j in range(12):
                    w.panel(x, .25+j*.46, width+.65, .08, IRON, .1)
                w.box(x, 6, pitch-.4, 1.2, .35, IRON, .5)
        else:
            door = (side, i) in ((1,3),(1,8),(2,2),(3,5))
            z = .07 if door else 1.14
            w.panel(x, z, width+.22, 10.16-z, IRON, .075)
            for sill, head in ((z+.1,5.42),(6.62,10.08)):
                w.panel(x, sill, width, head-sill,
                        room_window("405360", *w.pt(x,sill)), .11)
            if m.detail:
                for dx in (-width/6,width/6):
                    w.panel(x+dx, z, .12, 10.1-z, IRON, .16)
                w.panel(x, 4.3, width, .13, IRON, .16)
                if door:
                    w.box(x, 4.5, width+.32, 1.28, .19, IRON, .55)
        # Nine upper tiers. Tall plant glazing and pale infills interrupt the offices.
        core = (side == 0 and i == 3) or (side == 2 and i == 8)
        for j, (z, h) in enumerate(((10.73,3.58),(15.55,2.86),(19.78,2.85),
                                     (24.1,5.13),(30.58,2.95),(34.85,2.78),
                                     (38.98,2.78),(43.15,2.88),(46.93,3.18))):
            if side == 1 and i == 5 and j < 2:
                continue
            if core and j in (5,6):
                w.panel(x, z-.2, width, .24, SILL)
                continue
            split = core or i in (0,n-1)
            span = width-(.54 if split else 0)
            color = ("527285","638394","486677")[(i*7+j*5+side)%3]
            pane = glass("d2d4ce") if j in (3,4) and not core else room_window(color,*w.pt(x,z))
            w.panel(x, z, span, h, pane, .085)
            if split:
                w.panel(x, z, .43, h, COPPER, .14)
            if m.detail:
                w.panel(x, z-.15, span+.24, .16, STONE, .15)
                w.panel(x, z+h, span+.18, .14, "754638", .13)
                if not split:
                    for dx in (-span/6, span/6):
                        w.panel(x+dx, z, .105, h, "3c464a", .14)
                if j in (0,3,4):
                    w.panel(x, z+h*.7, span, .105, "555655", .17)
    if m.detail and side == 0:
        for z in (23.6,33.88):
            w.box(mid, z, w.length-.7, .58, .19, SILL, .11)


def plant(m):
    roof = 52.8
    curb = metal("b4afa0")
    felt = "48474e"
    # CityGML service rooms, including the dogleg at the southwest.
    main = [(-18.61,-1.87),(-18.57,-8),(-15.64,-8.01),(-15.64,-14.73),
            (-20.92,-14.73),(-20.95,-16.88),(-19.07,-21.7),(3.15,-21.7),
            (3.17,-8.18),(-9.25,-8.2),(-9.26,-1.85)]
    m.prism(main, roof, 59.1, brick("905448"), cap=felt)
    if m.detail:
        for edge in m.walls(main):
            edge.box(edge.length/2, 58.94, edge.length, .26, .16, curb)
        for j in range(5):
            m.box(-8+j*1.42, 3.8, roof, 1.22, 2.4, 2.1, curb, top=IRON)
        m.box(-10, -1.1, roof, 2, 2.2, 1.56, curb)
        m.box(-1, 3.6, roof, 1.2, 6.4, 1.54, metal("8e6053"))
        m.box(-1, 8.35, roof, 1.2, 3.1, 1.54, curb)
    for x,y,a,b,top in ((30.1,-11.56,4.86,6.43,58.4),(-12.58,-27.34,6.5,4.2,58.9),
                        (-.73,-6.93,4.17,2.48,56),(-24.15,-11.43,5.13,6.83,58.9),
                        (-24.93,20.6,6.34,11.86,59.2)):
        m.box(x,y,roof,a,b,top-roof,curb,top=felt,bottom=False)
        if m.detail:
            for sign in (-1,1):
                m.box(x,y+sign*b/2,top-.17,a,.26,.17,STONE)
                m.box(x+sign*a/2,y,top-.17,.26,b-.26,.17,STONE)
    # Generator housings in two uneven banks with open rack positions.
    for y, start, count in ((19.65,-18.8,10),(-25.85,6.1,5)):
        length = 12 if y>0 else 11
        m.box(start+2.23*(count-1),y,roof,4.46*count,length+.45,.4,"666467")
        for j in range(count):
            x = start+j*4.46
            if (j>=7 if y>0 else j==2):
                if m.detail:
                    for dx in (-1.85,1.85):
                        m.box(x+dx,y,53.2,.18,length,1,curb)
                    for k in range(5):
                        m.box(x,y+(k-2)*2.5,54.2,3.95,.16,.15,curb)
                continue
            top = "9a6254" if (j<2 if y>0 else j!=1) else "c1bdb3"
            m.box(x,y,53.2,3.84,length,3.36,metal("888d89"),top=top)
            if m.detail:
                m.box(x,y+(-4.65 if y>0 else 4),56.56,3.47,2,.13,IRON)
                for k in range(6):
                    m.box(x,y+(k-2.5)*1.36,56.56,3.87,.11,.08,curb)
                for dy in (-1,1):
                    m.column(x,y+dy,56.56,.28,.43,curb,8,cap=IRON)
    angle = atan2(23.646,62.412)
    for x,y,n,a,r in ((-33.1,10,8,angle,1.72),(-18,-27.15,5,0,.53),
                      (-6.9,-27.15,5,0,.53),(-2,-27.15,5,0,.53)):
        big = n==8
        m.box(x,y,roof,7 if big else 3.15,32 if big else 8,4 if big else 2,
              metal("939999"),a,top="d2cec1")
        for i in range(n):
            v=(i-(n-1)/2)*(3.89 if big else 1.46)
            for u in ([0] if big else [-.68,.68]):
                cx,cy=x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a)
                z=56.8 if big else 54.8
                if m.detail:
                    m.column(cx,cy,z,r,.22,curb,12,cap=IRON)
                    m.column(cx,cy,z+.22,r*.22,.14,curb,8)
                elif big:
                    m.cap(circle(cx,cy,r,8),z+.08,IRON)
    m.box(13,-5,roof,6,2.8,.82,IRON,top=glass("52717b"))
    if m.detail:
        for i in range(3):
            m.box(3,10+i*.83,54,52,.6,.62,curb)
        m.box(28,1,54,.8,19,.62,curb)
        for x in (-19,-8,4,16,28):
            m.box(x,10.8,roof,.4,2.65,1.2,IRON)
        for x in (-10,-5,0):
            m.box(x,1,roof,4.9,2,1.56,curb)
        for x in range(11,16):
            m.box(x,-5,53.62,.11,2.8,.12,IRON)


def build(m):
    m.prism(PLAN, 0, 10.4, brick("bf795d"), cap=False)
    m.prism(PLAN, 10.4, 52.8, brick("aa5941"), cap="494950")
    for side, (wall,n) in enumerate(zip(m.walls(PLAN),(9,10,13,11))):
        street(m,wall,side,n)
        wall.box(wall.length/2,52.8,wall.length,.44,.52,COPPER,0,top=SILL)
    plant(m)
