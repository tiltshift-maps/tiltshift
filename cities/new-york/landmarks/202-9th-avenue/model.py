"""Ninth Avenue walk-up. Local X runs from the avenue into the block."""
from art import brick, glass, metal, room_window, warm

PLACE = dict(name="202 Ninth Avenue", at=[-74.0013366, 40.74592393],
             group="building", angle=-28.76636, view=[-11, -.21, 10.7, 20.35, 57, 136],
             replace=[[0, 0, 2, 2]], detail=58)

iron = metal("33363a")
cream = "ebe4d6"
stone = "cac3b6"
roof = "c6c3b9"
sash = "463934"
front = -13.847
back = 1.78


def build(m):
    low = [(front, -4.092), (8.911, -4.090), (8.911, -1.521),
           (15.731, -1.520), (15.731, 3.663), (front, 3.660)]
    high = [low[0], (back, -4.091), (back, 3.661), low[-1]]
    masonry = brick("986553")
    m.prism(low, 0, 6.30, masonry, cap=False)
    m.cap([high[1], *low[1:5], high[2]], 6.30, roof)
    m.prism(high, 6.3, 20.49, masonry, cap=roof)
    street = m.wall(low[-1], low[0])
    rear = m.wall(high[1], high[2])
    street.panel(3.876, 4.45, 7.75, 15.05, "ede9e0", .018)
    shop(m, street)
    for i, z in enumerate((5.57, 9.32, 12.93, 16.39)):
        h = (2.62, 2.4, 2.22, 2.07)[i]
        for wall, bays in ((street, (1.34, 3.87, 6.40)), (rear, (1.23, 3.68, 6.29))):
            for s in bays:
                face = wall is street
                sill = z if face else max(z, 6.69)
                height = h + z - sill
                width = 1.32 if face else 1.16
                pane = room_window("536370" if face else "465560", *wall.pt(s, sill))
                wall.panel(s, sill-.07, width+.2, height+.16, sash, .045)
                wall.panel(s, sill, width, height, pane, .071)
                wall.box(s, sill-.16, width+.4, .24, .13, stone, .092)
                if m.detail:
                    wall.panel(s, sill+height*.48, width, .08, sash, .096)
                    wall.panel(s, sill, .045, height, sash, .106)
                    wall.box(s, z+h+.09, width+.27, .15, .14, stone, .056)
                    if face:
                        wall.box(s, z+h+.23, width+.38, .22, .065, cream, .092)
                        for dx in (-.69, .69):
                            wall.panel(s+dx, sill, .055, height, "a69988", .082)
    escape(m, street)
    crown(m, street)
    roofs(m)


def shop(m, w):
    w.panel(3.876, 0, 7.75, 4.48, brick("894639"), .035)
    w.box(3.876, 0, 7.74, .22, .32, "565152", .10)
    for z in (3.07, 3.83, 4.37):
        w.box(3.876, z, 7.74, .19, .11, cream, .075)
    w.panel(3.87, 3.95, 7.7, .36, "bb8847", .06)
    if m.detail:
        for j in range(23):
            w.panel(.21+j*.333, 3.99, .21, .28, "426488", .082)
    for s, width, base in ((1.18, 1.58, .48), (3.21, 1.55, .08),
                           (5.23, 1.55, .48), (6.96, 1.08, .09)):
        w.panel(s, base, width, 2.98-base, "502920", .097)
        for side in (-1, 1):
            w.panel(s+side*width*.228, base+.37, width*.388, 2.38-base,
                    glass("44373a") if s != 3.21 else warm("936a45"), .124)
            if m.detail:
                w.panel(s+side*width*.228, 2.2, width*.39, .06, sash, .15)
                if base < .2:
                    w.box(s+side*.105, .98, .037, .09, .39, "d6a663", .18)
        if m.detail:
            for j in range(-3, 4):
                w.panel(s+j*width/7, 2.99-.018*j*j, width/7, .21,
                        cream if j%2 else "c47550", .18)
    for s in (.18, 2.17, 4.24, 6.22, 7.63):
        w.box(s, .23, .24, .21, 2.81, stone, .11)
        if m.detail:
            for j in range(5):
                w.panel(s, .5+j*.52, .24, .24, ("ba7057","537797")[j%2], .24)
    # Gabled red entrance hood, with a recessed light under each corner.
    red = "bf2639"
    a,b,c = [w.pt(s,z,1.79) for s,z in ((2.06,2.82),(4.36,2.82),(3.21,4.4))]
    d,e,f = [w.pt(s,z,.16) for s,z in ((2.06,2.82),(4.36,2.82),(3.21,4.4))]
    m.tri(a,b,c,red)
    m.quad(a,c,f,d,red)
    m.quad(c,b,e,f,red)
    m.quad(a,d,e,b,"942432")
    w.box(3.21, 2.74, 2.32, 1.66, .08, red, .97, top=False)
    if m.detail:
        for s in (2.46,3.96):
            for out in (.48,1.45):
                w.box(s,2.71,.14,.14,.03,warm("ffe8b3"),out)
        for s in (1.18,5.23):
            m.beam(w.pt(s,3.59,.10),w.pt(s,3.59,.24),.28,iron,12)
            m.beam(w.pt(s,3.59,.24),w.pt(s,3.59,.28),.22,"d7b678",12)


def escape(m, w):
    for i,z in enumerate((9.05,12.66,16.12)):
        w.box(3.87,z,7.31,1.01,.105,iron,.53)
        for dz in (.39,1.08):
            w.box(3.87,z+dz,7.32,.055,.059,iron,1.02)
        for j in range(31 if m.detail else 11):
            s = .25+7.24*j/(30 if m.detail else 10)
            w.box(s,z+.1,.036,.042,1,iron,1.02)
        for s in (.25,7.49):
            w.box(s,z+1.08,.052,1,.055,iron,.53)
        if m.detail:
            for s in (.32,2.56,5.12,7.4):
                m.beam(w.pt(s,z-.72,.05),w.pt(s,z,.94),.042,iron,4)
        if i:
            start,end = (2,5.7) if i==1 else (5.7,2)
            lower = 9.15 if i==1 else 12.76
            for out,dz in ((.29,0),(.87,0),(.87,.84)):
                m.beam(w.pt(start,lower+dz,out),w.pt(end,z+dz,out),.054,iron,4)
            if m.detail:
                for j in range(1,14):
                    w.box(start+(end-start)*j/14,lower+(z-lower)*j/14,.27,.63,.045,iron,.58)
    for s in (6.62,7.15):
        w.box(s,16.21,.054,.07,4.73,iron,.53)
    for j in range(14):
        w.box(6.88,16.46+j*.33,.56,.06,.044,iron,.53)


def crown(m, w):
    patina = metal("53605d")
    w.box(3.876,19.32,7.75,.29,1.22,patina,.13)
    for z,d,h in ((19.22,.37,.14),(20.21,.47,.14),(20.46,.69,.16),(20.72,.75,.08)):
        w.box(3.876,z,7.75,d,h,"77817a",d/2)
    for j in range(8):
        s = .235+1.04*j
        w.box(s,19.37,.28,.44,.95,patina,.26)
        w.box(s,20.01,.33,.41,.45,"68746c",.44)
        if m.detail:
            w.box(s,19.43,.16,.15,.42,"929789",.47)
            w.box(s,20.31,.42,.57,.13,"9aa094",.38)
        if j < 7:
            w.panel(s+.52,19.52,.59,.57,"384647",.31)
            w.panel(s+.52,19.58,.47,.45,"828d83",.34)
    w.box(3.876,20.58,7.75,.62,.15,patina,.31)


def roofs(m):
    for y in (-4.0,3.57):
        m.box(-6.034,y,20.49,15.62,.16,.3,stone)
    m.box(1.68,-.21,20.49,.19,7.39,.26,stone)
    m.box(5.3,-4,6.3,7.03,.16,.21,stone)
    m.box(8.75,3.57,6.3,13.95,.16,.21,stone)
    m.box(12.32,-1.43,6.3,6.81,.16,.21,stone)
    m.box(8.82,-2.76,6.3,.16,2.63,.21,stone)
    m.box(15.63,1.06,6.3,.18,4.87,.21,stone)
    for x,y,z in ((-2.14,2.52,20.49),(3.62,-2.13,6.30)):
        m.box(x,y,z,2.35,1.23,.35,"80796e")
        m.box(x,y,z+.35,2.17,1.04,.1,glass("56656b"))
        if m.detail:
            for i in range(4):
                m.box(x-.99+i*.66,y,z+.45,.05,1.09,.044,stone)
    for x,y,z in ((-1,3.14,20.49),(-7.6,-3.62,20.49),(7.42,2.82,6.3)):
        m.box(x,y,z,1.02,.63,.94,brick("975e48"))
        m.box(x,y,z+.94,1.12,.71,.13,stone)
        for dx in (-.23,.23):
            m.column(x+dx,y,z+1.07,.14,.32,iron,8)
    for x,y in ((12.8,.13),(13.43,1.5),(5.35,2.81)):
        m.box(x,y,6.30,1.26,1.08,.71,metal("98968e"))
        m.column(x,y,7.01,.38,.095,iron,10)
        if m.detail:
            m.column(x,y,7.105,.12,.035,stone,8)
