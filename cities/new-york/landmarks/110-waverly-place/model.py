"""110 Waverly Place. Local +Y faces Waverly, +X is viewer's left."""
from art import brick, glass, metal, window, room_window, lit

PLACE = dict(name="110 Waverly Place · Babbo", at=[-73.99927637, 40.73229048],
             angle=-32.84866, group="building", view=[0, 12, 7.65, 20.92, 51, -154],
             replace=[[0, 0, 1, 1]],
             buildingCut=[[(-3.403, 1.24), (-2.77, 1.24), (-2.77, 14.04), (-3.403, 14.04)],
                          [(-3.401, -14.68), (-3.35, -14.68), (-3.35, -2.85), (-3.401, -2.85)]])


def build(m):
    box = m.box
    front = 14.689
    split = 3.60
    iron = metal("292735")
    chalk = "fff4de"
    trim = "d8c8b3"
    ochre = "dba971"
    lead = metal("676368")
    roof = "655e60"
    # Photogrammetric perimeter, retaining the slight skew of both party walls.
    west, east = (-3.404, split), (3.404, split)
    main = [west, east, (3.4025, front), (-3.4053, front)]
    tail = [(-3.4024, -14.688), (3.4053, -14.688), east, west]
    m.prism(main, 0, 14.31, brick("997569"), "52494a")
    m.prism(tail, 0, 8.71, brick("947364"), roof)
    for x in (-3.29, 3.29):
        box(x, 9.14, 14.31, .21, 11.08, .69, "887977", top=trim)
        box(x, -5.54, 8.71, .21, 18.28, .29, "897775", top=lead)
    box(0, -14.58, 8.71, 6.36, .2, .29, lead)
    box(0, 3.71, 14.31, 6.36, .22, .44, lead)

    def face(x, z, w, h, paint, out=.05, depth=.05):
        box(x, front + out, z, w, depth, h, paint)

    # Painted masonry, shop fascia and black sill course.
    face(0, 0, 6.8, 4.54, ochre, .012, .04)
    face(0, 4.54, 6.8, 9.77, brick("b1a9a7"), .012, .04)
    face(0, .01, 6.8, .15, iron)
    face(0, 2.63, 6.8, .21, "e7b982")
    face(0, 4.4, 6.81, .16, iron, .105, .23)
    face(0, 4.56, 6.81, .065, lead, .13, .27)
    for x in (-3.32, 3.32):
        face(x, 0, .095, 14, lead, .085, .11)

    # One-over-one sashes and paired louvered shutters.
    for level, (sill, height) in enumerate(((4.86, 2.24), (8.4, 1.69), (11.48, 1.58))):
        for i, x in enumerate((-2.1, 0, 2.1)):
            joinery = chalk if level == 0 else "6a5449"
            face(x, sill-.05, 1.04, height+.1, joinery, .068)
            occupied = (level, i) in ((0, 1), (2, 2))
            pane = (window if occupied else glass)(("4b6067", "465662", "536574")[i])
            face(x, sill, .88, height, pane, .102, .028)
            face(x, sill+height*.49, .96, .07, joinery, .135)
            face(x, sill-.1, 1.17, .095, trim, .111, .21)
            for side in (-1, 1):
                sx = x + side*.778
                face(sx, sill-.025, .46, height+.05, chalk, .089, .087)
                if m.detail:
                    for k in range(2):
                        base = sill+.04+k*height*.5
                        face(sx, base, .345, height*.5-.08, "d3cbbe", .14, .025)
                        for j in range(6):
                            face(sx, base+.05+j*(height*.5-.15)/6, .34, .036, chalk, .161, .025)
            if level == 0 and i == 0:
                face(x, sill, .66, .43, trim, .28, .45)
                face(x, sill+.06, .55, .31, lead, .51)
    for x in (-2.83, -.97, .97):
        m.beam((x, front+.04, 7.56), (x, front+.136, 7.56), .106, lead, 8)

    # Built-up cornice with larger end blocks, brackets and a fine dentil line.
    face(0, 13.55, 6.8, .92, "bfaa92", .065, .13)
    for z, d, h, color in ((13.51,.22,.1,trim), (13.73,.29,.09,chalk),
                            (14.23,.48,.16,trim), (14.39,.56,.11,chalk),
                            (14.5,.45,.38,trim), (14.88,.57,.12,lead)):
        face(0, z, 6.8, h, color, d/2, d)
    for i in range(14):
        x = (i-6.5)*.484
        face(x, 13.86, .22 if i in (0,13) else .15, .37, trim, .225, .24)
        if m.detail:
            face(x, 14.07, .205, .16, chalk, .298, .29)
            for offset in (-.11,.11):
                face(x+offset, 13.59, .09, .14, "e6d6b9", .145, .1)

    # Apartment door, glazed restaurant entrance and two flower boxes.
    face(2.32, .12, 1.15, 2.5, iron, .085)
    face(.74, .14, 1.17, 2.48, "9f714b", .073)
    face(.74, .17, .99, 2.36, iron, .109)
    face(.74, 1.12, .82, 1.26, glass("61473b"), .16)
    face(.74, .01, 1.43, .16, iron, .39, .83)
    for i, x in enumerate((-.79, -2.41)):
        face(x, 1, 1.3, 1.63, "b07b51", .09, .11)
        face(x, 1.1, 1.13, 1.46, window("624338") if i == 0 else glass("554039"), .17)
        face(x, .91, 1.24, .34, "efbe87", .24, .44)
        for j in range(5):
            m.column(x+(j-2)*.226, front+.32, 1.25, .16, .19+.08*(j%3),
                     ("506131","667d39","385238")[j%3], 6, upper=.115)
    if m.detail:
        for x in (2.07, 2.57):
            for z,h in ((.33,.67),(1.27,.94),(2.32,.21)):
                face(x, z, .398, h, "413842", .131)
                face(x, z+.045, .31, h-.09, "252330", .16)
        face(2.32, 1.12, .45, .063, metal("ccad6d"), .17)
        face(1.555, .66, .32, 1.41, iron, .135, .15)
        face(1.555, .75, .238, 1.23, trim, .23)
        for x in (.74, -.79, -2.41):
            for j in range(-2,3):
                face(x+j*.182, 1.18, .029, 1.24, iron, .224)
            for j in range(4):
                face(x, 1.25+j*.312, .86 if x>0 else 1.13, .031, iron, .221)
        for x in (-1.65, -.72, .21):
            m.beam((x,front+.1,4.42),(x,front+.39,4.21),.033,iron)
            m.column(x,front+.39,4.03,.109,.19,iron,7,upper=.05)
    for x in (2.26, 1.28, .047, -1.6, -3.14):
        z, s = (3.05, .35) if x>2 else (1.98,.167)
        face(x, z-.065, s+.05, .07, iron, .24, .24)
        face(x, z, s, s*1.4, lit("e5bc79"), .24, .19)
        m.column(x, front+.24, z+s*1.4, s*.8, s*.73, iron, 6, upper=.035)
    # Partly extended fabric canopy, unlettered.
    for sign in (1,-1):
        points = [(x, front+y, z+sign*.032) for x,y,z in
                  ((-3.17,.13,3.34),(1.42,.13,3.34),(1.42,.69,3.08),(-3.17,.69,3.08))]
        m.quad(*(points if sign==1 else points[::-1]), "262636")
    face(-.875, 2.886, 4.59, .23, "222131", .69, .075)
    for x in (-3.14,1.39):
        m.beam((x,front+.1,2.07),(x,front+.68,3.08),.035,iron)

    # Back court openings and the long lower service roof.
    for y, floors in ((3.6, (9.68,12.14)), (-14.688, (1.3,5.23))):
        for z in floors:
            for x in (-2.04, 0, 2.04):
                box(x,y-.04,z,1.04,.105,1.61,lead)
                box(x,y-.11,z+.08,.88,.055,1.43,window("435059") if z == 9.68 and x < 0 else room_window("435059",x,y,z))
                if m.detail:
                    box(x,y-.15,z+.78,.935,.04,.072,trim)
                    box(x,y-.1,z-.08,1.16,.27,.09,trim)
    for x,y,w,d,z,h in ((.56,12.85,3.6,1,14.31,.43), (2.33,10.6,.97,2.64,14.31,.64),
                         (-1.84,-2.3,1.32,1.45,8.71,.79),(.16,-10.98,2.78,2.16,8.71,.76),
                         (2.32,-12.87,1.03,1.36,8.71,.49)):
        box(x,y,z,w,d,h,"928b80",top="b6b1a5")
        for j in range(round(w)):
            cx = x+(j-(round(w)-1)/2)*w/round(w)
            m.column(cx,y,z+h,.365,.084,lead,10)
            if m.detail:
                m.column(cx,y,z+h+.084,.26,.043,iron,8)
    box(2.66,-4,8.71,.54,13.8,.34,lead,top="aaa6a0")
    box(-.61,-6.43,8.71,2.04,3.05,.29,lead,top=glass("57636a"))
    for i in range(5):
        box(-.61,-7.91+i*.74,9,2.06,.057,.06,"b0a99b")
    box(2.92,13.36,14.31,.52,.86,1.08,brick("825a49"),top=lead)
