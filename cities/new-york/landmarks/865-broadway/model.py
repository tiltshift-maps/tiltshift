from math import cos, sin, pi
from art import brick, glass, metal, room_window

# Broadway runs from A to B. D divides the two southern party walls.
A = (14.28912, -8.27405)
B = (15.82276, -.41299)
C = (-13.88594, 8.22397)
D = (-10.3358, -1.17045)
E = (-16.13092, .50128)
plan = [A, B, C, E, D]


PLACE = dict(name="865 Broadway", at=[-73.99050165, 40.73759137],
             angle=0, group="building", view=[14, -4, 11.5, 20.2, 61, -83],
             replace=[[0, 0, 2, 2]])

iron = metal("322f38")
red = "ac5046"
edge = "cc7260"
shade = "753937"
stone = "563e41"


def build(m):
    m.prism(plan, 0, 22, brick("986552"), cap="c7c2b6")
    f = m.wall(A, B)
    mid = f.length/2
    shop_top = 4.65
    f.panel(mid, shop_top, f.length, 18.42-shop_top, red)
    f.panel(mid, 18.42, f.length, 3.58, brick("b45c4f"))
    # Dark shop surround, two show windows and separate northern loft entry.
    f.panel(mid, 0, f.length, shop_top, iron)
    for x, w, door in [(1.28, 1.94, False), (3.22, 1.63, True),
                       (5.1, 1.84, False), (7.05, 1.35, True)]:
        f.box(x, .04, w+.12, .13, 3.42, "22232c", .08)
        f.panel(x, .1 if door else .39, w, 2.55 if door else 2.26,
                glass("354452") if door else glass("6e8991"), .16)
        f.panel(x, 2.75, w, .56, glass("536374"), .16)
        if m.detail and door:
            f.box(x-.46, .96, .052, .09, .63, metal("ceaf82"), .22)
            f.box(x, 1.05, w, .06, .066, iron, .2)
    f.box(3.17, 3.58, 5.9, .18, .76, "394050", .14)
    for x in (.15, 6.19, 7.85):
        f.box(x, 0, .26, .28, 4.55, iron, .14)
    for z, h, depth, color in [(4.42,.14,.32,iron),(4.6,.23,.47,stone),
                               (9.99,.16,.24,edge),(14.04,.16,.24,edge),
                               (17.68,.14,.24,shade),(18.24,.18,.48,stone),
                               (18.42,.1,.54,iron),(21.76,.14,.22,shade),
                               (21.91,.13,.33,stone)]:
        f.box(mid, z, f.length, depth, h, color, depth/2)
    for x in (.25, 2.76, 5.24, 7.75):
        f.box(x, 4.84, .41, .12, 12.83, red, .11)
        for dx in (-.125, .125):
            f.box(x+dx, 17.76, .17, .35, .48, stone, .25)
        if m.detail:
            if x < 1 or x > 7:
                for j in range(25):
                    f.box(x, 4.86+j*.51, .47, .11, .45, "bd5e51", .17)
            else:
                for z in (7.42, 12, 15.87):
                    f.box(x, z, .5, .12, .41, edge, .18)
                    f.panel(x, z+.06, .39, .29, red, .25)
            for z in (18.82, 20.27):
                f.panel(x, z, .39, 1.26, shade, .065)
                f.panel(x, z+.06, .32, 1.15, red, .08)
    if m.detail:
        for j in range(26):
            f.box(.25+.30*j, 18, .14, .21, .24, stone, .2)

    for level, (z, spring, rise, radius) in enumerate([
            (4.87, 8.44, .93, .92), (10.19, 13.19, .38, .94),
            (14.26, 16.92, .25, .94), (18.66, 20.52, .73, .73)]):
        for x in (1.52, 4, 6.48):
            pane = room_window("537182", *f.pt(x, z))
            for trim, depth, color in [(.12,.075,shade), (.062,.094,iron), (0,.111,pane)]:
                r = radius+trim
                f.panel(x, z, r*2, spring-z, color, depth)
                steps = 12 if m.detail else 6
                def point(j):
                    a = pi*j/steps
                    return f.pt(x+r*cos(a), spring+(rise+trim)*sin(a), depth)
                for j in range(steps):
                    m.tri(f.pt(x,spring,depth), point(j), point(j+1), color)
            f.box(x, spring+rise+.03, .27, .16, .29, edge, .15)
            f.panel(x, z+(spring+rise-z)*.51, radius*2, .086, iron, .135)
            if m.detail:
                for dx in ([0] if level==3 else [-.31,.31]):
                    f.panel(x+dx, z, .05, spring-z+rise*.92, iron, .14)
                f.box(x, z-.08, 2*radius+.17, .21, .094, edge, .17)
    escape(m, f)
    roof(m)
    rear = m.wall(C, E)
    for z in (5.4,10.5,14.6,18.96):
        for s in (1.55,4,6.45):
            rear.panel(s,z,1.32,2.16,shade)
            rear.panel(s,z+.08,1.15,2,room_window("485b64", *rear.pt(s,z)),.06)
            if m.detail:
                rear.panel(s,z+1,1.16,.09,iron,.085)
                rear.box(s,z-.06,1.48,.22,.12,stone)


def escape(m, f):
    # Full-width lower gallery, upper landings span only the right two bays.
    floors = [4.87, 10.19, 14.26, 18.66]
    for i,z in enumerate(floors):
        left = 3.01 if i else .17
        w = 7.84-left
        x = left+w/2
        f.box(x,z-.13,w,1.15,.13,iron,.67)
        f.box(x,z+.94,w,.064,.065,iron,1.21)
        n = round(w/(.22 if m.detail else .56))
        for j in range(n+1):
            f.box(left+j*w/n,z,.036,.045,.95,iron,1.21)
        for s in (left,7.84):
            f.box(s,z+.94,.05,1.1,.06,iron,.68)
            if m.detail:
                m.beam(f.pt(s,z-.87,.16),f.pt(s,z-.12,1.17),.045,iron,4)
        if i:
            low = floors[i-1]
            for out in (.49,1.07):
                for h in (0,.78):
                    m.beam(f.pt(6.76,low+h,out),f.pt(4.07,z+h,out),
                           .071 if not h else .033,iron,4)
            if m.detail:
                for j in range(1,17):
                    f.box(6.76-2.69*j/17,low+(z-low)*j/17,.2,.6,.045,iron,.78)
    for x in (6.72,7.33):
        f.box(x,18.66,.06,.06,4.05,iron,.56)
    for j in range(12):
        f.box(7.025,18.84+j*.32,.61,.05,.042,iron,.56)


def roof(m):
    north = m.wall(B,C)
    # Both bulkheads register on the north wall after correcting survey drift.
    for s,w,d,h in [(9.65,3.78,2.92,3.4),(north.length-4.44,8.88,2.84,2.7)]:
        north.box(s,22,w,d,h-.11,brick("77574d"),-d/2,top=False)
        north.box(s,22+h-.11,w,d,.11,metal("817d77"),-d/2,top="524f50")
        for j in (-1,1):
            north.box(s+j*.94,22.68,1,.08,1.13,iron,-d)
    for a,b in [(A,B),(E,D),(D,A),(C,E)]:
        wall = m.wall(a,b)
        wall.box(wall.length/2,22,wall.length,.16,.23,"b5aa97",-.08)
    for s in (14,16.1,18.2,23.3,25.3):
        north.box(s,22,1.3,1.24,.48,"999387",-3.85,top="807d77")
        m.column(*north.xy(s,-3.85),22.48,.43,.09,iron,10)
    x,y = north.xy(28.6,-5.51)
    m.column(x,y,22,1.36,2.15,metal("625952"),16)
    m.column(x,y,24.15,1.48,.75,metal("827d73"),16,upper=.17)
    if m.detail:
        for z in (22.32,23.05,23.89):
            m.column(x,y,z,1.39,.058,iron,16)
        north.box(12,22,20,.19,.12,"aaa596",-6.7)
        for s in (4.4,5.55,6.7,7.85,9,10.15):
            north.box(s,22,.99,1.42,.085,"dbd6cb",-4.66)
