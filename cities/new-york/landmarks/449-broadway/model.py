"""Through loft, Broadway at negative Y and Mercer at positive Y."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="449 Broadway", group="building",
             at=[-74.00143017, 40.72065272], angle=57.07423,
             view=[0, -30, 11.6, 20.52, 39, -69], frame=330,
             replace=[[0, 0, 3, 4]])

stone = ashlar("d6bda1")
cream = "f5e3c8"
buff = "e1c8a8"
shade = "ac8a70"
iron = metal("30373e")
zinc = metal("898884")
paper = "d4cfc1"


def build(m):
    m.box(0, 0, 0, 8.099, 60.98, 21.4, brick("986252"), top=paper, bottom=False)

    def face(x, z, w, h, depth, paint, rear=False, start=0):
        assert min(w, h, depth-start) > 0
        y = 30.49 + (depth+start)/2
        m.box(x, y if rear else -y, z, w, depth-start, h, paint)

    def pane(x, z, w, h, depth, paint, rear=False):
        assert min(w, h) > 0
        y = 30.49+depth
        a, b = x-w/2, x+w/2
        if rear:
            a, b = b, a
        else:
            y = -y
        m.quad((a,y,z), (b,y,z), (b,y,z+h), (a,y,z+h), paint)

    face(0, 5, 8.09, 16.4, .045, stone)
    # Quoins stop under the paired end consoles.
    if m.detail:
        for side in (-1, 1):
            for i in range(35):
                w = .26 if i % 2 else .42
                face(side*(4.04-w/2), 5.53+i*.405, w, .36, .118, buff)

    for row, (z, h) in enumerate([(5.61,3.39), (10.21,2.74), (13.91,2.36), (17.26,1.86)]):
        for bay, x in enumerate((-2.44, 0, 2.44)):
            for rear in (False, True):
                w = 1.32 if rear else 1.39
                c = room_window(("415969","587381","496274")[(row+bay)%3],
                                x, 30.49 if rear else -30.49, z)
                face(x, z, w, h, .086, iron, rear)
                pane(x, z+.09, w-.18, h-.18, .11, c, rear)
                face(x, z+h/2-.04, w, .08, .16, iron, rear, .08)
                if m.detail:
                    pane(x, z+.08, .045, h-.16, .135, iron, rear)
                    if row == 0:
                        for frac in (.25, .75):
                            pane(x, z+h*frac, w-.15, .042, .13, iron, rear)
                if rear:
                    face(x, z-.12, 1.58, .12, .17, shade, True)
                    face(x, z+h, 1.55, .21, .09, "c28d72", True)
            for side in (-1, 1):
                face(x+side*.79, z, .19, h, .148, buff)
                if m.detail:
                    face(x+side*.865, z+.01, .055, h-.02, .196, cream, start=.14)
                    if row:
                        face(x+side*.74, z-.275, .23, .16, .18, buff)
            face(x, z-.13, 1.98 if row != 3 else 2.44, .13, .27, cream)
            face(x, z+h, 1.78, .24, .15, buff)
            face(x, z+h+.24, 2.04, .14, .32, cream)
            if m.detail:
                face(x, z+h+.16, 1.88, .08, .235, shade, start=.14)
                face(x, z-.052, 1.99, .05, .31, shade, start=.25)
            if row == 0:
                for side in (-1, 1):
                    m.beam((x,-30.74,9.68),(x+side*.99,-30.74,9.38),.09,buff,6)
                    if m.detail:
                        m.beam((x,-30.84,9.74),(x+side*1.03,-30.84,9.43),.045,cream,5)

    # Four glazed openings, separate right lobby and left double shop doors.
    for back in (False, True):
        post = iron if back else "e7e2d7"
        edges = [-3.85, -2.54, -.83, 1.43, 3.85] if back else [-3.85,-1.62,.43,2.58,3.85]
        face(0, 0, 8.08, 4.25, .064, iron, back)
        for i, (a,b) in enumerate(zip(edges, edges[1:])):
            x, w = (a+b)/2, b-a-.3
            door = i in (0,3)
            sill = .22 if door else .56
            pane(x, sill, w, 3.18-sill, .096, glass("38505a"), back)
            pane(x, 3.35, w, .81, .096, glass("63777d"), back)
            face(x, 3.19, b-a-.22, .13, .21, iron, back)
            if m.detail and door:
                if b-a > 2:
                    face(x, .09, .09, 3.08, .143, iron, back)
                face(x+.17, 1.05, .047, .69, .19, zinc, back)
        for i,x in enumerate(edges):
            w = .36 if i in (0,4) else .21
            face(x, 0, w, 4.25, .18, post, back)
            if m.detail:
                face(x, .33, w*.54, 3.65, .215, post, back, .173)
                for z in (.11,4.03):
                    face(x, z, w+.031, .13, .23, post, back, .17)
        face(0, 4.25, 8.08, .78, .19, post, back)
        face(0, 5.03, 8.09, .28, .34, post, back)
        face(0, 5.31, 8.09, .16, .43, cream if not back else zinc, back)

    # Suspended blank blade on the southern pier.
    for z in (6.91,12.29):
        face(-3.61,z,.09,.095,1.77,iron)
        if m.detail:
            m.beam((-2,-30.55,z),(-3.61,-32.19,z),.037,iron)
    face(-3.61,6.77,.19,5.76,1.88,iron,start=1.37)
    for x in (-3.712,-3.508):
        m.box(x,-32.115,6.87,.024,.42,5.55,paper)

    face(0,19.56,8.08,.14,.31,cream)
    for x in (-2.23,0,2.23):
        face(x,19.79,1.98,.46,.127,buff)
        if m.detail:
            face(x,19.84,1.83,.36,.165,cream,start=.12)
    for i in range(12):
        x = (i-5.5)*.68
        w = .48 if i in (0,11) else .22
        face(x,20.35,w,.43,.67,buff)
        if m.detail:
            face(x,20.67,w+.1,.11,.76,cream,start=.65)
            m.beam((x,-30.56,20.14),(x,-31.1,20.55),.11,buff,6)
    for z,h,d,t in [(20.78,.37,.78,cream),(21.15,.13,.85,buff),(21.28,.31,.92,cream)]:
        face(0,z,8.09,h,d,t)
    face(0,21,8.09,.4,.24,"714e40",True)

    # Roof survey corrected to footprint coordinates.
    for side in (-1,1):
        m.box(side*3.94,0,21.4,.21,60.98,.26,zinc)
        m.box(0,side*30.38,21.4,7.67,.22,.26,zinc)
    for y, length, top in [(-7.94,6.29,24.1),(7.93,6.34,24.2),(23,3.21,25.7)]:
        lift = y == 23
        x,w = (1.35,5.36) if lift else (2.23,3.6)
        m.box(x,y,21.4,w,length,top-21.56,"aca493")
        m.box(x,y,top-.16,w+.034,length+.12,.16,paper)
        if m.detail:
            if not lift:
                m.box(x,y,top,.94,1.19,.08,zinc)
            for j in range(5):
                m.box(x-w/2-.03,y,22.21+j*.13,.08,1.32,.075,iron)
    for y in (-16.9,-.1,15.82):
        m.box(1.65,y,21.4,1.94,5.99,.46,zinc)
        m.box(1.65,y,21.86,1.77,5.86,.16,glass("70838a"))
        if m.detail:
            for i in range(-4,5):
                m.box(1.65,y+i*.68,22.02,1.84,.059,.065,paper)
    for y in (-13,-11.7,-10.4,-9.1,-1, .3,1.6,2.9,12,13.3,14.6,15.9):
        m.box(-.53,y,21.4,.89,.96,.66,"aba89d")
        if m.detail:
            m.column(-.53,y,22.06,.33,.07,iron,8)
