"""The narrow brick walk-up between the Century block and Irving Plaza."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window

PLACE = dict(name="117 East 15th Street", at=[-73.98865395, 40.73500842],
             group="building", angle=-28.49, replace=[[0, 0, 2, 2]],
             view=[0, -8.85, 8.2, 21.36, 32, 29], frame=320, detail=52)

IRON = metal("393437")
STONE = "795047"
EDGE = "9e7260"
ROOF = "686569"


def build(m):
    # Two collinear survey points fall on the long party walls.
    front, step, back = -9.277, 5.08, 9.277
    half = 3.302
    main = [(-half, front), (half, front), (half, step), (-half, step)]
    m.prism(main, 0, 2.28, "b19c85", cap=False)
    m.prism(main, 2.28, 15.4, brick("a75b44"), cap=ROOF)
    m.box(0, (step+back)/2, 0, 2*half, back-step, 10, brick("895143"), top=ROOF)
    face = m.wall((-half, front), (half, front))

    def sash(wall, x, z, w, h, street=False):
        assert min(w, h) > .24
        paint = room_window("526070", *wall.pt(x, z))
        wall.panel(x, z, w, h, IRON, .026)
        wall.panel(x, z+.07, w-.14, h-.14, paint, .048)
        wall.box(x, z-.105, w+.22, .24, .105, STONE, .095)
        if street:
            wall.box(x, z+h, w+.18, .18, .22, STONE, .064)
        if m.detail:
            wall.panel(x, z+h*.5-.034, w, .068, IRON, .073)
            wall.panel(x, z+.04, .037, h-.08, IRON, .074)
            if street:
                wall.box(x, z+h+.21, w+.29, .263, .065, EDGE, .11)
                wall.box(x, z-.036, w+.26, .29, .045, EDGE, .12)
                for dz in (.25, .75):
                    wall.panel(x, z+h*dz, w-.1, .032, IRON, .071)

    for row, (z,h) in enumerate(((2.59,2.99), (6.64,2.28), (9.86,2.04), (12.82,1.53))):
        for i,x in enumerate((1.27,3.36,5.38)):
            if row or i:
                sash(face,x,z,1.03 if row else 1.14,h,True)
    for y, levels in ((back,(.78,4.04,7.37)), (step,(10.53,13.06))):
        rear = m.wall((half,y),(-half,y))
        for z in levels:
            for x in (1.12,3.24,5.42):
                sash(rear,x,z,.91,1.61)

    # Parlor entrance with heavy lintel, transom and paired leaves.
    face.box(1.27,2.28,1.69,.22,3.34,"4c3330",.085)
    face.panel(1.27,2.34,1.3,3.03,"29232a",.21)
    face.panel(1.27,4.99,1.17,.29,glass("41464f"),.24)
    face.box(1.27,5.62,1.88,.37,.23,STONE,.155)
    face.box(1.27,5.85,2.02,.48,.105,EDGE,.208)
    for s in (.54,2):
        face.box(s,2.28,.18,.32,3.3,STONE,.12)
    if m.detail:
        for s in (.965,1.575):
            face.panel(s,3.23,.47,1.56,glass("454453"),.24)
            face.panel(s,2.51,.46,.56,"604036",.24)
            face.box(s,3.07,.06,.1,.26,metal("c9a873"),.25)

    for i in range(12):
        face.box(1.27,0,1.58,.27,2.28-i*.19,"947266",.135+i*.27)
    for s in (.39,2.15):
        for i in range(12):
            face.box(s,0,.18,.27,2.56-i*.19,STONE,.135+i*.27)
        for i in (0,11):
            face.box(s,0,.25,.29,2.91-i*.19,STONE,.135+i*.27)
        m.beam(face.pt(s,2.87,.1),face.pt(s,.77,3.1),.08,IRON,6)

    # Low former lounge, with a barrel canopy over the walk to the door.
    for x,w in ((3.27,1.33),(5.42,1.49)):
        face.panel(x,.03,w,1.98,"534137")
        face.panel(x,.16,w-.18,1.73,glass("333a40"),.061)
        if m.detail:
            face.box(x,.12,.063,.11,1.83,IRON,.055)
            face.box(x,1.61,w,.12,.066,IRON,.06)
    face.box(4.44,2.21,4.26,.17,.09,"d3bfa6",.06)
    x0 = 3.29
    n = 12 if m.detail else 6
    def arc(i,d):
        return face.pt(x0-.87*cos(pi*i/n),2.09+.38*sin(pi*i/n),d)
    for i in range(n):
        m.quad(arc(i,0),arc(i,3.72),arc(i+1,3.72),arc(i+1,0),IRON)
        m.tri(face.pt(x0,2.09,3.72),arc(i+1,3.72),arc(i,3.72),IRON)
    for s in (2.42,4.16):
        face.box(s,1.92,.06,3.72,.17,IRON,1.86)
        face.box(s,0,.07,.07,1.96,IRON,3.62)

    # Modillion cornice and coping inside the two shared wall lines.
    for z,d,h,c in ((14.73,.19,.09,EDGE),(14.82,.24,.31,STONE),
                    (15.13,.43,.13,"563d38"),(15.26,.51,.14,EDGE)):
        face.box(half,z,2*half,d,h,c,d/2)
    if m.detail:
        for j in range(17):
            face.box(.18+.39*j,14.88,.14,.21,.25,"674439",.305)
    for x in (-3.20,3.20):
        for a,b,z in ((front,step,15.4),(step,back,10)):
            m.box(x,(a+b)/2,z,.19,b-a,.18,"8e7970")
    for y,z in ((step-.11,15.4),(back-.11,10)):
        m.box(0,y,z,6.2,.2,.18,"8e7970")
    for x,y in ((-.96,-2.2),(.85,-2.2),(.22,2.9)):
        m.box(x,y,15.4,1.05,1.43,.19,metal("948a83"))
        m.box(x,y,15.59,.9,1.29,.08,glass("768596"))
        if m.detail:
            m.box(x,y,15.67,.055,1.3,.045,IRON)
    for x,y,z in ((-2.69,3.65,15.4),(2.56,-5.8,15.4),(-2.03,6.4,10)):
        m.box(x,y,z,.63,.74,.69,brick("895143"))
        m.box(x,y,z+.69,.75,.86,.11,"aca39a")
        for offset in (-.16,.16):
            m.column(x+offset,y,z+.8,.105,.22,IRON,8)
