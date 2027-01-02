"""Tenth Avenue gallery and apartments. Local +Y runs into the lot."""
from art import brick, glass, metal, room_window

PLACE = dict(name="134 Tenth Avenue", at=[-74.00591636, 40.74473579],
             angle=-119.147, group="building", detail=52, frame=320,
             view=[0, -14, 6.65, 21.05, 65, 109],
             replace=[[0, 0, 2, 2]])

F = -15.36
W = 6.915
iron = metal("372f30")
sage = metal("777e6f")
stone = "e5d6b8"
shadow = "463c39"


def build(m):
    # A full-depth gallery and three floors over its western half.
    box = m.box
    box(0, 0, 0, W, 30.72, 4.4, brick("905d50"), top="97958c")
    box(0, -7.63, 4.4, W, 15.46, 8.3, brick("a66859"), top="c9c4b6")
    for x in (-3.37, 3.37):
        box(x, -7.63, 12.7, .17, 15.46, .24, "a48b7b", top="d3c9b8")
        box(x, 7.73, 4.4, .17, 15.26, .24, "9e8174")
    box(0, 15.27, 4.4, 6.56, .18, .24, "a28a78")
    box(0, .01, 12.7, 6.56, .18, .24, "ae9481")
    front = m.wall((-W/2, F), (W/2, F))
    front.panel(W/2, 3.65, W, 9.05, brick("bf8076"), .018)
    back = m.wall((W/2, .1), (-W/2, .1))
    for wall in (front, back):
        for row, z in enumerate((4.23, 7.04, 9.85)):
            if wall is back:
                z += .38
            for bay, x in enumerate((-1.97, 0, 1.97)):
                s = W/2+x
                tint = ("59656a", "455463", "697577")[(bay+2*row)%3]
                pane = room_window(tint, *wall.pt(s, z))
                wall.panel(s, z-.035, 1.32, 1.99, shadow, .046)
                wall.panel(s, z, 1.22, 1.91, "d9cbb4", .062)
                wall.panel(s, z+.075, 1.06, 1.75, pane, .081)
                wall.panel(s, z+.91, 1.12, .065, stone, .102)
                wall.box(s, z-.105, 1.4, .19, .11, stone, .08)
                if wall is front:
                    wall.box(s, z+1.93, 1.52, .16, .29, stone, .065)
                    if m.detail:
                        wall.box(s, z+2.2, 1.57, .21, .052, "f1e4cb", .09)
                        wall.panel(s, z+1.71, 1.06, .12+.07*((row+bay)%3), "93918a", .1)
    # Stamped frieze and projecting consoles
    for z, d, h, paint in ((11.99,.16,.07,shadow),(12.06,.23,.09,sage),
                           (12.15,.15,.52,"8d917c"),(12.67,.42,.1,shadow),
                           (12.77,.5,.1,sage),(12.87,.59,.09,"adb19d")):
        box(0, F-d/2, z, W, d, h, paint)
    for i in range(11):
        x = (i-5)*.64
        box(x, F-.21, 12.23, .14, .2, .45, sage)
        if m.detail:
            box(x, F-.26, 12.51, .19, .3, .13, "a8a892")
            if i < 10:
                front.panel(W/2+x+.32, 12.22, .38, .36, "666951", .17)
                front.panel(W/2+x+.32, 12.25, .32, .30, "999b83", .19)
    storefront(m, front)
    escape(m)
    # Pale upper roof, a service cluster, a small skylight and rear clerestory.
    box(-.28, -7.15, 12.7, 1.12, 1.05, .18, "736962")
    box(-.28, -7.15, 12.88, .96, .89, .08, glass("677e85"))
    box(-1.42, -12.1, 12.7, 3.15, 1.32, .17, "817b74")
    for x in (-2.48,-1.44,-.4):
        box(x, -12.1, 12.87, .88, 1.04, .61, "b1ada1")
        m.column(x,-12.1,13.48,.325,.055,metal("534e49"),10)
        m.column(x,-12.1,13.535,.09,.02,"9d9b91",8)
        if m.detail:
            for j in range(4):
                box(x, -12.63, 12.99+j*.09, .66, .035, .04, sage)
    box(2.24,-4.4,12.7,1.63,2.05,.69,"81776b",top="aba69a")
    box(-.27, 6.8, 4.4, 3.45, 5.7, .84, metal("685e53"))
    box(-.27, 6.8, 5.24, 3.67, 5.92, .12, "aca698")
    for side in (-1,1):
        for j in range(5):
            box(-.27+side*1.73,4.6+j*1.1,4.57,.04,.99,.54,glass("65767b"))


def storefront(m, wall):
    def panel(x,z,w,h,c,out):
        wall.panel(W/2+x,z,w,h,c,out)
    panel(0,0,W,3.7,"353435",.04)
    for x in (-2.72,-1.99):
        panel(x,.15,.61,3.14,glass("43505a"),.08)
        if m.detail:
            m.box(x+(-.23 if x>-2.3 else .23), F-.155, .92,.042,.08,1,metal("c6b99b"))
    panel(-.05,.14,2.86,3.21,glass("62747a"),.09)
    for z in (1.22,2.34):
        panel(-.05,z,2.9,.067,iron,.12)
    panel(2.38,.03,1.68,3.32,"e5dccc",.08)
    panel(2.38,.08,1.49,2.44,"7e776c",.105)
    panel(2.38,2.61,1.5,.65,glass("39474e"),.105)
    panel(2.38,.19,1.27,2.2,glass("526165"),.13)
    panel(2.38,.18,.055,2.22,stone,.16)
    for x in (-3.24,-1.59,1.45,3.31):
        m.box(x,F-.117,0,.21,.205,3.55,metal("946336"))
        if m.detail:
            panel(x,.43,.105,2.62,"684223",.235)
            for z in (0,.37,3.14,3.42):
                m.box(x,F-.15,z,.268,.24,.12,metal("ad8251"))
    m.box(0,F-.145,3.49,W,.29,.19,iron)
    m.box(0,F-.19,3.68,W,.38,.085,sage)
    for x in (-3.05,-1.58):
        m.column(x,F-.46,0,.165,.62,iron,6,.26)
        m.column(x,F-.46,.62,.23,.24,"51643e",8,.27)
        m.dome(x,F-.46,.86,.27,.23,"657446",8,3)


def escape(m):
    for i in range(3):
        z=4.06+i*2.81
        m.box(0,F-.51,z,2.18,1.02,.115,iron)
        m.box(0,F-1,z+1.05,2.22,.055,.057,iron)
        for x in (-1.06,1.06):
            m.box(x,F-.53,z+1.05,.055,.98,.057,iron)
            m.box(x,F-1,z+.11,.06,.06,.96,iron)
            if m.detail:
                m.beam((x,F-.03,z-.68),(x,F-.9,z),.043,iron)
                for j in range(1,6):
                    m.box(x,F-j*.17,z+.1,.03,.035,.95,iron)
        if m.detail:
            for j in range(-7,8):
                m.box(j*.135,F-1,z+.1,.027,.033,.95,iron)
        if i:
            for y in (-.8,-.34):
                m.beam((-.72,F+y,z-2.7),(.8,F+y,z),.048,iron)
            for j in range(10):
                m.box(-.72+.152*j,F-.57,z-2.7+.27*j,.19,.5,.053,iron)
