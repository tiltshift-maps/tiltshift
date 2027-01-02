"""41 and 43 on East 28th. Local x runs along the storefronts."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="41 East 28th Street", group="building",
             at=[-73.98449008, 40.74374070], angle=-28.9285,
             replace=[[0, 0, 2, 2]], frame=320, view=[0, -10.8, 12.4, 21.10, 32, 29])

stone = ashlar("c1b49c")
edge = "d9ccb2"
shade = "938674"
iron = metal("383739")
zinc = metal("918f85")
tar = "55565a"
half, end = 6.396, 13.268


def build(m):
    # The street wall is faced in stone, with the sash plane behind the piers.
    m.box(0, .09, 0, 2*half, 2*end-.18, 23.2, brick("946b57"), top=tar)
    front = m.wall((0, -end+.18), (half, -end+.18))

    def face(x, z, w, h, paint, out):
        assert min(w, h, out) > 0
        front.box(x, z, w, out, h, paint, out/2)

    face(0, 0, 2*half, 22.9, stone, .06)
    for x,w in [(-5.94,.91), (-3.47,.82), (3.47,.82), (5.94,.91)]:
        face(x, 4.02, w, 18.06, stone, .18)
        if m.detail:
            face(x, 4.33, w+.006, .085, edge, .205)
            face(x, 21.91, w+.006, .13, edge, .21)

    # Single side lights flank a plate-glass center with operable end sashes.
    units = {(0,-2.31), (1,2.31), (1,4.68), (2,-2.31),
             (3,-2.31), (4,2.31), (4,-2.31)}
    for i in range(6):
        z = 4.56 + 2.946*i
        for x,w in [(-4.68,1.58),(0,6.08),(4.68,1.58)]:
            face(x,z,w,2.04,iron,.09)
            face(x,z-.13,w+.02,.13,edge,.22)
            if m.detail:
                face(x,z+2.04,w,.09,shade,.14)
                face(x,z-.27,w,.05,shade,.10)
        for j,(x,w) in enumerate([(-4.68,1.4),(-2.31,1.28),(0,3.16),(2.31,1.28),(4.68,1.4)]):
            tint = ("435561","536976","374854")[(i+j*2)%3] if x else "477477"
            face(x,z+.09,w,1.86,room_window(tint,x,-end,z),.115)
            if x:
                face(x,z+1,w,.065,iron,.145)
            elif m.detail:
                face(0,z+.09,.045,1.86,metal("708887"),.135)
            if m.detail and (i,x) in units:
                face(x,z+.10,.59,.39,zinc,.49)
                face(x,z+.15,.48,.28,iron,.51)
                for k in range(3):
                    face(x,z+.19+k*.075,.43,.025,"797771",.525)

    # Left apartment vestibule, locksmith and wider deli.
    for x,w in [(-5.995,.8),(-4.03,.89),(.65,.40),(6.12,.55)]:
        face(x,0,w,4,stone,.2)
    for x,w in [(-5.04,1.11),(-1.57,4.01),(3.35,4.96)]:
        face(x,0,w,2.93,iron,.10)
        door = x if x < -4 else x-w/2+.64
        face(door,.07,.95,2.24,glass("394c50"),.13)
        face(x,2.44,w-.19,.39,glass("627879"),.14)
        if m.detail:
            face(door+.32,.87,.055,.57,zinc,.19)
            face(door,.07,.95,.17,zinc,.16)
        if x > -4:
            dx = x+.61
            face(dx,.4,w-1.46,1.93,room_window("425960",dx,-end,.4),.13)
            face(dx,.33,w-1.38,.07,zinc,.2)
            face(dx,.4,.08,1.93,iron,.16)
            face(x,2.96,w,.96,"ded9ca" if x<0 else "763c34",.32)
            face(x,3.88,w,.08,zinc,.36)
        else:
            face(x,2.94,w,.82,stone,.21)
            if m.detail:
                face(-4.09,2.54,.19,.48,iron,.39)
                face(-4.09,2.62,.13,.32,"ffd994",.406)
    face(0,4,12.78,.17,edge,.28)

    for z,h,out,c in [(22.08,.16,.25,shade),(22.24,.20,.45,edge),
                      (22.44,.10,.51,zinc),(22.54,.66,.19,stone)]:
        face(0,z,12.78,h,c,out)
    m.box(0,-13.08,23.2,6,.38,.25,stone,top=zinc)
    if m.detail:
        # Abstract raised boss and small flanking blocks in lieu of relief art.
        face(0,22.65,.49,.43,edge,.27)
        for x in (-.49,.49):
            face(x,22.66,.37,.16,edge,.24)

    # Rear elevation and west light court in the break in No. 37.
    rear = m.wall((0,end),(-half,end))
    court = m.wall((-half,0),(-half,-1))
    for wall, centers in [(rear,(-5,-3,-1,1,3,5)),(court,(-2,.0,1.95))]:
        for i in range(6):
            z=4.68+2.946*i
            for s in centers:
                if m.detail:
                    wall.box(s,z,1.29,.08,1.82,iron,.04)
                wall.box(s,z+.08,1.13,.11,1.66,room_window("495967",*wall.pt(s,z)),.055)
                if m.detail:
                    wall.box(s,z-.11,1.42,.21,.11,shade,.105)
                    wall.box(s,z+.87,1.13,.14,.06,iron,.07)
    roof(m)


def roof(m):
    for x in (-6.29,6.29):
        m.box(x,0,23.2,.21,26.15,.34,shade,top=zinc)
    m.box(0,13.16,23.2,12.78,.21,.34,shade,top=zinc)
    m.prism([(-6.396,4.83),(1.46,4.83),(1.46,8.71),(-3.10,8.71),
             (-3.10,11.4),(-6.396,11.4)],23.2,25.5,brick("906856"),cap="9e9990")
    m.box(4.73,2.84,23.2,3.33,9.47,4,"a59d90",top="d7d4c9")
    for x in (-2.18,-.41,.83):
        m.box(x,4.78,23.36,.93,.12,1.83,glass("435863"))
    for y in (-.66,1.65,3.96,6.27):
        m.box(3.01,y,24.11,.12,1.55,1.73,glass("4a5e64"))
    # Drum on a continuous support with a shallow cap.
    x,y=-4.45,2.94
    n=16 if m.detail else 10
    m.box(x,y,23.2,2.86,2.86,.73,iron)
    m.column(x,y,23.93,1.42,2.55,"866449",n,cap=False)
    m.column(x,y,26.48,1.42,.63,metal("635953"),n,upper=.09)
    if m.detail:
        for z in (24,24.54,25.32,26.17,26.4):
            m.column(x,y,z,1.45,.065,iron,n)
    # Front terrace and low service equipment.
    m.box(.6,-8.53,23.2,6.5,5.66,.12,"957f68")
    for x in (-2.41,3.61):
        m.box(x,-8.54,23.32,.43,5.37,.48,"594c43",top="526345")
    for x,y in [(-4.46,-7.85),(-4.46,-5.88),(1.95,-3.85)]:
        m.box(x,y,23.2,1.29,1.43,.68,zinc)
        if m.detail:
            m.column(x,y,23.88,.47,.08,iron,10)
            m.column(x,y,23.96,.15,.05,zinc,8)
