"""Townsend Building. Local x runs along 25th toward Broadway."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Townsend Building", group="building",
             at=[-73.98941997, 40.74338016], angle=-28.863429,
             view=[3, -4, 26, 18.64, 61, -32], replace=[[0, 0, 3, 3]],
             buildingCut=[[(-18.6489, -11.95), (-17.82, -11.95),
                           (-17.82, 15.25), (-18.6475, 15.25)]])

PLAN = [(-18.6493,-12.0492), (19.0988,-12.0492), (21.6739,-8.3473),
        (12.8353,14.9581), (10.6378,14.4258), (-.6593,14.4258),
        (-.66,1.6588), (-9.626,1.6588), (-9.6252,14.6106),
        (-13.7047,14.6107), (-13.7045,17.6149), (-18.6476,17.6149)]
STONE = ashlar("e1cfb2")
TRIM = "f2e2c5"
SHADE = "ad9577"
IRON = metal("473d37")
COPPER = metal("568478")
DARK = "304d49"


def street(m, w, n):
    pitch = w.length/n
    corner = n == 1
    mid = w.length/2
    w.panel(mid, 0, w.length, 51.4, STONE, .018)
    # The third floor is a second, shallower tier of rustication.
    if m.detail:
        for i in range(1, 26):
            w.panel(mid, i*.55, w.length, .054, SHADE, .036)
    for z, height, depth, tint in [
            (4.8,.25,.24,TRIM), (9.42,.27,.38,SHADE), (9.69,.39,.59,TRIM),
            (13.87,.23,.31,SHADE), (14.1,.21,.43,TRIM),
            (42.16,.25,.34,SHADE), (42.41,.34,.52,TRIM),
            (50.08,.33,.34,TRIM), (50.41,.81,.63,DARK),
            (51.22,.46,1.24,COPPER), (51.68,.36,.74,"80a496")]:
        w.box(mid,z,w.length+depth*.38,depth+.04,height,tint,depth/2)

    for i in range(n):
        s = (i+.5)*pitch
        portal = (n == 5 and i == 2) or (n == 8 and i == 0)
        span = 2.02 if portal else pitch-.98
        w.panel(s,.09,span+.24,4.59,IRON,.057)
        w.panel(s,.19,span,4.26,glass("36505a"),.078)
        w.panel(s,2.83,span,.14,IRON,.11)
        if portal:
            for side in (-1,1):
                w.box(s+side*1.39,.04,.57,.4,4.62,TRIM,.22)
                if m.detail:
                    w.panel(s+side*1.39,.66,.32,3.5,SHADE,.44)
                    for j in range(7):
                        w.panel(s+side*1.39,.79+.47*j,.2,.24,STONE,.47)
            w.box(s,4.12,3.36,.53,.68,STONE,.3)
            w.box(s,4.77,3.7,.78,.24,TRIM,.4)
            w.panel(s,.18,.085,2.66,IRON,.12)
        else:
            w.box(s,2.96,span+.18,.51,.52,"344143" if i%3 else "415e6c",.27)
            for side in (-1,1):
                w.panel(s+side*span*.21,.18,.09,4.31,IRON,.13)
        w.panel(s,5.26,span if not portal else 3.23,3.7,IRON,.06)
        width = pitch-1.26
        w.panel(s,5.44,width,3.34,room_window("465663",*w.pt(s,5.44)),.09)
        w.panel(s,7.89,width,.11,IRON,.12)
        if m.detail:
            w.panel(s,5.44,.11,3.34,IRON,.12)
            for j in range(6):
                w.box(s+(j-2.5)*pitch/6,9.14,.23,.29,.29,TRIM,.15)
        # Single openings on the cut corner, paired offices on the flats.
        for floor in range(3,13):
            z = 10.56 if floor==3 else 14.78+(floor-4)*3.98
            if floor>=11:
                z = 43.36 if floor==11 else 47.04
            h = 2.47 if floor==12 else 2.62
            pane = 1.34 if corner else 1.16
            color = ("394856","465767","344553")[(i+floor*2)%3]
            for offset in ([0] if corner else [-.79,.79]):
                x = s+offset
                mat = room_window(color,*w.pt(x,z))
                if m.detail:
                    w.panel(x,z-.08,pane+.22,h+.19,"765f50",.055)
                    w.panel(x,z+h*.54,pane,.092,IRON,.115)
                w.panel(x,z,pane,h,mat,.086)
            lintel = 2.13 if corner else 3.54
            if m.detail:
                w.box(s,z-.19,lintel,.23,.15,TRIM,.14)
                w.box(s,z+h+.09,lintel,.32,.17,TRIM,.175)
                w.panel(s,z+h+.26,lintel,.093,SHADE,.085)
                if 4 <= floor <= 10:
                    for side in (-1,1):
                        w.box(s+side*(lintel/2-.26),z+h-.15,.21,.22,.25,STONE,.13)
            else:
                w.panel(s,z+h+.09,lintel,.22,SHADE,.12)
        if m.detail:
            for side in (-1,1):
                w.box(s+side*(pitch/2-.33),42.78,.32,.23,7.3,TRIM,.13)
                w.box(s+side*(pitch/2-.33),49.67,.54,.33,.39,STONE,.19)
            for j in range(3):
                t = s+(j-1)*pitch/3
                w.box(t,50.52,.34,.81,.72,COPPER,.47)
                w.box(t,51.94,.23,.26,.39,COPPER,.6)


def build(m):
    m.prism(PLAN,0,51.9,brick("b59980"),cap="c4bfb3")
    for i,n in enumerate((8,1,5)):
        street(m,m.wall(PLAN[i],PLAN[i+1]),n)
    for i,n in enumerate((0,0,0,0,5,5,4,5,2,1,2,0)):
        if not n:
            continue
        w = m.wall(PLAN[i],PLAN[(i+1)%len(PLAN)])
        for j in range(n):
            s = w.length*(j+.5)/n
            for row in range(11):
                z = 6.25+row*4.08
                w.panel(s,z,1.12,2.45,room_window("47535b",*w.pt(s,z)))
                if m.detail:
                    w.panel(s,z-.16,1.36,.16,"dbc7ab",.084)
                    w.panel(s,z+1.25,1.12,.09,IRON,.08)
        w.box(w.length/2,51.89,w.length,.25,.43,"b5a692",-.13)
    # Register the two GML roof steps to the footprint's court line.
    m.prism([(-16.55,-5.35),(-13.6,-5.35),(-13.6,-2.8),(4.77,-2.8),
             (4.77,1.6588),(-16.55,1.6588)],51.9,53.7,"ab9b89",cap="b2aea3")
    m.box(3.86,3.96,51.9,6.64,4.60,7.85,brick("927a68"))
    m.box(3.86,3.96,59.75,6.82,4.78,.25,metal("585555"))
    if m.detail:
        for j in range(5):
            m.box(3.86,1.62,56.5+j*.22,3.5,.12,.14,IRON)
        for j in range(6):
            m.box(-12.6+j*2.86,-.62,53.7,1.84,1.2,.16,"beb9af")
        for j in range(6):
            m.box(-13.8+j*1.76,-6.1,52.13,.065,2.91,.06,"aaa297")
    for j in range(3):
        m.box(-9.4,-7.1+j*.99,51.9,9.45,.91,.23,metal("646265"))
    for j in range(4):
        m.box(-15.95,4.1+j*2.28,51.9,1.86,1.78,1.04,metal("96958f"),top="dedacf")
        if m.detail:
            m.column(-15.95,4.1+j*2.28,52.94,.54,.09,IRON,8)
    m.box(13.88,-8.5,51.9,1.54,3.2,.42,metal("6b6765"))
