"""North Third, looking into the loggias from the northeast."""
from math import cos, pi
from art import brick, glass, clear_glass, metal, room_window

PLACE = dict(name="58 North 3rd Street", group="building",
             at=[-73.96355438, 40.71746689], angle=143.64,
             view=[0, -9, 10.5, 20.70, 39, -153], frame=355, detail=52,
             replace=[[0, 0, 3, 4]])

A, B, C, D = (-3.70, -13.90), (3.71, -14.132), (3.722, 13.667), (-3.69, 14.357)
iron = metal("383437")
bronze = metal("76483b")
limestone = "ded1b6"
roof = "e5e2d7"


def store(m):
    w = m.wall(A, B)
    # Three independent surrounds on the old brick ground floor.
    for s, width, height in ((.94, 1.02, 2.53), (3.71, 3.71, 3.78), (6.43, 1.08, 2.45)):
        w.panel(s, 0, width+.2, height+.12, iron, .04)
        w.panel(s, .09, width, height-.09, "86644c" if width > 2 else "302928", .08)
        if width < 2:
            w.panel(s, .22, width-.20, height-.42, glass("33404a"), .12)
            if m.detail:
                w.box(s+.3, .83, .055, .13, .48, "c7ac77", .14)
                w.box(s, height+.12, width+.28, .23, .10, "916550", .07)
        else:
            w.panel(s, .15, 3.14, 3.48, "bcc2bd", .12)
            for i in range(3):
                x = s+(i-1)*1.01
                tint = room_window("405364", *w.pt(x, .4))
                for j in range(6):
                    w.panel(x, .33+j*.54, .94, .455, tint, .16)
            w.box(s, 3.91, 4.33, .47, .97, "882f34", .18)
            if m.detail:
                w.box(s, 3.82, 4.46, .56, .09, iron, .2)
                for x in (1.25, 6.15):
                    w.box(x, 3.25, .15, .28, .5, bronze, .1)
    w.box(6.43, 2.6, 1.36, .84, .23, "753132", .39)
    w.box(3.706, 5.67, 7.407, .21, .13, "82766b", .045)


def blades(m):
    # Folded weathering metal, swelling and receding between the cheeks.
    for i in range(13):
        z = 6.52+i*.980
        n = 16 if m.detail else 6
        line = []
        for j in range(n+1):
            t = j/n
            x = -3.48+6.96*t
            y = -13.79-.218*t + (.54+.29*cos(i*pi/3))*(1-cos(2*pi*t))*.5
            line.append((x, y))
        ring = line+[(x, y+.21) for x, y in reversed(line)]
        m.prism(ring, z, z+.275, bronze, bottom=True)
        if m.detail:
            for a, b in zip(line, line[1:]):
                m.wall(a, b).panel(m.wall(a, b).length/2, z+.238,
                                   m.wall(a, b).length, .037, "ba8061", .028)


def build(m):
    m.prism([A, B, C, D], 0, 5.8, brick("a0634d"), cap="817971")
    store(m)
    # Recesses at both ends of the three new levels.
    left, right = -3.698, 3.714
    m.box(.008, -4.81, 5.8, 7.412, 13.18, 11.6, "9b9489", top=roof)
    for ring, color, h in [
        ([A, (-3.39,-13.91), (-3.39,-11.4), (left,-11.4)], bronze, 18.55),
        ([(3.41,-14.122), B, (right,-11.4), (3.41,-11.4)], limestone, 18.68)]:
        m.prism(ring, 5.8, h, color)
    blades(m)
    for front in (True, False):
        wall = m.wall((-3.39,-11.4), (3.41,-11.4)) if front else m.wall((3.41,1.78), (-3.39,1.78))
        for k in range(3):
            z = 5.8 + k*3.8
            wall.panel(3.4, z+.12, 6.76, 3.5, iron, .055)
            for j in range(4):
                s = .88+1.68*j
                tint = room_window(("48606b","39515f","63808a")[j%3], *wall.pt(s, z+(.24 if front else .38)))
                wall.panel(s, z+.24, 1.55, 3.19, tint, .1)
                if m.detail:
                    wall.panel(s, z+2.93, 1.56, .066, iron, .14)
                    wall.panel(s+.32, z+.24, .065, 3.19, iron, .18)
            edge = 1.19 if front else 2.09
            if k or not front:
                wall.box(3.4, z, 6.8, edge, .18, "c1b6a6", edge/2)
            rail = wall.model.wall(wall.xy(.06,edge-.06), wall.xy(6.74,edge-.06))
            for side in [rail, m.wall(wall.xy(.06),rail.a), m.wall(rail.b,wall.xy(6.74))]:
                l = side.length
                side.panel(l/2, z+.22, l, .96, clear_glass("82989a"), 0)
                side.box(l/2, z+1.18, l, .07, .07, iron)
                count = 4 if l>3 else 1
                for p in range(count + int(side.b == wall.xy(6.74))):
                    side.box(l*p/count, z+.03, .074, .074, 1.15, iron)
            if k == 2:
                wall.box(3.4, 17.13, 6.8, edge+.14, .27, limestone, (edge+.14)/2, top=roof)
    # Access enclosure on the 60 side, roof deck and mechanical court.
    m.box(-2.334, -3.94, 17.4, 2.72, 7.46, 3.0, "cec4b5", top=roof)
    m.box(-2.32, -4.3, 20.4, 1.28, 2.03, .10, iron)
    m.box(-.955, -2.07, 17.4, .09, 1.21, 2.28, metal("5d6260"))
    for x in (-3.57,3.58):
        m.box(x,-4.82,17.4,.17,13.17,.39,limestone)
    m.box(1.35,-4.7,17.4,3.58,7.85,.09,"96775b")
    if m.detail:
        for i in range(17):
            m.box(1.35,-8.35+i*.45,17.49,3.54,.035,.025,"725945")
    for x,y,z in [(2.6,-10,17.4),(1.25,-10,17.4),(-2.32,.68,17.4),
                  (-2,10.9,5.8),(-.62,10.9,5.8),(1.78,12.37,5.8)]:
        m.box(x,y,z,1.12,1.42,.75,metal("989997"),top="bbbdb7")
        if m.detail:
            m.column(x,y,z+.75,.42,.08,iron,12)
            for i in range(4):
                m.box(x,y-.72,z+.12+i*.14,.93,.05,.054,iron)
    for x in (-3.52,3.54):
        m.box(x,8.55,5.8,.18,9.98,.37,"977665")
    m.box(.33,7.15,5.8,2.3,2.92,.26,"b2b3a9",top=glass("638392"))
    if m.detail:
        for y in (6.42,7.15,7.88):
            m.box(.33,y,6.06,2.3,.068,.06,iron)
