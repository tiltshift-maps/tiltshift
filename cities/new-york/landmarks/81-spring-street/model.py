"""Bayard House. Local +Y runs up Crosby."""
from art import brick, metal, glass, room_window

LOT = [(-7.6352, -17.2967), (7.3098, -16.5329), (7.3098, 17.7895),
       (-5.1342, 17.7923), (-5.1342, 11.6283), (-7.6353, 11.6288)]
PLACE = dict(name="Bayard House – 79–81 Spring Street", group="building",
             at=[-73.99797901, 40.72292086], angle=-32.50219,
             replace=[[0, 0, 2, 2]],
             view=[3, -5, 16, 19.83, 40, 8], frame=320)

IRON = metal("393439")
EDGE = metal("625452")
STONE = "debf9e"
RED = brick("a95339")
DECK = "827066"


def build(m):
    m.prism(LOT, 0, 26.3, RED, cap=DECK)
    spring, crosby = m.wall(*LOT[:2]), m.wall(*LOT[1:3])
    for w, count in [(spring, 6), (crosby, 14)]:
        length = w.length
        front = w is spring
        # Two triplets divided by a substantial pier. Narrower individual
        # punched openings along Crosby between the end groups.
        centers = [1.91, 3.67, 5.43, length-5.43, length-3.67, length-1.91]
        if not front:
            centers[3:3] = [8.05 + i*2.6 for i in range(8)]

        def course(z, height, depth, color):
            w.box(length/2, z, length, depth, height, color, depth/2-.012)

        course(.05, .37, .13, STONE)
        course(5.14, .42, .21, IRON)
        course(5.56, .15, .38, EDGE)
        course(6.12, .15, .16, STONE)
        for z in (1.34, 2.45, 3.57):
            course(z, .09, .06, STONE)
        for j, s in enumerate(centers):
            grouped = j < 3 or j >= count-3
            door = (front and j in (0, 3)) or (not front and j == 11)
            width = 1.78 if grouped else 1.51
            z = .06 if door else 1.19
            w.box(s, z, width, .24, 5.14-z, IRON, .16)
            w.panel(s, z+.14, width-.21, 4.73-z, room_window("52646a", *w.pt(s,z)), .31)
            if not door and grouped:
                w.box(s, .1, width, .24, 1.09, EDGE, .16)
            if m.detail:
                w.box(s, 4.04, width, .1, .14, IRON, .34)
                if door:
                    w.panel(s, .21, .09, 3.83, IRON, .35)
                    w.box(s+.13, 1.03, .055, .1, .52, STONE, .36)
                else:
                    w.box(s, 1.11, width+.03, .36, .12, IRON, .2)
                    for k in range(-3,4):
                        w.panel(s+k*.2, .45 if grouped else 1.25, .045,
                                .61 if grouped else 3.6, IRON, .36)
        if m.detail:
            for s in (1, 6.34, length-6.34, length-1):
                w.box(s, .12, .22, .37, 4.87, IRON, .19)
                for z in (.22, 4.88):
                    w.box(s, z, .39, .46, .22, EDGE, .23)

        for floor, (z,h) in enumerate([(6.27,3.39),(10.59,3.05),(14.63,2.89),
                                       (18.51,2.69),(22.21,2.29)]):
            for s in centers:
                w.panel(s, z, 1.54, h, IRON, .055)
                tint = room_window("52616a" if floor%2 else "465967", *w.pt(s,z))
                w.panel(s, z+.1, 1.32, h-.2, tint, .09)
                w.panel(s, z+h*.57, 1.35, .09, IRON, .13)
                if m.detail:
                    w.box(s, z-.105, 1.79, .23, .105, STONE, .11)
                    w.box(s, z+h, 1.77, .19, .23, STONE, .09)
                    for side in (-.73,.73):
                        w.box(s+side, z, .115, .16, h, EDGE, .07)
                else:
                    w.panel(s, z+h, 1.77, .23, STONE, .05)
            if m.detail:
                for y in (z+.62, z+h-.41):
                    for s in (.495, length-.495):
                        w.panel(s,y,.99,.094,STONE,.04)
                if front:
                    w.panel(length/2,z+.62,2.56,.094,STONE,.04)
        course(24.78,.21,.24,STONE)
        course(24.99,.85,.33,EDGE)
        course(25.84,.28,.61,IRON)
        course(26.12,.18,.79,STONE)
        if m.detail:
            n = 14 if front else 32
            for k in range(n):
                s = (k+.5)*length/n
                w.box(s,25.02,.26,.3,.81,IRON,.463)
                w.box(s,25.56,.39,.4,.24,EDGE,.52)
                w.box(s,25.18,.14,.06,.32,STONE,.63)
                for dx in (-.3,.3):
                    w.box(s+dx,25.68,.13,.16,.16,STONE,.39)

    # Return the cap around the acute street corner.
    for z,h,d,color in [(24.99,.85,.31,EDGE),(25.84,.28,.59,IRON),(26.12,.18,.77,STONE)]:
        m.box(7.31+d/2,-16.53-d/2,z,d,d,h,color)

    # Iron escape with a staggered stair in the outer half of the gallery.
    w = crosby
    for i,z in enumerate((6.15,10.47,14.51,18.39,22.09)):
        w.box(17.15,z-.14,4.44,1.24,.14,IRON,.61)
        for side in (14.99,19.31):
            m.wire(w.pt(side,z,1.16),w.pt(side,z-.98),.049,IRON)
            m.wire(w.pt(side,z+1,1.18),w.pt(side,z+1),.04,IRON)
        for h in (.45,1):
            m.wire(w.pt(14.99,z+h,1.18),w.pt(19.31,z+h,1.18),.043,IRON)
        n = 24 if m.detail else 8
        for k in range(n+1):
            s = 14.99+4.32*k/n
            m.wire(w.pt(s,z,1.18),w.pt(s,z+1,1.18),.024,IRON)
        bottom = (.38,6.15,10.47,14.51,18.39)[i]
        a,b = (12.8,16.4) if not i else (15.5,18.8)
        for out in (.43,1.06):
            m.wire(w.pt(a,bottom,out),w.pt(b,z,out),.076,IRON)
        if m.detail:
            for k in range(17):
                t = k/17
                w.box(a+(b-a)*t,bottom+(z-bottom)*t,.25,.72,.07,IRON,.75)

    # Registered roof islands, retaining the stepped neck to the north.
    house = [(-7.635,-4.46),(-4.46,-4.46),(-4.46,-2.46),(2.54,-2.46),
             (2.54,1.34),(2.81,1.34),(2.81,9.83),(2.01,9.83),
             (2.01,13.68),(-1.85,13.68),(-1.85,9.96),(-6.15,9.96),
             (-6.15,11.628),(-7.635,11.628)]
    m.prism(house,26.3,29.9,metal("574e49"),cap="51514c")
    m.box(5.1,16.06,26.3,4.42,3.45,3.4,RED,top="63615c")
    for w,n in [(m.wall(*house[2:4]),4),(m.wall(*house[5:7]),5)]:
        for j in range(n):
            s = (j+.5)*w.length/n
            w.panel(s,26.52,w.length/n-.15,2.99,room_window("639092",*w.pt(s,26.52)),.06)
    for w in m.walls(LOT):
        w.box(w.length/2,26.3,w.length,.22,.48,EDGE,-.115)
    for w,n in [(spring,14),(crosby,31)]:
        for j in range(n if w is spring else n-4):
            w.box((j+.5)*w.length/n,26.3,w.length/n,.92,1.03+.18*(j%3),
                  ("435c39","51683f","364f39")[j%3],-.84)

    m.box(-1.7,6.3,29.9,8.36,6.35,.11,"587554")
    m.box(-2,1,29.9,5.8,1.68,.25,glass("47606a"))
    m.box(-.2,-6.1,26.3,7.61,4.46,3.19,metal("759b91"))
    for x in (-3.6,3.2):
        for y in (-12.8,-8.6):
            m.box(x,y,26.3,.16,.16,2.95,EDGE)
        m.box(x,-10.7,29.25,.19,4.55,.16,EDGE)
    for k in range(12 if m.detail else 6):
        m.box(-.2,-12.8+k*(.38 if m.detail else .76),29.41,7.23,.16,.12,"ceab84")
    for x,y in [(-4,7),(.1,11.8),(4.7,16.1)]:
        base = 29.7 if x>4 else (30.01 if x<0 else 29.9)
        m.box(x,y,base,1.42,1.26,.6,"918780")
        m.column(x,y,base+.6,.47,.08,IRON,10 if m.detail else 6)
