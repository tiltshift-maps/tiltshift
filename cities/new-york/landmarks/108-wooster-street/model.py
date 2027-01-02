from art import brick, metal, glass, room_window, circle

# Along Wooster towards Spring, then inward towards Greene.
PLACE = dict(name="108 Wooster Street", at=[-74.00037095, 40.72469784],
             angle=-122.42323, group="building", view=[0, -10, 17, 19.91, 39, 115],
             replace=[[0, 0, 3, 3]],
             buildingCut=[[(-15.116, -14.27), (-14.38, -14.27),
                           (-14.38, 14.81), (-15.116, 14.81)]])

front = -14.817
iron = metal("363638")
pewter = metal("635f59")
sash = metal("bac0b9")
stone = "e0c5a3"
shade = "b59576"
red = brick("b55742")
roof = "645e5d"


def build(m):
    box = m.box
    # Low infill behind the U and two raised service houses.
    plan = [(-15.124, front), (15.116, front), (15.123, 14.816),
            (7.1, 14.816), (7.1, 9.47), (4.74, 9.47), (4.74, 6.71),
            (-5.11, 6.71), (-5.11, 9.45), (-7.69, 9.45),
            (-7.69, 14.817), (-15.117, 14.817)]
    m.prism(plan, 0, 25.9, brick("985441"), cap=roof)
    box(-.295, 12.108, 0, 14.79, 5.416, 7.7, "746e65")
    box(-.185, 8.05, 7.7, 9.85, 2.8, 20.9, brick("845041"), top="95897e")
    m.prism([(-2.67,-12.2), (-.28,-12.2), (-.28,-1.62), (-3.24,-1.62),
             (-3.24,-9.8), (-2.67,-9.8)], 25.9, 29.2, brick("754d43"), cap="554f50")
    for x in (-14.97, 14.97):
        box(x, 0, 25.9, .26, 29.6, .34, shade)
    for x in (-11.4, 11.1):
        box(x, 14.65, 25.9, 7.35, .25, .32, shade)

    def face(x, z, w, h, tint, out=.05, y=front):
        d = y-out
        l, r = x-w/2, x+w/2
        if out < 0:
            l, r = r, l
        m.quad((l,d,z), (r,d,z), (r,d,z+h), (l,d,z+h), tint)

    def trim(x, z, w, h, color, depth):
        box(x, front-depth/2+.008, z, w, depth+.016, h, color)

    # Iron shopfronts. End pilasters and decorated heads frame each triplet.
    trim(0, 0, 30.2, 4.63, pewter, .08)
    trim(0, 4.63, 30.22, 21.27, red, .025)
    for j in range(5):
        x = (j-2)*7.44
        trim(x, 0, .46, 4.07, iron, .3)
        trim(x, 0, .57, .49, pewter, .36)
        trim(x, 4.07, .59, .54, pewter, .35)
        if m.detail:
            for z in (.49, 3.72, 4.04, 4.54):
                trim(x, z, .61, .065, sash, .385)
            for dx in (-.13, .13):
                box(x+dx, front-.36, 4.21, .14, .07, .14, iron, .785)
        trim(x, 5.06, .46, 18.94, brick("aa4f3b"), .15)
        for z in (5.06, 12.72, 21.03):
            trim(x, z, .49, .35, stone, .19)
    for j in range(4):
        center = (j-1.5)*7.44
        for k in (-1, 0, 1):
            x = center+2.32*k
            door = k == 0 if j in (0, 3) else k == (1 if j == 1 else -1)
            z = .23 if door else .72
            face(x, z, 2.13, 3.21-z, room_window("394f58", x, front, z), .112)
            face(x, 3.35, 2.13, .84, glass("34454b"), .113)
            if m.detail:
                trim(x, 3.21, 2.17, .14, sash, .18)
            else:
                face(x, 3.21, 2.17, .14, sash, .18)
            trim(x, z-.12, 2.17, .12, pewter, .22)
            if door:
                trim(x, .23, .11, 2.98, sash, .2)
                trim(x, .24, 2.12, .43, sash, .155)
                trim(x, .01, 2.24, .1, iron, .53)
            if m.detail:
                for dx in (-1.08, 1.08):
                    trim(x+dx, .12, .092, 4.08, sash, .17)
                if not door:
                    for i in range(11):
                        face(x-1+i*.2, .1, .038, .48, iron, .143)
                else:
                    for dx in (-.155, .155):
                        trim(x+dx, 1.18, .04, .37, stone, .21)

    # Brick spandrels, belt courses and the pierced effect at the cornice.
    for z, h, depth, paint in [(4.2,.4,.265,iron), (4.61,.12,.38,pewter),
                               (4.98,.13,.32,stone), (12.69,.27,.31,stone),
                               (13.29,.12,.27,shade), (21.04,.16,.22,stone),
                               (24.66,.17,.32,shade), (25.51,.39,.42,stone),
                               (25.9,.21,.59,shade)]:
        trim(0, z, 30.23, h, paint, depth)
    for i in range(24):
        face((i-11.5)*1.24, 24.98, .78, .38, "653d35", .081)
        if m.detail:
            trim((i-11.5)*1.24, 25.36, .91, .08, stone, .19)

    floors = [(5.14,3.06), (9.35,2.97), (13.72,2.7), (17.63,2.65), (21.55,2.63)]
    for row, (z,h) in enumerate(floors):
        for i in range(12):
            x = (i//3-1.5)*7.44+(i%3-1)*2.21
            pane = room_window(("48606b","546870","394e5d")[(i+row*2)%3], x, front, z)
            face(x,z,1.21,h,pane,.084)
            trim(x,z-.117,1.46,.117,stone,.226)
            if row in (0, 3):
                trim(x,z+h,1.57,.31,stone,.184)
                if m.detail:
                    for side in (-1,1):
                        trim(x+side*.693,z+h-.18,.184,.28,stone,.202)
                        face(x+side*.693,z+h-.05,.113,.111,shade,.24)
                    if i%3 != 2:
                        trim(x+1.105,z+h-.03,.64,.13,stone,.108)
            if m.detail:
                for dx in (-.637,.637):
                    face(x+dx,z,.08,h,sash,.127)
                face(x,z,.047,h,sash,.116)
                face(x,z+h*.53,1.21,.091,sash,.148)
                if row not in (0,3):
                    face(x,z+h,1.41,.106,shade,.175)
                if (i+row*3)%7 == 1:
                    trim(x,z+.02,.79,.41,"a29e90",.51)
                    face(x,z+.08,.66,.28,iron,.522)
        for y, xs in ((14.816,(-13.7,-11.5,-9.3,8.6,10.9,13.2)),
                      (9.45,(-6.42,-3.84,-1.42,1,3.42,5.98))):
            for x in xs:
                face(x,z+.15,1.16,h-.23,room_window("45535a",x,y,z),-.057,y)
                if m.detail:
                    face(x,z,1.39,.15,shade,-.11,y)
                    face(x,z+h*.55,1.18,.08,pewter,-.095,y)
    escapes(m, floors)
    rooftop(m)


def escapes(m, floors):
    for x in (-11.16,11.16):
        for row,(z,_) in enumerate(floors):
            m.box(x,front-.68,z-.14,4.12,1.4,.14,iron)
            for s in (-1,1):
                a = x+2*s
                m.wire((a,front-.14,z+.98),(a,front-1.34,z+.98),.043,iron)
                m.wire((a,front-.14,z),(a,front-.14,z+.98),.04,iron)
                m.wire((a,front-.15,z-.76),(a,front-1.27,z),.046,iron)
            for h in ((.22,.84,1) if m.detail else (1,)):
                m.wire((x-2,front-1.34,z+h),(x+2,front-1.34,z+h),.037,iron)
            n = 15 if m.detail else 6
            for k in range(n+1):
                a = x-2+4*k/n
                m.wire((a,front-1.34,z),(a,front-1.34,z+1),.025,iron)
            end = floors[row+1][0] if row<4 else 26.15
            dx = (-1 if row%2 else 1)*1.31
            for y in (front-.42,front-1.08):
                m.beam((x-dx,y,z),(x+dx,y,end),.071,iron,4)
            if m.detail:
                for t in range(1,14):
                    a = x-dx+2*dx*t/14
                    b = z+(end-z)*t/14
                    m.wire((a,front-.4,b),(a,front-1.1,b),.047,iron)


def rooftop(m):
    for x,y in [(6,-7),(11,-4),(6,0),(-9,-6)]:
        m.box(x,y,25.9,3.45,4.15,.24,shade)
        m.box(x,y,26.14,2.99,3.69,.105,glass("465054"))
        if m.detail:
            for dx in (-.72,0,.72):
                m.box(x+dx,y,26.245,.061,3.7,.05,pewter)
            for dy in (-.9,0,.9):
                m.box(x,y+dy,26.295,3.02,.067,.04,pewter)
    for x,y,z in [(-11,9,25.9),(-10,11,25.9),(1,8,28.6),(-1.72,-3,29.2)]:
        m.box(x,y,z,1.42,1.56,.72,"b5b2a3")
        if m.detail:
            m.column(x,y,z+.72,.5,.07,iron,10)
    x,y = 11.63,11.17
    wood = "926748"
    n = 16 if m.detail else 10
    for dx in (-1.26,1.26):
        for dy in (-1.26,1.26):
            m.box(x+dx,y+dy,25.9,.21,.21,2.4,iron)
            m.wire((x+dx,y+dy,25.9),(x-dx,y+dy,28.3),.067,iron)
        m.box(x+dx,y,28.3,.37,3.9,.27,iron)
    m.cap(circle(x,y,2.19,n)[::-1],28.57,iron)
    m.column(x,y,28.57,2.19,4.67,wood,n,cap=False)
    for z in (28.57,29.4,30.4,31.7,33.09) if m.detail else (28.57,33.09):
        m.lathe(x,y,[(2.19,z),(2.23,z+.02),(2.23,z+.08),(2.19,z+.095)],iron,n)
    m.cap(circle(x,y,2.32,n)[::-1],33.24,iron)
    m.column(x,y,33.24,2.32,1.05,"bf9069",n,upper=.13)
