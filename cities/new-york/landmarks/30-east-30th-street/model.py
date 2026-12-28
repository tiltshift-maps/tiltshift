"""Martha Washington Hotel. Local north is toward East 30th Street."""
from math import sin, cos, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="Martha Washington Hotel", group="building",
             at=[-73.98445, 40.74471061], angle=-28.97,
             view=[0, 17, 25, 18.78, 47, -134],
             replace=[[0, 0, 2, 2]],
             buildingCut=[
                 [(-13.027,-31.018),(-12.42,-31.018),(-12.42,-18.526),(-13.026,-18.526)],
                 [(-13.023,16.406),(-12.42,16.406),(-12.42,28.91),(-13.022,28.91)]])

buff = brick("cba27d")
court = brick("b69376")
stone, light, shade = "dcc7a8", "f2dfc2", "987962"
iron, slate = metal("474346"), "56555a"
sash = "493e38"


def fan(m, w, x, z, rx, rz, color, out):
    def point(i):
        t = i*pi/8
        return w.pt(x+rx*cos(t), z+rz*sin(t), out)
    for i in range(8):
        m.tri(w.pt(x,z,out), point(i), point(i+1), color)


def balcony(m, w, x, z, width):
    w.box(x,z-.24,width,.85,.24,stone,.36)
    w.panel(x,z+.57,width,.08,iron,.76)
    if m.detail:
        n = round(width/.34)
        for i in range(n+1):
            w.panel(x-width/2+i*width/n,z,.045,.58,iron,.76)
        for sign in (-1,1):
            w.box(x+sign*(width/2-.28),z-.62,.22,.57,.4,shade,.24)
    else:
        # Keep both ends and a few intermediate uprights at map scale.
        spans = round(width/1.45)
        for i in range(spans+1):
            w.panel(x+(i/spans-.5)*(width-.1),z,.1,.57,iron,.76)


def portal(m, w, x):
    w.panel(x,.8,2.95,4.1,sash,.09)
    w.panel(x,1,1.86,3.58,glass("32404a"),.14)
    w.panel(x,1,.1,3.58,iron,.18)
    for side in (-1,1):
        w.box(x+side*1.61,0,1.02,1.03,1.22,stone,.48)
        for d in (1.34,1.88):
            a = x+side*d
            if m.detail:
                for j in range(6):
                    m.column(*w.xy(a,.68),1.22+j*.56,.255,.52,light,8)
                m.column(*w.xy(a,.68),1.22,.225,3.4,shade,8)
            else:
                w.box(a,1.22,.47,.52,3.4,light,.68)
            w.box(a,4.6,.57,.66,.21,stone,.68)
    for i in range(5):
        w.box(x,i*.19,2.18,2.15-i*.32,.19,stone,(2.15-i*.32)/2)
    w.box(x,4.81,4.34,1.13,.53,stone,.54)
    w.box(x,5.34,4.58,1.29,.16,light,.6)
    fan(m,w,x,5.49,2.28,.7,stone,1.21)
    fan(m,w,x,5.49,1.84,.49,shade,1.27)
    w.box(x,5.46,.43,.43,.89,light,1.08)


def front(m, w, south):
    c = w.length/2
    p = w.panel
    p(c,0,w.length,9.66,stone,.025)
    if m.detail:
        for j in range(20):
            p(c,.37+j*.46,w.length,.055,shade,.05)
    # Ground-floor shop divisions and piano nobile
    for i in range(-3,4):
        x = c+i*(3.01 if south else 3.29)
        if south and abs(i)==3:
            portal(m,w,c+i*3.06)
        else:
            door = abs(i)<=1 if south else i in (-2,0,2)
            sill = .1 if door else 1.05
            width = 1.65 if south else 2.52
            p(x,sill,width+.22,4.85-sill,sash,.09)
            p(x,sill+.12,width,4.59-sill,glass("46545a"),.13)
            p(x,3.28,width,.14,iron,.17)
            if door:
                p(x,sill,.11,3.2,iron,.18)
        mat = room_window("53616a",*w.pt(x,6.14))
        if abs(i)<=1:
            w.arch(x,5.89,2.21,3.42,light,.1,8)
            w.arch(x,6.02,1.78,3.05,sash,.14,8)
            w.arch(x,6.08,1.53,2.87,mat,.18,8)
            if m.detail:
                for j in range(-3,4):
                    p(x+j*.22,5.78,.11,.5,light,.27)
            w.box(x,6.28,1.93,.28,.11,light,.21)
        else:
            p(x,6,1.64,2.66,light,.09)
            p(x,6.12,1.36,2.41,mat,.14)
            p(x,8.56,1.98,.38,light,.13)
        p(x,7.78,1.58,.1,sash,.22)
    if not south:
        w.box(c,3.71,4.15,2.55,.26,iron,1.24)
        for sign in (-1,1):
            w.box(c+sign*1.9,0,.11,.11,3.71,iron,2.37)
            w.box(c+sign*6.58,3.83,8.62,.88,.49,"723c33",.41)
    for z,d,h in [(5.35,.34,.26),(9.37,.52,.42),(39.08,.38,.2),(41.08,.73,.32),(41.55,1.12,.35)]:
        w.box(c,z,w.length,d,h,stone,d/2-.03)
    for sign in (-1,1):
        x = c+sign*(c-2.11)
        p(x,9.8,4.2,29.26,"bc906a",.03)
        if m.detail:
            for j in range(64):
                p(x,9.84+j*.45,4.18,.064,shade,.06)
    # Street elevation has a tripartite middle opening through the shaft.
    for level in range(3,12):
        sill = 10.04+(level-3)*3.64
        for i in range(-3,4):
            x = c+i*(3.01 if south else 3.29)
            triple = i==0 and level<=8
            width = 2.66 if triple else 1.42
            h = 1.03 if level==11 else 2.22
            tint = room_window("516271",*w.pt(x,sill))
            p(x,sill-.1,width+.26,h+.21,stone if level<6 or triple else shade,.1)
            p(x,sill,width,h,tint,.15)
            if triple:
                for sign in (-1,1):
                    p(x+sign*.8,sill,.16,h,light,.21)
            if m.detail:
                p(x,sill+h*.53,width,.094,sash,.18)
                w.box(x,sill-.14,width+.38,.31,.13,light,.15)
                if level<11:
                    for sign in (-1,1):
                        p(x+sign*(width/2+.05),sill,.09,h,sash,.19)
                    a,b = width*.5+.14,width*.5+.39
                    w.model.quad(w.pt(x-a,sill+h,.22),w.pt(x+a,sill+h,.22),
                                 w.pt(x+b,sill+h+.32,.22),w.pt(x-b,sill+h+.32,.22),light)
                    p(x,sill+h,.31,.44,stone,.26)
                if level==4 and abs(i)<2:
                    p(x,sill-.99,width+.15,.62,stone,.13)
                    p(x,sill-.85,width-.19,.33,shade,.17)
                if (level==4 and abs(i)<3) or (triple and level in (6,7)):
                    fan(m,w,x,sill+h+.24,.88,.57,light,.27)
                    fan(m,w,x,sill+h+.24,.65,.42,shade,.31)
            if level==11 and i<3:
                p(x+(1.505 if south else 1.645),39.45,1.2,1.33,stone,.1)
                p(x+(1.505 if south else 1.645),39.65,.88,.94,shade,.14)
    for z in (9.98,31.77):
        balcony(m,w,c,z,12 if z<11 else 9.5)
        for sign in (-1,1):
            balcony(m,w,c+sign*(9.03 if south else 9.87),z,3.1)
    if south:
        for sign in (-1,1):
            balcony(m,w,c+sign*9.03,17.26,2.57)
    if m.detail:
        for i in range(25):
            w.box((i+.5)*w.length/25,40.94,.32,.78,.62,light,.47)


def build(m):
    # Through-block base and lower east court roof
    south = [(-13.028,-31.019),(9.995,-31.019)]
    north = [(11.628,30.484),(-13.023,30.484)]
    west = [(-13.024,16.405),(-5.86,16.405),(-5.86,13.636),(-7.303,13.636),
            (-7.306,-15.373),(-5.863,-18.525),(-13.027,-18.525)]
    lip = [(9.999,26.456),(11.628,26.456)]
    east = [(9.996,-18.25),(2.72,-18.25),(4.43,-15.01),(4.45,12.8),
            (3.68,12.8),(3.68,16.405),(9.998,16.405)]
    m.prism(south+lip+north+west,0,9,court,slate)
    m.prism(south+east+lip+north+west,9,41.9,buff,slate)
    front(m,m.wall(*south),True)
    front(m,m.wall(*north),False)
    # Two unequal end roofs and the taller central bar
    m.prism(south+east[:3]+[(4.43,-10.52),(-7.305,-10.52)]+west[-3:],41.9,45.4,court,slate)
    m.prism(east[4:]+[lip[0],(-13.024,26.456)]+west[:4]+[(-7.303,12.8)],41.9,45.1,court,slate)
    m.box(-1.43,1.14,41.9,11.74,23.32,8.9,court,top=slate,bottom=False)
    m.box(-4.5,-19.12,45.4,3.65,6.65,3.1,stone,top=slate,bottom=False)
    # Court windows and returns. Leave party faces blind.
    for a,b,n,low,high in [
        (west[3],west[4],10,3,13),(east[2],east[3],10,3,13),
        (east[0],east[1],3,3,11),(east[5],east[6],3,3,11),
        (south[1],east[0],3,6,11),(east[6],lip[0],3,6,11),
        (south[0],south[1],7,12,12),
        ((9.999,26.456),(-13.024,26.456),7,12,12),
        ((-7.3,-10.52),(4.44,-10.52),4,13,13),
        ((4.44,12.8),(-7.3,12.8),4,13,13)]:
        wall=m.wall(a,b)
        for j in range(low,high+1):
            for k in range(n):
                x=(k+.5)*wall.length/n
                z=10.14+(j-3)*3.59
                if j>=12 and abs(wall.xy(x)[1])>13 and n==10:
                    continue
                mat=room_window("535d64",*wall.pt(x,z))
                wall.panel(x,z,1.12,1.87,mat,.085)
                if m.detail:
                    wall.panel(x,z+.99,1.12,.085,sash,.13)
                    wall.panel(x,z-.14,1.36,.13,stone,.14)
    # The end roofs turn inward around the high shaft.
    m.box(-6.45,-16.94,45.4,.2,3.41,.33,stone,.43,bottom=False)
    m.box(3.45,-16.62,45.4,.2,3.62,.33,stone,-.486,bottom=False)
    for x,y,z,dx,dy in [
        (-7.19,-12.94,45.4,.22,4.84),(4.31,-12.75,45.4,.22,4.46),
        (-5.75,15.0,45.1,.22,2.77),
        (3.79,14.6,45.1,.22,3.6),
        (11.51,28.4,41.9,.2,3.84),(-12.92,28.4,41.9,.2,3.84),
        (9.88,-1,9,.22,33.9)]:
        m.box(x,y,z,dx,dy,.33,stone,bottom=False)
    for x,y,z,w,d in [(-1.43,1.14,50.8,11.74,23.32),(-1.51,-25,45.4,23,12),
                      (-1.51,21.45,45.1,23,10)]:
        for sign in (-1,1):
            m.box(x+sign*(w/2-.1),y,z,.2,d,.27,stone)
            m.box(x,y+sign*(d/2-.1),z,w-.4,.2,.27,stone)
    for x,y in [(-3.65,-18.32),(-4.95,-19.9)]:
        m.box(x,y,48.5,.77,1.13,.37,metal("979597"))
    for x,y,z in [(-5.9,6,50.8),(-5.9,9,50.8),(2,-23,45.4),(3,18,45.1),(-4,19,45.1)]:
        m.box(x,y,z,1.56,2.15,.87,metal("a59e90"))
        if m.detail:
            for dy in (-.48,.48):
                m.column(x,y+dy,z+.87,.41,.11,iron,8)
    for x,y in [(-4.5,-1),(1.5,5)]:
        m.box(x,y,50.8,.84,.95,1.34,brick("a86850"),top=stone)
    m.box(.7,-2,50.8,.7,3.6,.48,metal("beb5a6"))
