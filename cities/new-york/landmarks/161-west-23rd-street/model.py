from math import pi, sin, cos
from art import glass, metal, room_window, brick

PLACE = dict(name="161 West 23rd Street", group="building",
             at=[-73.9948055, 40.74406278], angle=-28.98,
             replace=[[0, 0, 2, 2]], view=[0, -13, 9, 20.65, 48, 32])

F = -15.12
W = 7.375
iron = metal("414452")
edge = metal("686979")
navy = "252738"
sash = metal("302e33")


def build(m):
    def block(x, y, z, w, d, h, paint):
        assert min(w, d, h) > .018
        m.box(x, y, z, w, d, h, paint)

    def face(x, z, w, h, paint, out=.08, depth=.12):
        block(x, F-out+depth/2, z, w, depth, h, paint)

    # Two abutting roofs, with the street vestibules recessed into the base.
    block(0, -3.83, 0, W, 20.66, 5, brick("917268"))
    block(0, 10.8105, 0, W, 8.621, 5.8, brick("95796f"))
    block(0, -4.31, 5, W, 21.62, 13.4, brick("9c796b"))
    face(0, 5.01, 7.36, 12.35, "da6956", .045, .09)
    for a,b in [(-W/2, -.64), (.64, 1.79), (3.28, W/2)]:
        face((a+b)/2, 0, b-a, 5, navy, 0, .96)
    face(0, 3.46, 1.28, 1.54, navy, 0, .96)
    face(2.535, 3.8, 1.49, 1.2, navy, 0, .96)
    face(0, .04, 1.26, 2.75, metal("ad8150"), -.73, .26)
    face(0, 2.79, 1.26, .66, sash, -.73, .26)
    face(2.535, .04, 1.46, 3.75, glass("405460"), -.29, .72)
    face(-2.1, 1.1, 2.23, 1.24, iron)
    face(-2.1, 1.18, 2.09, 1.08, glass("755463"), .105, .05)
    for x in (1.86, 2.54, 3.21):
        face(x, .04, .075, 3.75, sash, -.22, .12)
    face(2.54, 2.54, 1.46, .1, sash, -.19, .15)
    if m.detail:
        face(.45, 1, .055, .42, edge, -.66, .1)
        face(2.44, 1, .045, .65, edge, -.15, .16)
        for x in (-3.43, -.83, .89, 1.58, 3.49):
            face(x, .2, .06, 3.05, iron, .05)
        for x in (-2.76, -2.51, -2.26, -2.01, -1.76, -1.51):
            face(x, 1.21, .06, 1, "926979", .14, .06)
    # Canvas slope and hanging edge over the club window.
    count = 15 if m.detail else 1
    for i in range(count):
        a = -3.55 + 4.41*i/count
        b = -3.55 + 4.41*(i+1)/count
        cloth = "e1daca" if i%2 else "91b2c0"
        m.quad((a,F-.85,2.97),(b,F-.85,2.97),(b,F+.02,3.31),(a,F+.02,3.31),cloth)
        face((a+b)/2, 2.77, b-a, .22, cloth, .87, .06)
    face(-1.345, 2.69, 4.41, .08, "88455b", .88, .08)

    # Broad loft glazing with unequal transom and kick panels.
    face(0, 5.05, 6.58, 3.67, sash, .11)
    for x in (-2.16, 0, 2.16):
        face(x, 5.12, 2.09, 3.53, room_window("65818c", x, F, 5.12), .16, .08)
    for z in (5.54, 8.04):
        face(0, z, 6.5, .065, iron, .21, .08)
    if m.detail:
        face(-.57, 8.07, .065, .59, iron, .24, .1)
        face(0, 4.93, 7.32, .1, edge, .15, .19)

    for x in (-1.84, 1.84):
        for z,h in ((9.86, 2.66), (13.89, 2.16)):
            face(x, z-.15, 2.01, h+.32, edge, .14)
            face(x, z-.07, 1.79, h+.15, iron, .18, .08)
            face(x, z, 1.54, h, room_window("607b87", x,F,z), .21, .06)
            face(x, z-.22, 2.12, .14, iron, .33, .31)
            face(x, z+h+.09, 2.06, .12, edge, .25, .16)
            face(x, z+h-.61, 1.61, .085, sash, .26, .08)
            face(x, z, .078, h-.61, sash, .265, .09)
            if m.detail:
                face(x, z+.39*(h-.61), 1.62, .055, sash, .29, .1)
                for s in (-1, 1):
                    face(x+s*.82, z, .092, h, sash, .25, .1)
                    face(x+s*.89, z-.085, .055, h+.17, "84818a", .216, .09)
                    face(x+s*.83, z-.39, .26, .17, edge, .22, .2)
                    face(x+s*.83, z-.43, .28, .055, iron, .24, .22)

    # Linked roundels beneath five pairs of modillions.
    for z,h,o,c in ((16.68,.11,.18,iron),(16.79,.45,.13,edge),
                    (17.24,.11,.23,iron),(17.35,.6,.16,iron),
                    (17.95,.18,.51,iron),(18.13,.12,.59,edge),(18.25,.15,.62,iron)):
        face(0,z,7.35,h,c,o,o+.04)
    for x in (-3.24,-1.62,0,1.62,3.24):
        for dx in (-.14,.14):
            face(x+dx,17.36,.18,.59,edge,.44,.33)
            if m.detail:
                face(x+dx,17.74,.215,.13,iron,.49,.27)
                face(x+dx,17.31,.205,.09,edge,.37,.31)
    if m.detail:
        for i in range(19):
            x = (i-9)*.375
            pts = [(x+.16*cos(j*pi/4), F-.14, 17.01+.16*sin(j*pi/4)) for j in range(8)]
            for a,b in zip(pts,pts[1:]+pts[:1]):
                m.beam(a,b,.037,iron,4)

    for z in (6.09,10.14,14.05):
        for x in (-2.22,0,2.22):
            block(x,6.53,z,1.34,.12,2.24,iron)
            block(x,6.6,z+.1,1.16,.08,2.04,room_window("536e7a",x,6.5,z))
            if m.detail:
                block(x,6.66,z+1.1,1.21,.08,.07,sash)
                block(x,6.6,z-.08,1.51,.33,.1,"bda998")

    for lo,hi,z in ((F,6.5,18.4),(6.5,15.121,5.8)):
        block(0,(lo+hi)/2,z,7.31,hi-lo,.07,"aaa7a3")
        for x in (-3.56,3.56):
            block(x,(lo+hi)/2,z+.07,.17,hi-lo,.26,"c4bcb1")
        block(0,hi-.09,z+.07,6.95,.18,.26,"c4bcb1")
    block(0,-10.45,18.47,6.73,1.19,.39,iron)
    block(0,-10.45,18.86,6.57,1.04,.06,glass("485866"))
    if m.detail:
        for i in range(-5,6):
            block(i*.62,-10.45,18.92,.05,1.06,.055,edge)
    for x,y,z in ((-1.84,-5.6,18.47),(2.17,-4.1,18.47),(-.9,2,18.47),(1,10,5.87)):
        block(x,y,z,1.56,2,.25,"d1cac0")
        block(x,y,z+.25,1.32,1.76,.39,metal("898982"))
        block(x,y,z+.64,1.41,1.85,.08,metal("bfbbb2"))
        if m.detail:
            m.column(x,y,z+.72,.5,.07,iron,12)
            for i in range(-3,4):
                block(x,y+i*.115,z+.79,.97,.048,.044,edge)
        else:
            m.column(x,y,z+.72,.5,.114,iron,8)
