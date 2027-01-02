"""Spinning Wheel Building, looking north across West 22nd."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="Spinning Wheel Building", group="building",
             at=[-73.99060489, 40.74134628], angle=-29,
             view=[0, -14.85, 16, 19.48, 29, -14], frame=360,
             replace=[[0, 0, 2, 2]])

W, E, F, B = -12.366, 12.359, -13.866, 16.153
# Command 181 runs from x=-11.828 to -11.804, ending at y=12.498.
# Step back out to the surveyed edge beyond its rear wall.
party, turn = -11.80, 12.51
plan = [(party,F), (E,F), (E,B), (3.834,B), (3.834,6.474),
        (-3.915,6.474), (-3.915,B), (W,B), (W,turn), (party,turn)]
stone, light, clay = "cfbea5", "eadcc3", "ad9478"
iron, bronze = metal("343339"), metal("736254")
roof = "98918b"


def frontage(m):
    # Window plane, terra cotta relief, then the pale continuous piers.
    def sheet(x, z, w, h, paint, d):
        l, r, y = max(party, x-w/2), x+w/2, F-d
        assert min(r-l, h) > 0
        m.quad((l,y,z), (r,y,z), (r,y,z+h), (l,y,z+h), paint)

    def ledge(x, z, w, h, paint, d):
        l, r = max(party, x-w/2), x+w/2
        assert min(r-l,h,d) > 0
        m.box((l+r)/2, F-d/2+.025, z, r-l, d+.05, h, paint)

    def arc(x, z, r, rise, thickness, paint, depth):
        n = 12 if m.detail else 6
        def edge(i, t):
            a = pi*i/n
            return x+(r+t)*cos(a), F-depth, z+(rise+t)*sin(a)
        for i in range(n):
            m.quad(edge(i,0), edge(i,thickness), edge(i+1,thickness), edge(i+1,0), paint)

    ledge(0, 0, 24.69, 9.72, stone, .11)
    for x in (-11.25, -3.75, 3.75, 11.25):
        ledge(x, .04, 2.16, 9.33, light, .41)
        ledge(x, 9.81, 1.53, 31.05, brick("ddcdb6"), .34)
        if m.detail:
            ledge(x, .05, 2.21, .58, stone, .48)
            for j in range(14):
                sheet(x, .76+j*.61, 2.15, .05, clay, .435)
            ledge(x, 38.35, 1.13, 1.86, stone, .42)
            ledge(x, 38.71, .77, 1.14, light, .51)
            arc(x, 39.72, .36, .24, .11, clay, .54)

    for c in (-7.5, 0, 7.5):
        ledge(c, .12, 5.33, 8.97, iron, .19)
        for j in (-1,0,1):
            x = c+1.72*j
            sheet(x, 5.82, 1.53, 3.02, room_window("405565",x,F,5.82), .22)
            if m.detail:
                sheet(x, 7.68, 1.54, .09, iron, .25)
                sheet(x, 4.84, 1.57, .59, bronze, .23)
                sheet(x, 4.91, 1.43, .45, iron, .26)
            door = (c < 0 and j == -1) or (c > 0 and j == 1) or (c == j == 0)
            sheet(x, 3.39, 1.55, 1.19, glass("536473"), .24)
            if door:
                ledge(x, .24, 1.64, 2.88, "704632", .26)
                for s in (-1, 1):
                    sheet(x+s*.39, .5, .64, 2.44, glass("334552"), .29)
                    if m.detail:
                        ledge(x+s*.11, 1.22, .045, .62, bronze, .35)
                ledge(x, 3.13, 1.68, .17, bronze, .34)
                ledge(x, 0, 1.81, .14, stone, .87)
                ledge(x, .14, 1.77, .13, light, .59)
            else:
                sheet(x, .63, 1.55, 2.68, room_window("445968",x,F,.63), .23)
        ledge(c, 5.57, 5.66, .17, iron, .38)

        ledge(c, 9.88, 5.97, 26.04, clay, .08)
        for j in (-1,1):
            ledge(c+j*.96, 9.92, .23, 25.89, stone, .245)
            if m.detail:
                sheet(c+j*.96, 10, .072, 25.71, light, .27)
        for level in range(7):
            z = 10.08+3.87*level
            for j in (-1,0,1):
                x = c+1.92*j
                tint = room_window(("445869","536977","475e70")[(j+level)%3],x,F,z)
                h = 2.49 if level < 6 else 2.04
                sheet(x,z-.06,1.67,h+.14,iron,.12)
                sheet(x,z,1.53,h,tint,.15)
                sheet(x,z+1.03,1.55,.094,iron,.18)
                if level == 6:
                    # Shallow elliptical heads inside the larger arcade.
                    for i in range(8):
                        def tip(k):
                            return x+.765*cos(k*pi/8), F-.15, z+h+.41*sin(k*pi/8)
                        m.tri((x,F-.15,z+h),tip(i),tip(i+1),tint)
                    arc(x,z+h,.765,.41,.09,iron,.19)
                elif m.detail:
                    sheet(x,z+2.79,1.71,.59,stone,.29)
                    sheet(x,z+2.88,1.54,.4,clay,.315)
            if level < 6:
                ledge(c,z+2.59,5.96,.22,bronze,.33)
                if m.detail:
                    ledge(c,z+3.48,5.94,.17,light,.3)
                    for k in range(-8,9):
                        sheet(c+k*.34,z+2.64,.13,.11,stone,.36)
        arc(c,35.72,2.92,.79,.18,clay,.37)
        if m.detail:
            arc(c,35.72,3.1,.97,.095,light,.395)
            ledge(c,36.36,.61,.85,stone,.48)
            ledge(c,36.92,.93,.24,light,.54)
        for j in (-1,0,1):
            x = c+j*1.92
            sheet(x,38.14,1.77,2.23,iron,.09)
            sheet(x,38.25,1.58,2,room_window("425562",x,F,38.25),.115)
            if m.detail:
                sheet(x,39.15,1.6,.08,iron,.15)

    for z,h,d,p in [(9.08,.34,.47,stone),(9.42,.26,.64,light),(9.68,.23,.79,stone),
                    (37.64,.33,.43,stone),(40.49,.36,.5,bronze),
                    (40.85,.81,.56,iron),(41.66,.33,1.02,bronze),(41.99,.31,1.19,iron)]:
        ledge(0,z,24.7,h,p,d)
    for k in range(-10,11):
        x = max(-11.51, k*1.18)
        ledge(x,40.97,.31,.68,bronze,.91)
        if m.detail:
            ledge(x,41.4,.42,.25,iron,.99)
            ledge(x,8.94,.24,.24,stone,.44)


def rooftop(m):
    # Registered CityGML western penthouse with a stepped back edge.
    house = [(party,-8.71),(-3.14,-8.71),(-3.14,-.53),(-7.8,-.53),
             (-7.8,3.4),(-9.49,3.4),(-9.49,3.82),(party,3.82)]
    m.prism(house,41.53,45.3,"ad9e8d",cap="cbc5ba")
    m.box(8.53,3.12,41.53,6.68,8.6,2.18,"988779",top="c4bcb0")
    # The house itself closes the west parapet across its full depth.
    for wall in m.walls(plan + [(party,3.82), (party,-8.71)]):
        if wall.a == (party,3.82):
            continue
        wall.box(wall.length/2,41.53,wall.length-.18,.18,1.17,stone,out=-.09)
    for x,y in [(-7.4,11.2),(9.65,12.75)]:
        n = 14 if m.detail else 9
        m.box(x,y,41.53,3.88,3.88,.59,iron)
        m.column(x,y,42.12,1.76,3.4,metal("93877b"),n)
        m.column(x,y,45.52,1.89,.59,metal("bbb8ae"),n,upper=.15)
        if m.detail:
            for z in (42.28,43.24,44.22,45.37):
                m.column(x,y,z,1.8,.09,iron,n,cap=False)
    if m.detail:
        for x,y,z in [(7,-3,41.53),(7,9,41.53),(-10,7,41.53),(-6,-5,45.3)]:
            height = .72 if z == 45.3 else .83
            for j in range(3):
                u=x+1.17*j
                m.box(u,y,z,1.09,1.63,height,"85817a",top="bbb8af")
                m.column(u,y,z+height,.41,.09,iron,8)
        for i in range(7):
            for j in range(2):
                m.box(.94+i*1.19,-7.1+j*11.8,41.53,.98,1.11,.12,"696562")


def build(m):
    m.prism(plan,0,41.53,brick("a26956"),cap=roof)
    face = m.wall(plan[0],plan[1])
    face.panel(face.length/2,0,face.length,41.51,brick("dfceb3"),out=.025)
    frontage(m)
    for i in (1,2,3,4,5,6):
        wall = m.wall(plan[i],plan[i+1])
        east = i == 1
        for floor in range(3 if east else 1,10):
            z = 2.35+floor*3.94
            for s in ([4.1,11.8,14,24.6,26.8] if east else
                      [wall.length*t for t in (.19,.5,.81)]):
                if east and (floor+round(s))%4 == 1:
                    continue
                # Clear No. 1's highest coping while keeping the original room key.
                sill = max(z, 14.67) if east else z
                opening = z + 2.09 - sill
                assert opening > 0
                wall.panel(s,sill,1.24,opening,room_window("394956",*wall.pt(s,z)),.055)
                if m.detail:
                    wall.panel(s,z+.88,1.25,.08,iron,.09)
                    wall.box(s,sill-.13,1.45,.31,.13,clay)
    rooftop(m)
