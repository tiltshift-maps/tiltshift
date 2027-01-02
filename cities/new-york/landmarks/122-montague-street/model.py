"""The white-painted five-story house at the Henry Street end of the row."""
from art import brick, glass, metal, room_window

PLACE = dict(name="122 Montague Street", at=[-73.99460665, 40.69465281],
             angle=-20.047, group="building", view=[0, 9, 8.5, 20.57, 66, -143],
             replace=[[0, 0, 2, 2]])

FRONT = 12.31
BACK = -2.05
lime = brick("f3eee2")
stone = "fff9ec"
shade = "d1c7b9"
iron = metal("302e34")
sash = "514139"
roof = "aaa7a1"


def build(m):
    b = m.box
    # Leave the bottom of the front wall open for the deep shop reveals.
    b(0, 4.88, 0, 7.62, 13.86, 16.11, lime, top=roof, bottom=False)
    b(0, 12.06, 2.95, 7.62, .50, 13.16, lime, top=roof, bottom=False)
    for l, r in [(-3.81, -3.51), (-1.91, -1.51), (1.33, 1.86), (3.54, 3.81)]:
        b((l+r)/2, 12.06, 0, r-l, .50, 2.95, lime, top=False, bottom=False)
    b(-.09, 12.06, 0, 2.84, .50, .43, lime, top=shade, bottom=False)
    # Rear service addition with a half-width second tier.
    b(0, -7.18, 0, 7.62, 10.26, 4.8, brick("b69a85"), top="aea296", bottom=False)
    b(1.94, -4.20, 4.8, 3.74, 4.30, 3.2, brick("daccb7"), top=roof, bottom=False)

    def face(x, z, w, h, paint, out=0, depth=.08, y=FRONT, side=1):
        b(x, y+side*(out+depth/2), z, w, depth, h, paint)

    # Three progressively shorter domestic tiers over the commercial pair.
    def opening(x, z, w, h, y, front=False, lintel=False, divided=True):
        def layer(dx, dz, width, height, paint, out, d):
            face(x+dx, z+dz, width, height, paint, out, d, y, 1 if front else -1)
        tint = room_window("536575" if front else "626969", x, y, z)
        layer(0, 0, w, h, sash, 0, .065)
        layer(0, .075, w-.15, h-.15, tint, .065, .035)
        layer(0, -.085, w+.23, .085, shade, 0, .19)
        if lintel:
            layer(0, h, w+.22, .19, stone, 0, .155)
        if divided:
            layer(0, h*.51, w-.15, .065, sash, .10, .04)
        if m.detail and front:
            for dx in (-w/2-.036, w/2+.036):
                layer(dx, 0, .072, h, shade, 0, .115)
            layer(0, -.125, w+.15, .04, stone, 0, .135)
            if lintel:
                layer(0, h+.19, w+.30, .056, shade, 0, .205)

    for x in (-2.34, 0, 2.34):
        for z, h in [(6.6, 2.17), (9.96, 1.92), (13.25, 1.59)]:
            opening(x, z, 1.12, h, FRONT, True, z<13)
        opening(x, 4.22, 2.13 if not x else 1.24, 1.42, FRONT, True, False, bool(x))
        for z in (9.02, 12.52):
            opening(x, z, 1.02, 1.78, BACK)
        opening(x, 1.48, 1.14, 1.72, -12.31)
    opening(-2.34, 5.83, 1.02, 1.8, BACK)
    opening(1.94, 5.72, 1.35, 1.52, -6.35)
    for z, h, d, paint in [(5.89,.14,.14,shade),(6.03,.11,.235,stone),
                           (12.76,.105,.16,stone)]:
        face(0,z,7.6,h,paint,0,d)
    if m.detail:
        face(0, 6.14, 7.6, .054, shade, 0, .29)
        face(0, 12.7, 7.6, .06, shade, 0, .10)

    # Two independent vestibules, the book display and its black metal sill.
    for x, w, dx in [(2.70, 1.68, .23), (-2.71, 1.60, -.17)]:
        face(x, 0, w, 2.95, iron, -.50, .24)
        face(x, 2.64, w, .31, iron, -.26, .285)
        face(x+dx, .26, .94, 2.21, glass("473e3c"), -.26, .045)
        face(x-2.36*dx, .85, .36, 1.62, glass("586063"), -.26, .045)
        if m.detail:
            if x > 0:
                for i in range(1, 5):
                    face(x+dx, .26+i*.44, .94, .035, iron, -.215, .04)
                for s in (-1, 1):
                    face(x+dx+s*.16, .26, .032, 2.21, iron, -.215, .055)
                for i in range(6):
                    face(2.16,.27+i*.075,.36,.034,metal("666063"),-.26,.055)
                face(x+dx,.06,.99,.145,metal("b49255"),-.26,.045)
            face(x+dx-.51, .97, .055, .48, metal("caa563"), -.26, .105)
    face(-.09,.43,2.84,2.52,iron,-.50,.41)
    face(-.09,.51,2.66,2.35,glass("493f3b"),-.09,.035)
    face(-.09,.39,2.96,.065,iron,0,.085)
    if m.detail:
        # A stepped display of small unlettered volumes behind the frame.
        colors = ("cc745c","d8b766","738e91","a75553","e1c69d","7b829e")
        for row in range(2):
            for i in range(9):
                face(-1.24+i*.285,.56+row*.41,.225,.26+.047*((i+row)%3),
                     colors[(5*i+row*2)%6],-.055,.027)
            face(-.09,.515+row*.41,2.59,.045,"a57958",-.055,.04)
    for z in (3.64,5.45):
        b(-1.62,12.76,z,.062,.9,.072,iron)
        b(-1.62,12.85,z-.51,.085,.63,.51,iron)

    # Low coping, light ironwork, flues and the two raised roof lights.
    b(0,12.15,16.11,7.62,.32,.64,lime)
    b(0,12.15,16.75,7.62,.42,.05,stone)
    for sign in (-1,1):
        b(sign*3.715,4.97,16.11,.19,14.04,.25,shade)
        for y in (1.45, 8.68):
            b(sign*3.45,y,16.11,.47,.85,.89,brick("9b8173"))
            b(sign*3.45,y,17,.56,.95,.105,shade)
    b(0,12.15,17.42,7.46,.052,.05,iron)
    count = 40 if m.detail else 10
    for i in range(count+1):
        b(-3.70+i*7.40/count,12.15,16.8,.038,.042,.62,iron)
    for y in (3.27,6.57):
        b(-2.49,y,16.11,1.39,1.85,.31,metal("686564"))
        b(-2.49,y,16.42,1.19,1.65,.10,glass("87959b"))
        if m.detail:
            b(-2.49,y,16.52,.055,1.65,.055,iron)
    for x,y,rise in ((1.2,4.7,.66),(1.35,5.64,.84),(1.97,5.31,.48)):
        m.column(x,y,16.11,.18,rise,metal("797674"),8)
        m.column(x,y,16.11+rise,.225,.095,metal("545055"),8)
    for x,z,y in ((1.53,8,-4.45),(-1.84,4.8,-6.7)):
        b(x,y,z,1.26,1.65,.52,metal("888582"))
        b(x,y,z+.52,1.07,1.43,.055,metal("575553"))
        if m.detail:
            for i in range(6):
                b(x,y-.60+.24*i,z+.575,1.04,.056,.046,shade)
