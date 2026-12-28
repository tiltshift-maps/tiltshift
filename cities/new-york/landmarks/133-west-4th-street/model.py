"""The Parsonage, looking up the stoop from West Fourth."""
from art import brick, ashlar, metal, glass, room_window, warm

PLACE = dict(name="The Parsonage", group="building", at=[-73.99988016, 40.73137332],
             angle=-32.824, view=[0, -5, 10.4, 20.44, 56, 9], replace=[[0, 0, 2, 2]])

stone, shade = "ebd9c2", "b9a698"
iron, zinc = metal("282931"), metal("49474a")
front = -7.84
ring = [(-3.395, front), (3.395, front), (3.395, 7.02),
        (3.395, 7.84), (-3.395, 7.84)]


def build(m):
    box = m.box
    m.prism(ring, 0, 1.57, ashlar("b69882"), cap=False)
    m.prism(ring, 1.57, 17.6, brick("b05843"), cap="aca59a")

    def trim(x, z, w, h, paint, out=.12, start=0):
        box(x, front-(out+start)/2, z, w, out-start, h, paint)

    def panel(x, z, w, h, paint, depth):
        y = front-depth
        m.quad((x-w/2,y,z), (x+w/2,y,z), (x+w/2,y,z+h), (x-w/2,y,z+h), paint)

    trim(0, 1.38, 6.79, .21, stone, .16)
    for x in (-2.12, 0):
        trim(x, .1, 1.15, .97, iron)
        panel(x, .17, .97, .78, glass("39404a"), .14)
        if m.detail:
            for i in range(-3, 4):
                trim(x+i*.13, .15, .035, .85, iron, .19, .14)
    # Paired courses run behind the projecting hoods and corbelled sills.
    for floor, (z, h) in enumerate([(2.03,2.2),(5.54,2.03),(8.78,1.86),
                                    (11.82,1.79),(14.73,1.66)]):
        trim(0, z-.12, 6.79, .105, stone, .046)
        trim(0, z+h-.22, 6.79, .17, stone, .046)
        for i, x in enumerate((-2.12, 0, 2.12)):
            if not (floor == 0 and i == 2):
                pane = room_window(("47545b","50636c","3c4c58")[(floor+i)%3], x, front, z)
                trim(x, z, 1.06, h, iron, .1)
                panel(x, z+.065, .9, h-.13, pane, .123)
                trim(x, z+h*.49, .98, .065, iron, .16, .13)
                trim(x, z-.13, 1.19, .13, stone, .245)
                trim(x, z+h+.035, 1.35, .30, stone, .195)
                if m.detail:
                    trim(x, z+h+.14, 1.0, .028, shade, .213, .194)
                    for s in (-1,1):
                        trim(x+s*.465, z, .045, h, zinc, .153, .098)
                        trim(x+s*.46, z-.27, .13, .14, shade, .19)
                        trim(x+s*.596, z+h-.185, .155, .23, shade, .14)
                        trim(x+s*.596, z+h-.055, .17, .09, stone, .214)
                    if floor == 0:
                        trim(x, z+.01, 1.01, .16, zinc, .36, .15)
            # Restrained openings on the private garden elevation.
            box(x, 7.89, z, 1.27, .1, h, iron)
            box(x, 7.953, z+.08, 1.1, .05, h-.16, room_window("58636a",x,7.84,z))
            if m.detail:
                box(x, 8, z+h*.51, 1.19, .055, .07, iron)
                box(x, 7.95, z-.11, 1.4, .24, .12, shade)

    # Double doors and segmented stone arch under a shallow gabled cap.
    x = 2.08
    trim(x, 1.56, 1.52, 2.96, iron, .16)
    panel(x, 3.9, 1.27, .40, glass("756c60"), .19)
    for s in (-1,1):
        trim(x+s*.89, 3.87, .22, .76, stone, .23)
        trim(x+s*.89, 4.24, .26, .1, shade, .3)
        if m.detail:
            for z,h in [(1.76,.44),(2.35,1.31)]:
                trim(x+s*.34,z,.51,h,zinc,.20,.16)
                trim(x+s*.34,z+.05,.41,h-.1,iron,.23,.19)
            trim(x+s*.08,2.41,.04,.22,"b49563",.27,.16)
        for k in range(4):
            def point(j, upper):
                t = j/4
                return (x+s*t,front-.275,4.94-.19*t if upper else 4.51-.22*t*t)
            quad = [point(k,False),point(k+1,False),point(k+1,True),point(k,True)]
            m.quad(*(quad if s>0 else quad[::-1]), stone)
            a,b,c,d = quad
            for u,v in [(a,b),(c,d)]:
                m.quad(u,v,(v[0],front,v[2]),(u[0],front,u[2]),shade)
        m.beam((x,front-.22,4.95),(x+s*1.07,front-.22,4.74),.092,shade,6)
    trim(x,4.39,.14,.23,shade,.32)
    trim(1.08,3.4,.16,.25,warm("ffe0ad"),.32)
    trim(1.08,3.65,.24,.07,iron,.36)
    for j in range(9):
        trim(x,0,2.0,1.575-j*.175,stone, .74+j*.265, 0 if not j else .475+j*.265)
    for s in (-1,1):
        u = x+s*.96
        m.beam((u,front-.57,2.45),(u,front-2.82,.96),.048,iron)
        for j in range(9):
            trim(u,1.54-j*.175,.057,.94,iron,.62+j*.265,.56+j*.265)
    for z,h,d,c in [(16.93,.12,.15,shade),(17.05,.34,.2,iron),(17.39,.21,.39,zinc)]:
        trim(0,z,6.79,h,c,d)
    if m.detail:
        for j in range(18):
            trim(-3.23+j*.38,17.08,.1,.29,zinc,.33,.19)

    # The higher CityGML face has a distinct dogleg onto the front terrace.
    upper = [(-3.395,-1.89),(-.13,-1.87),(-.13,.21),(1.09,.26),
             (1.04,5.65),(-3.395,5.62)]
    m.prism(upper,17.6,20.7,zinc,cap="777572")
    for u in (-2.51,-1.03):
        box(u,-1.94,17.64,1.36,.13,2.56,iron)
        box(u,-2.03,17.73,1.18,.06,2.32,room_window("637582",u,-1.9,17.73))
    for y in (1.23,2.89,4.55):
        box(1.1,y,18.15,.16,1.29,1.79,room_window("51636c",1.1,y,18.15))
    for s in (-1,1):
        if s == 1:
            box(3.31,0,17.6,.16,15.68,.32,"927a70")
        else:
            box(-3.31,-4.87,17.6,.16,5.94,.32,"927a70")
            box(-3.31,6.73,17.6,.16,2.22,.32,"927a70")
    box(0,7.75,17.6,6.49,.18,.32,shade)
    for z in (17.67,18.53):
        box(0,-7.51,z,6.56,.068,.063,iron)
    for j in range(17):
        box(-3.2+j*.4,-7.51,17.6,.046,.05,.96,iron)
    if m.detail:
        for j in range(10):
            box(-1.51,-7.14+j*.52,17.612,3.15,.48,.03,"b6977c")
        for y in (4.22,5.27):
            box(2.47,y,17.6,.88,.89,.67,metal("968e81"))
            m.column(2.47,y,18.27,.32,.06,iron,10)
