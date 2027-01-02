"""Robert Maynicke's through-block loft. Local X runs from Broadway to Crosby."""
from math import cos, sin, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="476 Broadway", group="building", at=[-73.99983885, 40.72120573],
             angle=-32.208186, view=[-25, -1.4, 24, 19.67, 42, 114], frame=320,
             replace=[[0, 0, 1.5, 1.5]])

plan = [(-26.17, -8.753), (2.497, -8.753), (2.495, -1.19),
        (37.482, -1.19), (37.48, 5.94), (-26.173, 5.94)]
stone, light, shade = "d3bfa6", "eedbc1", "ab927b"
iron, sash = metal("393840"), "322f32"
roof = "bcb6ac"


def broadway(m, w):
    mid = w.length / 2

    def band(z, h, depth, paint, width=14.69):
        w.box(mid, z, width, depth, h, paint, depth/2-.025)

    # Limestone ground order with two outer doorways and bowed display case.
    w.panel(mid, 0, 14.69, 14.76, stone)
    w.panel(mid, .05, 12.14, 9.22, sash, .07)
    for sign in (-1, 1):
        pier = mid + sign*6.66
        w.box(pier, 0, 1.34, .48, 1, iron, .2)
        w.box(pier, 1, 1.31, .45, 7.81, stone, .19)
        w.box(pier, 8.81, 1.36, .62, .49, light, .28)
        door = mid + sign*5.04
        w.panel(door, .18, 1.76, 4.43, glass("374753"), .11)
        w.box(door, 4.77, 2, .39, 1.03, stone, .16)
        w.panel(door, 4.94, 1.41, .66, shade, .38)
        if m.detail:
            for i in range(1, 11):
                w.panel(pier, 1+i*.71, 1.3, .048, shade, .44)
            w.panel(door, 0, .09, 3.36, iron, .16)
            w.panel(door, 3.27, 1.8, .18, iron, .17)
            for j in (-1, 1):
                w.box(door+j*.18, 1.1, .05, .08, .7, light, .17)
        x, y = w.xy(mid+sign*3.6, .47)
        n = 14 if m.detail else 8
        m.column(x, y, 0, .7, 1.14, iron, n)
        m.column(x, y, 1.14, .6, 7.55, stone, n, upper=.52)
        m.column(x, y, 8.69, .56, .31, light, n, upper=.73)
        m.box(x, y, 9, 1.47, 1.52, .3, stone)
        if m.detail:
            for z, r in [(1.14, .68), (1.32, .64), (8.57, .58)]:
                m.column(x, y, z, r, .1, light, n)
            for dy in (-.44, .44):
                m.beam((x-.43,y+dy,8.92), (x-.85,y+dy,8.92), .3, stone, 10)
                m.beam((x-.82,y+dy,8.92), (x-.9,y+dy,8.92), .16, shade, 8)
    for i in range(5):
        s = mid+(i-2)*2.52
        w.panel(s, 5.94, 1.94 if i in (0,4) else 2.29, 3.16,
                room_window("52606a", *w.pt(s,5.94)), .12)
    corners = [(-3.14,.04),(-2.38,.89),(2.38,.89),(3.14,.04)]
    for (a,d), (b,e) in zip(corners, corners[1:]):
        face = m.wall(w.xy(mid+a,d), w.xy(mid+b,e))
        for z, h, color in [(0,.59,iron),(.59,3.96,glass("355370")),
                            (4.55,.19,iron),(4.74,.75,glass("50647a")),(5.49,.45,iron)]:
            face.panel(face.length/2, z, face.length, h, color, 0)
        if m.detail:
            for j in range(3 if a == -2.38 else 1):
                face.panel(.05+j*1.55, .59, .09, 4.9, iron, .04)
    w.box(mid, 5.94, 6.15, 1.05, .22, iron, .46)
    for z,h,d,col in [(9.3,.46,.74,stone),(9.76,.16,.84,shade),(9.92,.24,.94,light),
                      (14.57,.24,.36,light),(34.03,.23,.32,stone),
                      (37.93,.43,.47,stone),(38.36,.2,.62,light)]:
        band(z,h,d,col)

    for i in range(6):
        s = mid+(i-2.5)*2.61
        w.box(s,34.26,.49,.29,3.67,light,.12)
        if m.detail:
            w.box(s,37.53,.66,.37,.31,stone,.16)
            w.panel(s,34.46,.23,2.96,stone,.29)
            if i in (0,5):
                for z in (13.5,37):
                    for j in range(12):
                        t = j*pi/6
                        w.box(s+.38*cos(t),z+.42*sin(t),.2,.22,.22,shade,.32)

    for row,z in enumerate([10.65,15.18,19.05,22.92,26.79,30.66,34.67,38.99,42.32]):
        arch = row == 8
        h = 3.34 if row == 0 else 3.02 if arch else 2.78 if row != 7 else 2.24
        for i in range(5):
            s = mid+(i-2)*2.61
            pane = room_window(("566476","657887","4b5869")[(i+row)%3], *w.pt(s,z))
            if arch:
                w.arch(s,z-.17,2.29,h+.55,light,.08,10)
                w.arch(s,z,1.94,h,sash,.13,10)
                w.arch(s,z+.1,1.72,h-.23,pane,.17,10)
            else:
                w.panel(s,z,2.05,h,sash,.085)
                w.panel(s,z+.1,1.85,h-.2,pane,.13)
                if row in (0,6,7) or m.detail:
                    w.box(s,z-.15,2.19,.28,.15,light,.12)
            w.panel(s,z+h*.52,1.91,.105,sash,.21)
            if not arch:
                w.panel(s,z,.105,h,sash,.19)
            if 1 <= row <= 5 or row == 7:
                for half,flare,base,rise,color,out in [(1,.21,0,.39,stone,.09),
                                                        (.115,.095,-.02,.51,light,.15)]:
                    w.model.quad(w.pt(s-half,z+h+base,out),w.pt(s+half,z+h+base,out),
                                 w.pt(s+half+flare,z+h+rise,out),w.pt(s-half-flare,z+h+rise,out),color)
            if m.detail and row in (6,7,8):
                w.box(s,z+h, .35,.34,.37,light,.14)
                if not arch:
                    w.box(s,z+h+.17,2.16,.31,.13,stone,.09)

    # Deep shadow beneath bracketed sheet-metal crown.
    for z,h,d in [(45.38,.22,.52),(45.6,.86,.35),(46.46,.23,1.45),(46.69,.34,1.59)]:
        band(z,h,d,iron)
    for i in range(15):
        w.box(mid+(i-7)*.97,45.84,.34,1.16,.62,metal("514b49"),.76)
    if m.detail:
        for i in range(41):
            for z,d,c in [(9.72,.85,light),(38.08,.55,light),(45.55,.57,iron)]:
                w.box(mid+(i-20)*.35,z,.18,.24,.2,c,d-.11)


def lofts(m, walls):
    # Exposed strips of party wall and the return to the light court.
    for idx, centers, start in [
        (0,[4,6.5,9,14,16.5,19,23,25.5],18.95),
        (1,[2,4.7],6.55),
        (2,[2,5,7.5,11,13.5,16,20,22.5,25,30,32.5],22.82),
        (3,[1.4,3.56,5.72],6.55),
        (4,[3,5.5,8,13,15.5,18,24,26.5,32,38,40.5,45,47.5,53,55.5,58],26.69)]:
        w = walls[idx]
        for s in centers:
            for z in (6.55,10.75,15.08,18.95,22.82,26.69,30.56,34.43,38.3,42.17):
                if z < start or (idx==2 and 11<=s<=22.5 and z<30): continue
                width = 1.55 if idx==3 else 1.38
                pane = room_window("505966", *w.pt(s,z))
                w.panel(s,z,width,2.51,pane,.055)
                w.panel(s,z-.14,width+.22,.14,stone,.08)
                if m.detail:
                    w.panel(s,z+1.25,width,.09,sash,.1)
                    w.panel(s,z+2.51,width+.19,.21,shade,.09)
                    for sign in (-1,1):
                        w.panel(s+sign*(width/2-.04),z,.08,2.51,sash,.14)
    rear = walls[3]
    for s in (1.4,3.56,5.72):
        rear.panel(s,0,1.87,5.61,iron)
        rear.panel(s,.36,1.58,4.91,glass("435364"),.08)
        rear.panel(s,3.41,1.62,.16,sash,.13)
    for z in (5.65,45.5,46.47):
        rear.box(3.56,z,7.12,.54,.33,stone,.22)


def terrace(m):
    # Parapet, deck and two surveyed enclosures.
    for x,y,w,d in [(5.65,5.76,63.28,.29),(-12,-8.58,28.26,.28),
                    (20.05,-1.02,34.7,.28),(2.32,-4.96,.28,7.05),
                    (37.3,2.38,.28,6.42)]:
        m.box(x,y,46.74,w,d,.54,shade,top=light)
    for x,y,w,d,h in [(2.42,2.81,8.8,6.26,50.8),(26.73,.11,8.35,2.55,50.2)]:
        m.box(x,y,46.7,w,d,h-46.88,brick("948074"))
        m.box(x,y,h-.18,w+.14,d+.14,.18,"ddd7c9")
        if m.detail:
            for j in (-1,0,1):
                m.box(x+j*1.71,y-d/2,h-2,1.14,.12,1.14,iron)
    m.box(-13.8,-1.42,46.76,18.6,9.33,.23,"95847a")
    for x,y,w,d in [(-20,-4,2.35,3.38),(-17,2,2.65,1.48),(-7,-3,2.63,1.85),
                    (10,2.5,3.34,3),(34,1.35,2.02,1.93)]:
        m.box(x,y,46.75,w,d,.86,metal("857d73"),top=glass("849da2"))
        if m.detail:
            for j in (-1,0,1):
                m.box(x+j*w*.28,y,47.59,.09,d+.04,.09,iron)
    for j in range(9):
        m.box(15+j*2.19,4.92,46.77,1.56,.81,.51,"876754",top="67734e")
    # Compact silver tank on a continuous curb with a conical lid.
    m.column(13.85,1.04,46.77,1.52,.63,iron,12)
    m.column(13.85,1.04,47.4,1.4,2.46,metal("b7b6ad"),12)
    m.column(13.85,1.04,49.86,1.4,.64,metal("d1cec3"),12,upper=.13)
    if m.detail:
        for z in (47.55,48.34,49.13,49.73):
            m.column(13.85,1.04,z,1.44,.075,iron,12,cap=False)


def build(m):
    walls = [m.wall(a,b) for a,b in zip(plan,plan[1:]+plan[:1])]
    m.prism(plan,0,46.8,brick("927368"),cap=roof)
    walls[5].panel(7.346,14.76,14.69,30.68,brick("ac9481"),.025)
    broadway(m,walls[5])
    lofts(m,walls)
    terrace(m)
