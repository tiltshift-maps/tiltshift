"""267 Fifth Avenue, northeast corner of East 29th."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="267 Fifth Avenue", at=[-73.98644122, 40.74530455],
             angle=-28.96, group="building", replace=[[0, 0, 3, 3]],
             view=[-8, -1, 23, 19, 48, 53], frame=365, detail=52)

X, Y = 15.49, 7.314
stone = ashlar("eee5d3")
tan = brick("c2ac95")
lintel = "d6c3a6"
shadow = "907b66"
iron = metal("433e39")
bronze = metal("714d42")


def build(m):
    front = m.wall((-X, Y), (-X, -Y))
    side = m.wall((-X, -Y), (X, -Y))
    rear = m.wall((X, -Y), (X, Y))
    north = m.wall((X, Y), (-X, Y))
    m.box(0, 0, 0, 2*X, 2*Y, 11.45, stone, top=False)
    m.box(0, 0, 11.45, 2*X, 2*Y, 35.25, tan, top="997f69")

    # Project only over the two sidewalks.
    def course(z, h, d, paint):
        m.prism([(-X-d,-Y-d),(X,-Y-d),(X,-Y),(-X,-Y),
                 (-X,Y),(-X-d,Y)], z, z+h, paint, bottom=True)

    course(11.15, .33, .32, stone)
    course(34.12, .27, .24, lintel)
    course(42.09, .15, .13, stone)
    course(46.2, .38 if m.detail else .5, .61, lintel)
    if m.detail:
        for z, h, d, color in [(10.94,.21,.17,lintel), (11.48,.1,.41,stone),
                                (34,.12,.15,shadow), (45.53,.26,.19,lintel),
                                (45.79,.41,.34,shadow), (46.58,.12,.72,stone)]:
            course(z, h, d, color)

    for wall, count in [(front, 3), (side, 7)]:
        pitch = (wall.length-1.1)/count
        if m.detail:
            for i in range(count*7):
                wall.box((i+.5)*wall.length/(count*7), 45.82, .28, .3, .38, lintel, .42)
            for i in range(22):
                wall.box(.31, .12+i*.48, .57, .095, .415, "e1d5c1", .03)
        for j in range(count):
            s = .55 + (j+.5)*pitch
            w = 2.47 if count == 3 else 2.26
            entry = wall is front and j == 0
            service = wall is side and j == 6
            shop = pitch-.97
            assert shop > 2
            wall.panel(s, .03, shop, 6.98, bronze if entry else iron, .04)
            wall.panel(s, 4.59, shop-.26, 2.24, glass("43505a"), .075)
            wall.panel(s, .12 if entry or service else .59, shop-.27,
                       3.49 if entry or service else 3.02, room_window("526366", *wall.pt(s, .6)), .083)
            if m.detail:
                for sign in (-1, 1):
                    wall.box(s+sign*shop/2, .02, .16, .21, 7.03, bronze, .06)
                    wall.panel(s+sign*shop*.22, 4.59, .09, 2.24, iron, .11)
                wall.box(s, 7.05, shop+.25, .25, .15, bronze, .08)
                wall.panel(s, .11, .11, 3.54, iron, .122)
            if entry:
                # Pitched marquee, with a solid triangular valance.
                for sign in (-1, 1):
                    edge = s+sign*shop*.55
                    m.quad(wall.pt(s,4.64), wall.pt(edge,4.03),
                           wall.pt(edge,4.03,1.82), wall.pt(s,4.64,1.82), "922435")
                m.tri(wall.pt(s-shop*.55,4,1.82), wall.pt(s+shop*.55,4,1.82),
                      wall.pt(s,4.64,1.82), "b33243")
                wall.box(s,3.76,shop*1.1,1.84,.27,"942337",.9)
            elif not service:
                wall.box(s,3.89,shop+.08,.42,.59,"398766",.16)
                if m.detail:
                    m.quad(wall.pt(s-shop/2,3.63,.84),wall.pt(s+shop/2,3.63,.84),
                           wall.pt(s+shop/2,4.24,.36),wall.pt(s-shop/2,4.24,.36),"63a882")

            # Second floor, six shaft stories, two-story arcade and attic.
            for floor,z in enumerate([7.95]+[12.23+i*3.76 for i in range(6)]+[35,38.5,43]):
                width = w if floor != 9 else w*.81
                pane = room_window("465762" if (floor+j)%3 else "586773", *wall.pt(s,z))
                h = 2.38 if floor < 9 else 1.96
                if floor == 8:
                    wall.arch(s,z-.09,width+.54,3.42,lintel,.04,8)
                    wall.arch(s,z,width+.16,3.25,iron,.085,8)
                    wall.arch(s,z+.08,width,3.07,pane,.119,8)
                    wall.box(s,41.53,.37,.23,.39,stone,.11)
                    h = 2.95
                else:
                    wall.panel(s,z-.08,width+.22,h+.16,iron,.04)
                    wall.panel(s,z,width,h,pane,.079)
                if m.detail:
                    wall.box(s,z-.21,width+.42,.24,.14,lintel,.078)
                    wall.panel(s,z,.106,h,iron,.16)
                    wall.panel(s,z+h*.67,width,.09,iron,.165)
                    if floor == 1:
                        wall.box(s,z+h+.08,width+.45,.29,.27,lintel,.1)
                        wall.box(s,z+h+.35,.42,.27,.17,stone,.1)
                    if floor == 7:
                        wall.panel(s,z+h+.18,width,.58,shadow,.055)
                        for dx in (-.55,.55):
                            wall.panel(s+dx,z+h+.24,.87,.46,lintel,.083)

    for wall, centres in [(rear,[2.4,5.7,9,12.3]), (north,[2,10,14,19,28.5])]:
        for i in range(10):
            if wall is north and i < 3:
                continue
            z = 8.25+i*3.82
            for s in centres:
                wall.panel(s,z,1.42,2.14,room_window("49565a",*wall.pt(s,z)),.06)
                if m.detail:
                    wall.panel(s,z+1,1.42,.095,iron,.1)
                    wall.box(s,z-.15,1.65,.18,.15,shadow,.06)

    # Registered stepped penthouse and elevator core behind the terrace.
    tiers = [
        (50.1,[(-12.05,-2.95),(-5.25,-2.95),(-5.25,-1.46),(.41,-1.46),
               (.41,Y),(-8.5,Y),(-8.5,2.12),(-12.05,2.12)]),
        (51.18,[(.41,2.22),(9.71,2.22),(9.71,Y),(.41,Y)]),
        (49.5,[(8.11,.52),(X,.52),(X,Y),(9.71,Y),(9.71,2.22),(8.11,2.22)])]
    for height, ring in tiers:
        m.prism(ring,46.7,height,brick("998575"),cap="655f59")
    for i in range(4):
        x = 1.38+2.37*i
        m.box(x,4.86,51.18,1.38,1.54,.32,metal("858586"),top="a5a4a1")
    # Glass terrace cover and stone piers along the perimeter.
    m.box(1,-5.15,46.7,27.5,4.22,2.81,glass("435157"),top="59606a")
    for wall,n in [(front,8),(side,16)]:
        step = (wall.length-.9)/n
        wall.box(wall.length/2,46.7,wall.length-.35,.27,.26,lintel,-.27)
        wall.box(wall.length/2,47.78,wall.length-.35,.29,.16,stone,-.27)
        for i in range(n+1):
            s = .45+i*step
            if wall is side and i == 0:
                continue
            wall.box(s,46.96,.42,.44,.82,lintel,-.27)
            if i and m.detail:
                for k in range(1,5):
                    wall.box(s-step*k/5,46.96,.13,.15,.82,stone,-.27)
    for i in range(8):
        x = -12.59+i*3.88
        m.box(x,-6.98,47.94,.48,.68,1.82,tan)
        m.box(x,-5.14,49.51,.14,4.26,.12,iron)
    if m.detail:
        for i in range(9):
            m.box(-11+i*2.94,-5.15,49.51,.08,4.19,.07,"909599")
