"""Quinby & Broome's narrow loft. Local north faces Thomas Street."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="56 Thomas Street", at=[-74.00721256, 40.71657113],
             angle=-30.86, group="building", replace=[[0, 0, 2, 3]],
             view=[-0.24, 6.25, 0.5, 20.5, 26, -149.14], frame=320)

buff = brick("e2c295")
clay = "eacda4"
sand = "b69169"
iron = metal("373f3d")
edge = metal("637067")
shadow = "222b2b"
roof = "b6b2a6"
common = brick("94715e")


def build(m):
    fine = m.detail
    # Follow the registered wall of 58 at each break, and 54's flat west face.
    west = [(-3.48, 15.18), (-3.459, 13.99), (-3.499, 9.67),
            (-3.483, -5.465), (-3.455, -7.341), (-3.493, -13.2)]
    east = 4.662
    m.prism(west + [(east, -13.2), (east, 15.18)], 0, 23.4, common, roof)
    m.prism([(-3.506, -15.42), (east, -15.42), (east, -13.2), west[-1]],
            0, 3.9, common, "888579")

    def face(x, z, width, height, paint, front=15.42, back=15.13):
        assert width > 0 and height > 0 and front > back
        m.box(x, (front+back)/2, z, width, front-back, height, paint)

    # The deep end piers wrap a single stack of iron window walls.
    for x in (-3.07, 4.27):
        face(x, 0, .78, 4.76, "c7b497")
        face(x, 4.76, .78, 18.64, buff)
        if fine:
            for j in range(39):
                face(x, 5.08+j*.46, .75, .065, clay, 15.47, 15.4)
            face(x, 0, .8, .35, sand, 15.49)
    bays = [(-1.85, 1.66), (.6, 2.72), (3.05, 1.66)]
    levels = [(0, 4.76), (5.35, 3.59), (9.91, 2.92),
              (13.6, 2.92), (17.29, 2.92), (20.96, 2.02)]
    for i, (z, h) in enumerate(levels):
        for x in (-.89, 2.09):
            face(x, z, .26, h, iron, 15.43)
            if fine:
                face(x, z, .09, h, edge, 15.48, 15.41)
                for dz in (0, h-.18):
                    face(x, z+dz, .36, .18, edge, 15.51)
        for j, (x, w) in enumerate(bays):
            pane = room_window(["618088", "799399", "57727e"][j], x, 15.2, z)
            if not i:
                pane = glass("93aaa0")
            face(x, z, w, h, pane, 15.22)
            split = h*.68 if not i else h*.54
            face(x, z+split, w, .16 if not i else .085, iron, 15.34, 15.2)
            face(x, z, w, .36 if not i else .12, iron, 15.36, 15.2)
            if fine:
                for sign in (-1, 1):
                    face(x+sign*(w/2-.045), z, .09, h, iron, 15.32, 15.2)
                face(x, z+h-.09, w, .09, iron, 15.33, 15.2)
                if i:
                    face(x, z+split+.08, .052, h-split-.08, iron, 15.3, 15.2)
            if j == 1:
                face(x, z, .12 if not i else .067, split, iron, 15.39, 15.2)
                if not i and fine:
                    for dx in (-.17, .17):
                        face(x+dx, 1.24, .05, .52, edge, 15.45, 15.21)
        if i:
            balcony(m, z)

    # Molded band over the double-height entrance, stone belt, iron swags.
    for i, ((z, h), (next_z, _)) in enumerate(zip(levels, levels[1:])):
        bottom = z+h
        depth = next_z-bottom
        stone = i in (1, 4)
        width = 8.04 if stone or not i else 6.56
        face(.6, bottom, width, depth, buff if stone else iron, 15.49)
        face(.6, next_z-.13, width+.05, .13, clay if stone else edge, 15.68)
        if fine:
            face(.6, bottom+.04, width, .075, sand if stone else shadow, 15.57)
            for x, w in bays:
                face(x, bottom+.14, w-.08, depth-.31, clay if stone else shadow, 15.52)
                for dx in (-.45, .45) if w > 2 else (0,):
                    u = x+dx
                    if stone:
                        m.beam((u,15.5,bottom+.43),(u,15.61,bottom+.43),.13,sand,8)
                    else:
                        points = [(u+.39*cos(t*pi/6),15.54,
                                   next_z-.19-(depth-.41)*sin(t*pi/6)) for t in range(7)]
                        for a, b in zip(points, points[1:]):
                            m.beam(a,b,.047,edge,4)
    for z, d, h, paint in [(22.98,15.51,.26,iron),(23.24,15.61,.34,edge),
                           (23.58,15.84,.12,shadow),(23.7,15.95,.16,iron)]:
        face(.6,z,8.1,h,paint,d)
    for j in range(14 if fine else 7):
        face(-3.14+j*7.48/(13 if fine else 6),23.25,.16,.33,iron,15.78)
    if fine:
        for j in range(30):
            face(-3.27+j*.267,23.04,.115,.15,edge,15.61)
        for j in range(3):
            face(.6,j*.12,2.82,.12,"a09989",16.15-j*.26,15.26)
        for x in (-.76,1.96):
            for y, z in [(15.49,.3),(16.08,0)]:
                m.beam((x,y,z),(x,y,z+.84),.035,iron)
            m.beam((x,15.49,1.14),(x,16.08,.84),.04,iron)

    # Rear loft windows overlook a low extension and the back court.
    for i, (z, h) in enumerate(levels[1:]):
        for x in (-2.06,.6,3.26):
            sill = z+.26
            m.box(x,-13.24,sill,1.54,.14,h-.45,iron)
            m.box(x,-13.32,sill+.09,1.36,.05,h-.64,
                  room_window("637d84",x,-13.32,sill))
            m.box(x,-13.32,sill-.1,1.76,.32,.14,"c2ae94")
            if fine:
                m.box(x,-13.35,sill+h*.43,1.42,.07,.078,iron)
                m.box(x,-13.35,sill+.08,.07,.06,h-.62,iron)
    for x in (-2.13,.6,3.33):
        m.box(x,-15.44,.6,1.5,.11,2.4,glass("526669"))
    rooftop(m)


def balcony(m, z):
    # Bowed iron baskets above the western opening.
    n = 12 if m.detail else 6
    arc = [(-1.85+.98*cos(i*pi/n),15.45+.85*sin(i*pi/n)) for i in range(n+1)]
    path = [(-.87,15.3)] + arc + [(-2.83,15.3)]
    m.prism(path,z-.08,z+.055,shadow,bottom=True)
    def rail(a, b, radius, color, sides):
        if m.detail:
            m.beam(a,b,radius,color,sides)
        else:
            m.wire(a,b,radius,color)

    for x,y in path:
        rail((x,y,z+.03),(x,y,z+.99),.029,iron,4)
    for a,b in zip(path,path[1:]):
        rail((*a,z+.99),(*b,z+.99),.045,iron,5)
        if m.detail:
            m.beam((*a,z+.23),(*b,z+.23),.025,edge,4)
    for x in (-2.44,-1.26):
        rail((x,15.28,z-.57),(x,16.06,z-.045),.059,iron,4)


def rooftop(m):
    # CityGML curve and east stair arm, registered in depth to the street.
    outline = [(-3.48,-2.05),(4.662,-2.05),(4.662,11.85),(.88,11.85),
               (.89,6.69),(0,6.60),(-1.10,6.01),(-1.92,4.94),
               (-2.16,3.63),(-3.48,3.63)]
    m.prism(outline,23.4,26.7,"d3c8b5","e0dcd0")
    for a,b in zip(outline[4:9],outline[5:10]):
        x,y = a
        u,v = b
        dx,dy = (v-y)*.022,-(u-x)*.022
        m.quad((x+dx,y+dy,23.75),(u+dx,v+dy,23.75),
               (u+dx,v+dy,26.32),(x+dx,y+dy,26.32),glass("506c75"))
        m.box(x,y,23.4,.15,.15,3.3,iron)
        m.beam((x,y,26.33),(u,v,26.33),.085,iron,4)
        m.beam((x,y,23.74),(u,v,23.74),.085,iron,4)
    for x,y,z,w,d in [(.48,1.25,26.7,1.94,2.08),(2.7,9.23,26.7,1.57,2.41),
                      (-.8,-5.26,23.4,1.81,2.29),(1.47,-5.26,23.4,1.81,2.29)]:
        m.box(x,y,z,w,d,.16,edge)
        m.box(x,y,z+.16,w-.2,d-.2,.07,glass("515e62"))
        m.box(x,y,z+.21,.067,d-.14,.06,edge)
    for y in (-9.3,13.29):
        m.box(.58,y,23.4,7.78,6.94 if y<0 else 3.2,.09,"b69c80")
        if m.detail:
            for j in range(8):
                m.box(-2.86+j*.96,y,23.49,.033,6.9 if y<0 else 3.18,.02,"92806c")
    for x in (-3.36,4.54):
        for y,d in [(-7.62,11.12),(13.5,3.33)]:
            m.box(x,y,23.4,.19,d,.56,"b2a08b")
    m.box(.58,-13.08,23.4,7.72,.2,.59,"ac9885")
    for j in range(3):
        m.box(-2.8,10+j*1.24,23.4,1,.96,.78,"929590")
        if m.detail:
            m.column(-2.8,10+j*1.24,24.18,.35,.08,iron,10)
