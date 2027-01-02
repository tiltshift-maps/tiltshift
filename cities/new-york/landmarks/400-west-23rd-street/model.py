"""West 23rd and Ninth. Local x follows 23rd towards the avenue."""
from art import glass, metal, room_window

W, J, E = -18.309, -4.927, 12.055
S, K, N = -12.757, -1.158, 17.027
PLACE = dict(name="400 West 23rd Street", group="building",
             at=[-74.00179659, 40.74636234], angle=-29.064607,
             view=[3, 6, 12, 19.6, 48, -105], frame=365, replace=[[0, 0, 2, 2]])

skin = "906d5e"
iron = metal("443b38")
rim = "d3c2ad"
tar = "514e50"
sills = (4.93, 8.96, 12.79, 16.62, 20.45)


def opening(m, wall, s, z, w=1.21, h=2.15, vent=False):
    wall.panel(s, z-.07, w+.2, h+.2, "392f2d", .045)
    wall.panel(s, z, w, h, room_window("536572", *wall.pt(s,z)), .085)
    if m.detail:
        wall.box(s, z-.14, w+.26, .2, .12, rim, .082)
        wall.panel(s, z+h*.46, w, .085, iron, .13)
    if vent:
        wall.panel(s, z-.8, .97, .55, rim, .055)
        wall.panel(s, z-.75, .86, .44, iron, .09)
        if m.detail:
            for i in range(1,4):
                wall.panel(s, z-.75+i*.1, .85, .035, "897871", .13)


def escape(m, wall, s):
    for i, sill in enumerate(sills):
        z = sill-.53
        wall.box(s, z, 3.46, 1.04, .13, iron, .52)
        wall.box(s, z+1.05, 3.46, .075, .08, iron, 1)
        for d in (-1.67,1.67):
            wall.box(s+d, z+.12, .07, .08, .95, iron, 1)
            if m.detail:
                wall.box(s+d, z+1.05, .075, 1, .08, iron, .51)
                m.beam(wall.pt(s+d,z-.69),wall.pt(s+d,z,.95),.052,iron,4)
        if m.detail:
            for j in range(1,14):
                wall.box(s-1.67+j*3.34/14, z+.12, .044, .045, .94, iron, 1)
        if i:
            bottom = sills[i-1]-.4
            for depth in (.27,.84):
                m.beam(wall.pt(s-1.26,bottom,depth),wall.pt(s+1.26,z,depth),.069,iron,4)
            if m.detail:
                for j in range(1,14):
                    wall.box(s-1.26+2.52*j/14,bottom+(z-bottom)*j/14,.235,.62,.064,iron,.56)
    if m.detail:
        for d in (-.31,.31):
            wall.box(s+d,2.64,.055,.065,2.81,iron,1.09)
        for i in range(9):
            wall.box(s,2.72+i*.31,.64,.06,.045,iron,1.09)


def clinic(m, wall, length, bays):
    wall.box(length/2, .01, length, .14, 3.34, "e8e6db", .06)
    wall.box(length/2, 3.35, length, .34, .86, "f9f7ea", .16)
    for s,w,door in bays:
        z = .08 if door else .77
        wall.panel(s,z,w,3.29-z,glass("53727a" if door else "99b9bb"),.18)
        if m.detail:
            wall.panel(s,2.71,w,.075,"d3d5ce",.23)
            if door:
                wall.panel(s,.1,.07,2.61,rim,.23)
            else:
                wall.panel(s,3.48,w*.73,.59,"809095",.36)
                for j in range(4):
                    wall.panel(s,3.55+j*.13,w*.73,.045,"cfd4ce",.40)


def build(m):
    # Keep the roof of the lower hall continuous behind the corner block.
    m.prism([(W,S),(E,S),(E,K),(W,K)],0,7.5,skin,cap=tar)
    m.prism([(J,K),(E,K),(E,N),(J,N)],0,24.4,skin,cap=tar)
    # A shell cut leaves an open section. Close the shared plane above
    # the low roof with a single face, without adding volume on either lot.
    m.quad((W,K,7.5),(J,K,7.5),(J,K,22.3),(W,K,22.3),"938479")
    avenue = m.wall((E,K),(E,N))
    street = m.wall((E,N),(J,N))
    back = m.wall((J,K),(E,K))
    for i,z in enumerate(sills):
        for j,s in enumerate((1.92,5.57,9.16,11.71,14.18,16.39)):
            opening(m,avenue,s,z,.76 if j==3 else 1.23,2.12,j in (2,4,5) and i!=1)
        for s in (1.95,5.28,8.58,12.04,15.09):
            opening(m,street,s,z,1.26,2.12,s!=5.28 and i!=1)
        if i:
            for s in (2.35,5.14,10.76,14.43):
                opening(m,back,s,z)
    escape(m,avenue,15.42)
    escape(m,street,12.32)
    clinic(m,avenue,18.19,[(2,2.38,0),(5.7,2.43,0),(9.25,2.53,0),
                            (12.83,2.65,0),(16.01,1.99,1)])
    clinic(m,street,9.28,[(1.98,2.62,0),(5.17,2.44,0),(7.95,1.61,0)])
    street.panel(11.54,.04,2.52,3.44,iron)
    street.panel(11.54,.12,1.87,2.88,glass("394850"),.1)
    street.box(11.54,3.07,3.18,1.91,.51,"753e44",.94)
    street.panel(15.14,.12,3,3.16,glass("445761"))
    street.box(15.14,3.32,3.37,.4,.69,iron,.18)
    for s in (11.54,14.56,15.72):
        street.panel(s,.1,.09,2.99,rim,.15)

    # Low retail return with a screen above the shop.
    low = m.wall((E,S),(E,K))
    low.box(5.8,3.18,11.56,.39,.76,"a84135",.2)
    for j in range(4):
        s = 1.5+j*2.86
        low.panel(s,.14,2.55,3,glass("405157"))
        if m.detail:
            low.panel(s, .14,.08,3,iron,.1)
            low.panel(s,2.61,2.55,.1,iron,.1)
    low.box(5.8,4,11.56,.16,3.55,"806353",.06)
    for wall in (avenue,street,back,low):
        z = 7.5 if wall is low else 24.4
        wall.box(wall.length/2,z-.16,wall.length,.29,.19,rim,-.075)
    for s in (2.39,16.44):
        avenue.box(s,24.39,1.55,.53,.95,skin,-.26)
        avenue.box(s,25.34,1.59,.58,.09,rim,-.26)

    # Surveyed dogleg over the stair core, shifted with its host.
    m.prism([(J,7.78),(-1.06,7.78),(-1.06,10.26),(-.01,10.26),
             (-.01,12.06),(J,12.06)],24.4,28.6,skin,cap="615b59")
    for x,y,w,d,z in ((-1.9,14.62,5.12,3.07,24.4),(-1.82,1.45,5.2,4.24,24.4),
                      (6.44,.96,8.11,3.36,24.4),(-1.53,5.63,4.07,2.42,24.4),
                      (-10.6,-7.62,10.8,4.3,7.5)):
        m.box(x,y,z,w,d,.32,"897f76",bottom=False)
        m.box(x,y,z+.32,w-.26,d-.26,.13,glass("394652"),bottom=False)
        if m.detail:
            for i in range(1,round(w)):
                m.box(x-w/2+w*i/round(w),y,z+.45,.065,d-.22,.055,iron,bottom=False)
    for x,y in ((2.1,8.9),(3.42,8.9),(6.1,11.1),(-3,3.7),(8.7,6.5)):
        m.column(x,y,24.4,.29,.71,metal("aaa39b"),8)
        m.column(x,y,25.11,.39,.14,metal("ccc4af"),8)
    m.box(.94,6.66,24.4,1.6,2.64,1.37,metal("8a847d"),bottom=False)
    m.box(.94,6.66,25.77,1.75,2.78,.13,"bdb5a6",bottom=False)
    if m.detail:
        for i in range(4):
            m.box(.94,5.32,24.66+i*.26,1.34,.07,.11,iron)
        for x in (-16,-12,-8,-4,0,4,8):
            m.box(x,-12,7.5,.09,.09,.95,iron)
        m.box(-4,-12,8.44,24,.08,.08,iron)
