"""Gansevoort, south side. Local +Y points out toward the plaza."""
from art import brick, glass, metal, room_window

PLAN = [(-4.125, -11.56), (3.35, -11.81), (4.12, 11.69), (-3.37, 11.69)]
PLACE = dict(name="32 Gansevoort Street", at=[-74.00587427, 40.73921204],
             group="building", angle=.474, view=[.35, 7, 9.5, 20.65, 62, -166],
             replace=[[0, 0, 3, 4]])

iron = metal("302e30")
rail = metal("232934")
stone = "928477"
wood = "875238"


def build(m):
    m.prism(PLAN, 0, 18.8, brick("ad8364"), cap="bfb7a8")
    # Pale street face over darker common brick.
    def front(x, z, width, height, paint, depth=.1, out=0):
        m.box(.375+x, 11.69+out+depth/2, z, width, depth, height, paint)

    front(0, 3.78, 7.47, 14.97, brick("e2b677"), .055)
    front(0, 0, 7.46, 3.78, iron, .09)
    for x in (-3.45, -1.35, 1.08, 3.42):
        front(x, 0, .4 if abs(x)>3 else .19, 3.62, rail, .2)
        if m.detail:
            for d in (-.055, .055):
                front(x+d, .29, .038, 3.08, metal("5d5850"), .055, .195)
            for z in (0, 3.36):
                front(x, z, .32, .24, iron, .255)
    front(0, 3.57, 7.48, .24, rail, .24)
    for x, w in ((-2.26, 1.58), (-.13, 2.17)):
        front(x, .09, w, 3.43, room_window("708283", x, 11.69, .09), .06, .09)
    front(2.17, .04, 1.89, 2.63, wood, .065, .09)
    front(2.17, 2.75, 1.89, .76, glass("546062"), .06, .09)
    for x in (1.7, 2.64):
        front(x, .94, .72, 1.6, glass("454747"), .04, .155)
        if m.detail:
            front(x, .17, .72, .6, "633e30", .04, .155)
            front(x, .77, .81, .07, wood, .07, .15)
            front(x + (.32 if x<2 else -.32), 1, .05, .32, "bf9355", .095, .15)

    for i in range(4):
        level = 4.42+i*3.38
        sill = level+.23
        for x in (-2.44, 0, 2.44):
            w = 2.18 if x==0 else 1.18
            front(x, sill, w, 2.31, iron, .11, .05)
            front(x, sill+2.31, w+.18, .27, stone, .18, .05)
            front(x, sill-.12, w+.15, .12, stone, .2, .05)
            if m.detail:
                front(x, sill+2.58, w+.25, .07, "baaa91", .23, .05)
            for u in ([x] if x else [-.53, .53]):
                front(u, sill+.09, .91, 2.13,
                      room_window("53626a", u+.375, 11.69, sill), .045, .16)
                if m.detail:
                    front(u, sill+1.11, .93, .068, iron, .065, .2)
                    front(u, sill+2.14, .955, .09, rail, .055, .2)
        if i:
            for x in (-1.46, 1.46):
                front(x, sill+2.34, .53, .14, stone, .09, .05)
        escape(m, front, level, i)

    # Pressed-metal crown with a lowered section behind the roof stair.
    front(0, 17.93, 7.48, .13, iron, .24)
    for x,w in ((-2.89, 1.68), (1.38, 4.7)):
        front(x, 18.06, w, .64, iron, .39)
        front(x, 18.7, w, .26, rail, .58)
        if m.detail:
            front(x, 18.47, w, .09, "544942", .485)
            for j in range(round(w/.2)):
                front(x-w/2+.1+j*.2, 18.14, .09, .26, rail, .46)

    # Rear and exposed return openings are estimates.
    for a,b,n in ((PLAN[0], PLAN[1], 4), (PLAN[1], PLAN[2], 5)):
        wall = m.wall(a,b)
        for i in range(4):
            for j in range(n):
                s = (j+.5)*wall.length/n
                z = 4.98+3.38*i
                wall.box(s, z, 1.08, .12, 1.88, iron)
                wall.box(s, z+.1, .87, .08, 1.65,
                         room_window("556169", *wall.pt(s,z)), out=.09)
                if m.detail:
                    wall.box(s, z-.1, 1.21, .26, .12, stone)
                    wall.box(s, z+.9, .91, .12, .06, iron, out=.1)

    for a,b in zip(PLAN,PLAN[1:]):
        wall = m.wall(a,b)
        wall.box(wall.length/2, 18.8, wall.length, .16, .24, stone, out=-.08)
    m.box(.12, 4.1, 18.8, 2.14, 2.14, .32, iron)
    m.prism([(-.88,3.1),(1.12,3.1),(1.12,5.1),(-.88,5.1)],19.12,19.99,
            glass("859297"), roof=[(.05,4.03),(.19,4.03),(.19,4.17),(.05,4.17)])
    m.box(.12, 4.1, 19.99, .19, .19, .09, iron)
    for x,y in ((2,-4), (2,-6.25), (-1.7,-8)):
        m.box(x,y,18.8,1.13,1.35,.55,metal("898783"))
        if m.detail:
            m.column(x,y,19.35,.41,.065,iron,10)
            for d in (-.22,0,.22):
                m.box(x+d,y,19.41,.04,.7,.04,stone)
    m.column(-.4,-2.4,18.8,.16,.82,iron,8)


def escape(m, front, z, floor):
    front(0,z-.135,6.72,.135,rail,1.26)
    front(0,z+.98,6.72,.072,rail,.076,1.19)
    for x in (-3.31,3.31):
        front(x,z+.98,.075,.072,rail,1.19)
        front(x,z,.075,1,rail,.08,.15)
    for j in range(9):
        front(-3.31+j*.8275,z,.075,1,rail,.08,1.19)
    if m.detail:
        for j in range(1,32):
            if j%4 and (j<12 or j>20):
                front(-3.31+j*.8275/4,z,.032,1,rail,.04,1.21)
        for j in (3,4):
            for u,v in ((0,1),(1,0)):
                m.beam((.375-3.31+(j+u)*.8275,12.92,z),
                       (.375-3.31+(j+v)*.8275,12.92,z+1),.027,rail,4)
        for j in range(8):
            x = -2.72+j*.88
            m.beam((x,11.72,z-.52),(x,12.72,z-.1),.048,rail,4)
    rise = 3.38 if floor<3 else 4.24
    for y in (12.04,12.68):
        m.beam((.72,y,z),(-1.23,y,z+rise),.095,rail,4)
    for j in range(1,14,1 if m.detail else 2):
        m.box(.72-1.95*j/14,12.36,z+rise*j/14-.04,.22,.68,.06,rail)
    if floor==0:
        for x in (1.73,2.26):
            front(x,3.18,.055,5.58,rail,.055,1.255)
        for j in range(0,16,1 if m.detail else 2):
            front(2,3.22+j*.35,.55,.04,rail,.05,1.255)
    if floor==3:
        front(-1.6,18.66,.79,.14,rail,1.23)
        for x in (-1.96,-1.24):
            front(x,18.8,.065,.89,rail,.065,1.16)
            front(x,19.63,.065,.065,rail,1.21)
            front(x,18.8,.065,.89,rail,.065)
