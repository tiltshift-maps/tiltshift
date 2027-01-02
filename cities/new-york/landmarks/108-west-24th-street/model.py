"""West 24th is the positive Y face. All distances in metres."""
from art import glass, metal, room_window, window

PLACE = dict(name="Hampton Inn Manhattan-Chelsea", group="building",
             at=[-73.99309553, 40.7436445], angle=-28.982,
             view=[0, 4, 26, 19.05, 49, -139],
             replace=[[0, 0, 2, 2]])

X, Y = 7.573, 8.161
stone, slate = "d2c7b9", "555966"
alum, iron = metal("c7c8bf"), metal("373c47")


def rooms(m, side):
    wall = m.wall((side*X, side*Y), (-side*X, side*Y))
    step = 2.7
    for i in range(18):
        z = 3.9 + step*i
        # Dark spandrels turn alternately up the two outside reveals.
        wall.panel(X, z, 2*X, .84, slate, .027)
        wall.panel(.68 if i%2 else 2*X-.68, z+.84, 1.36, 1.86, slate, .027)
        if m.detail:
            wall.panel(X, z, 2*X, .055, "32323a", .051)
        for j in range(4):
            s = X + (j-1.5)*(3.62 if side == 1 else 3.46)
            tint = ("7394a4", "899eab", "687e90", "95a8ad")[(j*7+i*i+i//3)%4]
            pane = room_window(tint, *wall.pt(s, z+.84))
            wall.panel(s, z+.84, 1.29, 1.73, pane, .086)
            wall.panel(s, z+.33, 1.08, .44, iron, .067)
            if m.detail:
                wall.panel(s, z+.78, 1.41, 1.92, "413f41", .055)
                wall.box(s, z+.77, 1.46, .21, .082, alum, .092)
                wall.panel(s-.11, z+.86, .057, 1.71, alum, .114)
                for edge in (-.63, .63):
                    wall.panel(s+edge, z+.86, .04, 1.71, alum, .114)
                for k in range(3):
                    wall.panel(s, z+.41+k*.105, 1.02, .041, "626672", .103)


def lobby(m):
    w = m.wall((X,Y), (-X,Y))
    for sign in (-1, 1):
        for j in range(4):
            x = X+sign*(3.3+1.16*j)
            w.panel(x, .27, 1.1, 2.96, window("907c61") if j==3 else glass("546473"), .05)
            w.panel(x, 2.66, 1.12, .069, alum, .082)
            if m.detail:
                for k in range(4):
                    w.panel(x, 3.32+.11*k, 1.08, .055, alum, .06)
        m.box(sign*7.455, 11.73, 0, .22, 7.18, 3.62, "39373a", top=iron)
        m.box(sign*4.65, 13.32, 0, 4.75, 1.45, .36, "725447")
        for j in range(5):
            m.column(sign*(2.8+j*.92), 13.32, .36, .56, .29+.08*(j%2),
                     ("49663e","35593e")[j%2], 7, upper=.39)
        m.column(sign*1.51, 15.59, 0, .063, 3.41, alum, 8)
    m.box(0, 9.06, 0, 5.32, 1.84, 4.03, "333441")
    doors = m.wall((2.66,9.98), (-2.66,9.98))
    doors.panel(2.66, .02, 4.43, 2.88, alum)
    for j in range(4):
        doors.panel(1.1+1.04*j, .09, .97, 2.61, window("806e59") if j==1 else glass("856e5a"), .067)
    for sign in (-1, 1):
        flank = m.wall((sign*2.66,9.06-sign*.86), (sign*2.66,9.06+sign*.86))
        flank.panel(.86, .19, 1.45, 2.44, glass("93816a"))
    m.box(0, 12.43, 3.4, 3.14, 5.09, .54, iron)
    m.box(0, 15.45, 3.31, 3.33, 1.05, 1.21, slate)
    if m.detail:
        for x in (-2.42, 2.42):
            m.beam((x, Y, 4.36), (x*1.32, 10.4, 8), .048, alum)


def roof(m):
    for sign in (-1, 1):
        m.box(0, sign*(Y-.103), 52.8, 2*X, .206, .69, stone, top=alum)
        m.box(sign*(X-.103), 0, 52.8, .206, 2*Y-.412, .69, stone, top=alum)
    # Two short transverse service houses flank the taller central plant.
    for x, y, width, depth, h in [(-5.52, 0, 4.1, 2.56, 2.7), (5.1,-.13,4.94,2.02,2.8)]:
        m.box(x, y, 52.8, width, depth, h, "a29b90", top="cbc9bb")
        m.box(x, y, 52.8+h, width-.37, depth-.32, .09, "8b8982")
    m.box(0, -3.62, 52.8, 5.22, 9.04, 3.46, "847870", top="605e5e")
    m.box(0, -3.19, 56.26, 4.36, 4.36, .24, iron)
    n = 20 if m.detail else 12
    m.column(0,-3.19,56.5,1.96,2.17,"ae805c",n)
    for z in (56.53,57.53,58.55):
        m.column(0,-3.19,z,2,.085,iron,n)
    m.column(0,-3.19,58.67,2.12,.53,"ba906d",n,upper=.14)
    m.box(0, 6.03, 52.8, 5.12, 1.96, 1.18, "bdbbb2")
    for x in (-1.59,0,1.59):
        m.column(x,6.03,53.98,.64,.13,iron,10)
        if m.detail:
            m.column(x,6.03,54.11,.21,.08,alum,8)
    for x in (-4.9, 4.9):
        m.box(x,-4.47,52.8,1.54,3.68,.49,"8a8a84",top="aaa9a3")
        if m.detail:
            for j in range(7):
                m.box(x,-6+j*.51,53.29,1.39,.19,.07,iron)


def build(m):
    m.box(0,0,0,2*X,2*Y,3.9,"46444a",top=False)
    m.box(0,0,3.9,2*X,2*Y,48.9,stone,top="777675",bottom=False)
    for side in (1,-1):
        rooms(m, side)
    lobby(m)
    roof(m)
