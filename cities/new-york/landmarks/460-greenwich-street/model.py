"""The narrow Baylies loft at 460. Local +X looks out onto Greenwich."""
from art import brick, glass, metal, room_window, window

PLACE = dict(name="460 Greenwich Street", group="building",
             at=[-74.00973198, 40.72379447], angle=-7.71696,
             view=[7.5, 0, 8.1, 20.91, 43, -78], frame=320, detail=50,
             replace=[[0, 0, 1.6, 1.6]])

F, W = 11.2896, 7.5776
iron = metal("323238")
ivory, shade = "f5e7d0", "bcaa95"
stone, clay = "925e4c", "bd7153"


def build(m):
    fine = m.detail
    m.box(0, 0, 0, F*2, W, 19.68, brick("a44d39"), top="cbc5b9")

    # Face coordinates are distance along the street and outward relief.
    def face(y, z, width, height, color, out, depth, side=1):
        assert min(width, height, depth) > 0
        m.box(side*(F+out-depth/2), y, z, depth, width, height, color)

    def pane(y, z, width, height, paint, out, side=1):
        assert width > 0 and height > 0
        x = side*(F+out)
        a, b = y-side*width/2, y+side*width/2
        m.quad((x,a,z), (x,b,z), (x,b,z+height), (x,a,z+height), paint)

    for row in range(4):
        sill = 4.94+row*3.52
        for side in (1, -1):
            front = side == 1
            for i, y in enumerate((-2.55, -.85, .85, 2.55)):
                door = front and i == 0
                z = sill - (.26 if door else 0)
                h = sill+2.36-z
                w = 1.13 if door else 1.06
                paint = room_window(("466071","384958","526574")[(i+row)%3], side*F, y, z)
                face(y, z, w, h, iron, .049, .065, side)
                pane(y, z+.09, w-.16, h-.18, paint, .063, side)
                if fine:
                    face(y, sill+1.13, w-.08, .066, iron, .095, .056, side)
                    face(y, z-.12, w+.2, .12, stone, .163, .18, side)
                    if door:
                        face(y, z, .052, h, iron, .098, .064)
                    if row == 0 and i == 1 and front:
                        for j in range(-3,4):
                            face(y+j*.12, z, .026, h, iron, .13, .09)
                if front:
                    head = sill+2.36
                    face(y, head, 1.31, .29, brick("843e31"), .085, .10)
                    face(y, head-.045, .24, .40, stone, .158, .17)
                    if fine:
                        for sign in (-1, 1):
                            face(y+sign*.66, head-.14, .26, .21, stone, .14, .16)
                            for k in (1,2,3):
                                face(y+sign*(.12+k*.135), head+.015, .024, .25, clay, .101, .03)
                        face(y, head+.26, .29, .078, "ab7460", .18, .06)
        if fine:
            for z in (sill+1.93, sill+2.07):
                face(0, z, W-.05, .056, "8b4033", .031, .05)

        # Only the southern bay's share of the joint escape.
        d = sill-.33
        face(-2.67, d-.12, 2.22, .12, iron, 1.16, 1.2)
        face(-2.67, d+.91, 2.22, .055, iron, 1.15, .06)
        face(-1.59, d+.91, .06, .055, iron, 1.09, 1.11)
        for j in range(13 if fine else 4):
            y = -3.75+2.16*j/(12 if fine else 3)
            face(y, d, .038, .92, iron, 1.139, .04)
        for out in (.10, .58):
            face(-1.59, d, .04, .92, iron, out, .045)
        if fine:
            for y in (-3.52, -1.83):
                m.beam((F,y,d-.72), (F+1.02,y,d-.09), .046, iron, 4)
        if row < 3:
            for out in (.27,.93):
                m.beam((F+out,-3.72,d), (F+out,-1.86,d+3.43), .052, iron, 4)
            if fine:
                for j in range(1,14):
                    face(-3.72+j*1.86/14, d+j*3.43/14, .19, .05, iron, .95, .71)

    # Raised restaurant and separate loft door beneath a painted iron lintel.
    face(0, 0, W-.02, 4.43, shade, .066, .08)
    face(0, 4.03, W, .53, ivory, .24, .26)
    face(0, 4.56, W, .23, stone, .18, .20)
    face(0, 4.79, W, .14, "aa735e", .25, .27)
    for y in (-3.53,-1.65,0,1.65,3.53):
        w = .49 if abs(y)>3 else .17
        face(y, 0, w, 4.03, ivory, .226, .18)
        if fine:
            for z in (.86,1.88,3.53,3.92):
                face(y, z, w+.025, .08, "dfceb3", .261, .075)
            if w > .3:
                for k in (-1,0,1):
                    pane(y+k*.11, 2.04, .032, 1.39, shade, .24)
    for i,y in enumerate((-2.47,-.825,.825)):
        face(y,.34,1.47,3.67,ivory,.133,.08)
        pane(y,3.18,1.30,.66,glass("44434a"),.15)
        if i == 1:
            for sign in (-1,1):
                pane(y+sign*.35,1.04,.52,1.94,glass("343039"),.15)
                if fine:
                    pane(y+sign*.35,.48,.51,.44,shade,.15)
                    face(y+sign*.087,1.23,.032,.31,metal("cc985a"),.21,.09)
        else:
            pane(y,1.08,1.32,1.96,window("514744") if i == 2 else glass("374452"),.15)
            face(y,1,1.42,.085,ivory,.21,.1)
        if fine:
            face(y,3.08,1.47,.07,ivory,.19,.08)
    face(2.47,0,1.46,4,ivory,.132,.084)
    face(2.72,.32,.96,2.16,shade,.16,.05)
    face(2.72,.34,.86,2.08,ivory,.18,.04)
    pane(2.72,1.43,.41,.75,glass("282934"),.20)
    face(-.78,0,5.13,.34,iron,1.05,1.02)
    face(2.65,0,1.59,.33,iron,.58,.53)
    for y in (-.825,2.65):
        face(y,0,1.2,.165,iron,1.34 if y<0 else .87,.31)
    for y in (-2.48,.84):
        face(y,.34,1.64,.33,"a27050",1.04,.32)
        if fine:
            for z in (.39,.61):
                face(y,z,1.65,.034,iron,1.063,.06)
            for j in range(-2,3):
                m.column(F+.88,y+j*.30,.65,.135,.22+.09*(j%2),"52643b",6,.06)

    # Stepped terra-cotta termination and enclosed flat roof.
    for z,h,out,color in ((18.35,.12,.14,stone),(18.47,.56,.08,clay),
                          (19.03,.17,.20,stone),(19.20,.19,.33,clay),
                          (19.39,.14,.43,"ce8767"),(19.53,.15,.26,stone)):
        face(0,z,W-.018,h,color,out,out+.018)
    if fine:
        for j in range(23):
            face((j-11)*.325,18.61,.15,.39,stone,.174,.124)
    for sign in (-1,1):
        m.box(0,sign*(W/2-.095),19.68,2*F,.19,.32,stone,top="d6c6ae")
        m.box(sign*(F-.12),0,19.68,.24,W-.38,.32,stone,top="d6c6ae")
    m.box(-8.83,-2.04,19.68,3.48,2.85,2.17,brick("905344"))
    m.box(-8.83,-2.04,21.85,3.65,3,.14,"777470")
    m.box(2.46,-1.18,19.68,3.22,2.20,.33,metal("797575"))
    m.box(2.46,-1.18,20.01,2.96,1.94,.1,glass("869ea9"))
    if fine:
        for x in (1.68,2.46,3.24):
            m.box(x,-1.18,20.075,.066,2,.08,iron)
    m.box(-3.62,.12,19.68,6.96,6.21,.13,"b49b80")
    if fine:
        for j in range(16):
            m.box(-6.83+j*.42,.12,19.80,.026,6.19,.026,"897360")
    for x in (2.8,4.29):
        m.box(x,2.58,19.68,1.37,1.21,.69,metal("989895"))
        if fine:
            m.column(x,2.58,20.37,.44,.06,iron,12)
