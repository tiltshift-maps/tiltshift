"""Former Woolworth store at Gallatin Place. Local +Y faces Fulton."""
from art import brick, glass, metal, room_window

PLACE = dict(name="408–416 Fulton Street", group="building",
             at=[-73.98643372, 40.69073877], angle=-27.740633,
             replace=[[0, 0, 2, 2]], frame=320, view=[-5, 15, 8, 19.75, 44, -163])

# Shared surfaces checked at both scales, including the far corner of 422.
PLAN = [(-12.554,-19.296), (3.40,-19.313), (11.104,-19.307),
        (16.648,-19.202), (16.635,-1.002), (8.19,-1.002),
        (8.186,22.885), (-12.579,22.885)]
INK = metal("30343d")
SILVER = metal("b6bec8")


def jacket(m, wall, start, end, drop):
    # Two silver courses below six blue ones, five silver above.
    n = round((end-start)/1.12)
    w = (end-start)/n
    middle = (start+end)/2
    wall.box(middle, 5.32, end-start, .17, 11.18, INK)
    for row in range(13):
        z = 5.38 + row*.85
        for col in range(n):
            blue = 2 <= row < 8 or (row < 2 and col < drop)
            shades = ("1369bd","146ac0","176dc2") if blue else ("c9d1db","cdd4de","c6ced9")
            wall.panel(start+w*(col+.5), z, w-.024, .824,
                       metal(shades[(col*7+row*5)%3]), .105)
    wall.box(middle, 16.5, end-start, .31, .085, metal("656878"))
    wall.box(middle, 5.16, end-start, .28, .16, INK)


def vitrine(m, wall, a, b, count, doors=(), high=False):
    h = 4.36 if high else 2.93
    width = (b-a)/count
    assert width > .45
    mid = (a+b)/2
    wall.box(mid, 0, b-a, .24, h+.16, INK)
    for j in range(count):
        x = a+width*(j+.5)
        door = j in doors
        sill = .11 if door else .37
        paint = room_window(("4a6474","365061","557385")[j%3], *wall.pt(x,sill))
        wall.panel(x, sill, width-.075, h-sill, paint, .135)
        if m.detail:
            wall.box(x-width/2, 0, .055, .15, h+.1, INK, .104)
            if door:
                wall.box(x, 2.34, width-.03, .115, .075, SILVER, .115)
                wall.box(x+(.32 if j==doors[0] else -.32), .81,
                         .045, .13, .69, SILVER, .16)
            else:
                wall.box(x, .25, width-.05, .13, .08, metal("777e85"), .12)
    wall.box(mid, h+.1, b-a+.12, .34, .09, INK)
    if m.detail:
        for x in (a-.06,b+.06):
            wall.box(x, 0, .12, .34, h+.1, INK)


def build(m):
    cream = brick("d4c5a9")
    m.prism(PLAN, -1, 15.4, cream, cap="858482")
    front = m.wall(PLAN[-2], PLAN[-1])
    side = m.wall(PLAN[-1], PLAN[0])
    for wall, length, drop in [(front,front.length,4),(side,11.3,0)]:
        jacket(m,wall,0,length,drop)
        wall.box(length/2,0,length,.12,5.16,metal("56565b"))
        if m.detail:
            for i in range(round(length/1.4)):
                w = length/round(length/1.4)
                wall.panel(w*(i+.5),3.17,w-.025,1.94,metal(("626168","5c5c62")[i%2]),.078)
    front.box(2.21,0,4.38,.185,5.29,metal("9ca4ae"))
    vitrine(m,front,.62,3.98,3,(0,1),True)
    vitrine(m,front,4.98,12.45,6,(2,3))
    vitrine(m,front,13.98,20.39,5)
    vitrine(m,side,.58,9.34,6)
    # Surviving masonry return with blind panels between narrow projecting ribs.
    side.box(26.72,5.14,30.82,.32,.44,metal("9d907e"))
    for j in range(10):
        s = 11.54+2.96*j
        side.box(s,5.58,.41,.41,9.96,cream)
        if m.detail:
            side.box(s,15.54,.47,.47,.11,"94897a")
            side.panel(s+1.48,6.12,2.51,3.88,brick("c3b495"),.04)
            side.box(s+1.48,10,2.52,.22,.12,"b6a787")
    for s in (15.2,33.8,38.45):
        side.box(s,0,2.26,.18,3.25,metal("837c70"))
        side.panel(s,.1,2.02,2.96,metal("756f67"),.11)
        if m.detail:
            for i in range(11):
                side.panel(s,.3+.24*i,2,.035,INK,.135)

    # The city survey contains two distinct raised roofs.
    m.box(-10.14,-16.05,15.4,4.73,5.78,4.8,cream,top="747371")
    m.prism([(2.6,-3.4),(5.91,-3.4),(5.91,-2.58),(8.15,-2.58),
             (8.15,2.38),(5.55,2.38),(5.55,3.13),(2.6,3.13)],
            15.4,18,metal("51555b"),cap="454952")
    for i in (0,1,2,3,4,5,7):
        w=m.wall(PLAN[i],PLAN[(i+1)%len(PLAN)])
        start = 11.35 if i==7 else 0
        w.box((start+w.length)/2,15.4,w.length-start,.18,.36,"b2aca1",-.1)
    if m.detail:
        for j in range(12):
            m.box(-11.5+1.17*j,10.85,15.4,.026,23.6,.018,"777875")
        for j in range(6):
            side.box(38.6,16.25+.23*j,2.34,.16,.105,INK,-.02)
        for x,y in [(-10,20),(-8.8,19.8),(-8.8,18.7)]:
            m.box(x,y,15.4,.79,.86,.46,SILVER)
            m.column(x,y,15.86,.286,.08,INK,10)
