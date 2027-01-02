"""Chelsea Square corner. Local +Y points up Ninth Avenue."""
from art import brick, metal, glass, room_window, window

PLACE = dict(name="368 West 23rd Street", at=[-74.00127402, 40.74622834],
             angle=-28.32, group="building", replace=[[0, 0, 3, 3]],
             view=[-.7, .3, 9.7, 20.19, 46, 132])

iron = metal("423c3b")
edge = metal("70635b")
red = brick("ba7059")
wine = "872940"
roof = "c9c4b9"
ring = [(-2.009,-11.973), (4.895,-11.971), (4.893,-4.619),
        (4.891,8.558), (4.890,11.427), (-3.273,11.425),
        (-5.171,9.976), (-5.168,-9.648), (-2.010,-9.647)]


def opening(m, wall, x, z, w, h, pair=False):
    wall.panel(x, z-.09, w+.18, h+.18, iron)
    wall.panel(x, z, w, h, room_window("526574", *wall.pt(x, z)), .065)
    if m.detail:
        wall.box(x, z-.16, w+.3, .21, .12, "84665a", .07)
        wall.panel(x, z+h*(.73 if pair else .49), w, .07, iron, .095)
        if pair:
            wall.panel(x, z, .085, h, iron, .1)
        wall.panel(x, z+h+.1, w+.2, .16, "945346")


def cafe(m, a, b, count, door=-1):
    wall = m.wall(a, b)
    length = wall.length
    pitch = length/count
    mid = length/2
    wall.box(mid, 2.53, length, .34, .39, wine, .13)
    wall.box(mid, 2.48, length, .33, .05, "f6dab6", .13)
    for i in range(count):
        s = (i+.5)*pitch
        start = .05 if i == door else .39
        paint = window("947968") if i == door or i%5 == 1 else glass("605a55")
        wall.panel(s, start, pitch-.12, 2.45-start, paint)
        if m.detail:
            wall.box(s, start-.05, pitch-.07, .13, .07, edge, .05)
            wall.panel(s, start, .055, 2.46-start, iron, .07)
            wall.box(i*pitch+.06, 0, .105, .145, 2.5, iron, .035)
            if i == door:
                for dx in (-.14, .14):
                    wall.box(s+dx, .9, .045, .10, .44, "c6ab81", .13)
            else:
                wall.panel(s, 2.08, .25, .14, "e3b76d", .09)
    if door >= 0:
        x = (door+.5)*pitch
        wall.box(x, 2.46, pitch+.12, .77, .25, wine, .36)
        wall.arch(x, 2.45, pitch+.10, 1.02, wine, .76)
    if m.detail:
        for i in range(2*count+1):
            s = i*pitch/2
            m.beam(wall.pt(s, 2.92, .3), wall.pt(s, 3.26, -.76), .032, "ccac92", 4)
        m.quad(wall.pt(0,2.92,.3), wall.pt(length,2.92,.3),
               wall.pt(length,3.26,-.76), wall.pt(0,3.26,-.76), "aa8979")


def build(m):
    m.prism(ring, 0, 2.9, "373232", cap="867b70")
    cafe(m, ring[4], ring[5], 5, 3)
    cafe(m, ring[5], ring[6], 1)
    cafe(m, ring[6], ring[7], 11, 6)
    cafe(m, ring[7], ring[8], 2, 0)
    west = m.wall((-2.01,9.71), (-2.01,-11.973))
    north = m.wall((4.89,9.71), (-2.01,9.71))
    rear = m.wall((-2.009,-11.973), (4.895,-11.971))
    # Above the glass enclosure the brick shaft has a square corner.
    m.prism([ring[0], ring[1], ring[2], ring[3], (4.89,9.71), (-2.01,9.71)],
            2.9, 16.8, red, cap=roof)
    m.box(1.44, 7.705, 16.8, 6.9, 4.01, .4, red, top=roof)
    m.box(1.44, -1.035, 16.8, 6.9, 13.47, 3.1, red, top=roof)
    for wall, span, offset in [(north, 6.65, 1.75), (west, 6.7, 3.1)]:
        s = span/2+.09
        # Carry each fascia through the sloped awning to the enclosure roof.
        for post in (s-2.45, s, s+2.45):
            wall.box(post, 2.88, .12, .12, .41, iron, offset-.21)
        wall.box(s, 3.27, span, .2, .64, iron, offset-.21)
        wall.panel(s, 3.34, span-.16, .49, "ead9b6", offset-.08)
    for floor in range(4):
        z = 4.05+floor*3.12
        for face in (north, west):
            face.panel(face.length/2, z-.43, face.length, .19, "804e42")
        for s in (1.5, 5.27):
            opening(m, north, s, z+.12, 1.16, 1.93)
            if m.detail:
                north.box(s, z-.38, .94, .37, .42, "b7a999", .17)
                for dz in (.07,.16,.25,.34):
                    north.panel(s, z-.38+dz, .76, .04, iron, .38)
        for s in (8.18, 14.84):
            opening(m, west, s, z-.26, 1.72, 2.52, True)
        opening(m, west, 20.29, z+.13, .87, 1.94)
        for s in (1.31, 4.83):
            opening(m, rear, s, z+.16, 1.29, 1.88)
        deck = z-.41
        west.box(11.51, deck, 9.65, 1.55, .18, "91847a", .75)
        west.box(11.51, deck+.1, 9.7, .16, .11, "c7bbae", 1.51)
        west.box(11.51, deck+1.19, 9.65, .075, .08, iron, 1.5)
        for j in range(7):
            s = 6.72+j*1.596
            west.box(s, deck+.18, .059, .06, 1.01, iron, 1.5)
            if j in (0,6):
                west.box(s, deck+1.19, .07, 1.51, .08, iron, .75)
            if m.detail and j < 6:
                for k in range(1,5):
                    west.box(s+k*.319, deck+.18, .035, .04, 1.01, edge, 1.5)
                if (j+floor*2)%5 < 2:
                    west.box(s+.8, deck+.19, .87, .36, .31, "945e47", 1.22)
                    west.box(s+.8, deck+.50, .93, .42, .24+j*.04, "63724b", 1.22)
    # Deep bracketed eave with a lighter folded coping.
    for wall, n in ((west, 20), (north, 7)):
        length = wall.length
        for z, out, h, color in ((15.92,.16,.15,iron),(16.07,.12,.46,edge),
                                 (16.53,.62,.19,iron),(16.72,.68,.12,edge)):
            wall.box(length/2, z, length, out, h, color, out/2)
        for i in range(n):
            s = (i+.5)*length/n
            wall.box(s, 16.08, .23, .53, .46, iron, .27)
            if m.detail:
                wall.box(s, 16.39, .33, .63, .13, edge, .32)
    m.box(-2.32,10.02,16.53,.62,.62,.29,iron)
    pent = m.wall((-2.01,5.7), (-2.01,-7.77))
    for s in (1.03, 4.72, 10.83):
        opening(m, pent, s, 17.12, 1.72, 2.16, True)
    for y, sign in ((5.7,1),(-7.77,-1)):
        end = m.wall((1.44+sign*3.45,y),(1.44-sign*3.45,y))
        opening(m, end, 2.15, 17.34, 2.37, 2.21, True)
        opening(m, end, 5.43, 17.34, .97, 1.88)
    for y,z in ((9.46,17.2),(-11.72,16.8)):
        m.box(1.44,y,z+.91,6.65,.07,.07,iron)
        for j in range(9):
            m.box(-1.82+j*.81,y,z,.06,.06,.92,iron)
    m.box(-1.47,-1.16,19.9,1.12,2.13,1.17,brick("95523f"))
    m.box(-1.47,-1.16,21.07,1.29,2.28,.17,edge)
    for y in (-2.65,-4.05):
        m.box(.23,y,19.9,1.32,1.11,.59,metal("8c9291"))
        m.column(.23,y,20.49,.41,.08,iron,10)
    m.box(2.28,-3.16,19.9,1.8,2.7,.27,edge)
    m.box(2.28,-3.16,20.17,1.54,2.44,.1,glass("82939e"))
    if m.detail:
        for y in (-4,-3.16,-2.32):
            m.box(2.28,y,20.27,1.63,.07,.06,edge)
