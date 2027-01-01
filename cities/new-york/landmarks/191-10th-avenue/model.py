"""Guardian Angel School and rectory, with the open play yard to the south."""
from math import sin, cos, pi
from art import brick, ashlar, glass, metal, room_window, shingle

PLACE = dict(name="Guardian Angel School", at=[-74.00521745, 40.74684421],
             angle=-29.13, group="building", view=[2, 0, 8, 19.78, 42, -55],
             detail=62, replace=[[0, 0, 2, 2]])

red = brick("9d5342")
stone = ashlar("ead6b5")
edge = "f5e5c9"
shade = "67483d"
iron = metal("494341")


def build(m):
    # Clockwise avenue grid rotation. Registered roof divisions share vertices.
    west, east, north = -14.11, 15.98, 9.14
    def block(poly, height, cap):
        m.prism(poly, 0, height, red, cap=cap)

    block([(west,.15),(9.22,.15),(9.22,-1.15),(east,-1.15),
           (east,north),(west,north)], 16.7, "b3aaa0")
    block([(9.22,-10.28),(east,-10.28),(east,-1.15),(9.22,-1.15)],14.1,"aba39c")
    block([(west,-10.28),(-7.21,-10.28),(-7.21,-.66),(-8.45,-.66),
           (-8.45,.15),(west,.15)],14,"807876")
    block([(west,-14.48),(-3.82,-14.48),(-3.82,-10.28),(west,-10.28)],6.6,"827873")

    def opening(w, x, z, width, h, paint=None, trim=stone, offset=0):
        pane = paint or room_window("455462", *w.pt(x,z))
        n = 8 if m.detail else 4
        w.arch(x,z-.09,width+.32,h+.26,trim,.065+offset,n)
        w.arch(x,z,width,h,pane,.115+offset,n)
        if m.detail:
            w.box(x,z-.1,width+.39,.21,.105,edge,.11+offset)
            w.panel(x,z+h-width*.52,width,.067,iron,.15+offset)
            for sign in (-1,1):
                w.panel(x+sign*(width/2+.09),z+h-width*.5,.28,.12,edge,.16+offset)

    f = m.wall((east,-10.28),(east,north))
    side = m.wall((9.22,-10.28),(east,-10.28))
    for w in (f,side):
        mid=w.length/2
        w.box(mid,0,w.length,.17,1.23,stone)
        for z,h,d in [(1.22,.14,.26),(4.42,.14,.33),(13,.31,.41),(13.37,.63,.25),(14,.13,.46)]:
            w.box(mid,z,w.length,d,h,stone,.05)
        count=round(w.length/.57)
        for i in range(count):
            s=(i+.5)*w.length/count
            w.box(s,12.63,.19,.28,.44,stone,.055)
            if m.detail:
                w.box(s,12.78,.31,.33,.13,edge,.07)
                w.box(s,12.56,.13,.25,.1,shade,.05)
                w.panel(s,13.31,.56,.06,shade,.15)
    # Asymmetric stone repairs and toothed corner.
    for i,width in enumerate([1.85,1.4,1.07,.82,1.36,2.04,1.39,.86,.53,.4]):
        f.panel(width/2,4.57+i*.77,width,.775,stone,.04)
        side.panel(side.length-width*.29,4.57+i*.77,width*.58,.775,stone,.04)
    for i,(x,width) in enumerate([(9.8,1.25),(10.5,1.1),(10,1),(9.85,1.3),
                                  (10.35,.94),(10.95,1.1),(11.8,1.75),(12.47,1)]):
        f.panel(x,4.57+i*.425,width,.43,stone,.04)
        if i<6:
            f.panel(13.34+min(i,5-i)*.24,4.57+i*.425,.94,.43,stone,.04)
    for x in [2.48,5.38,10.45,12.46]:
        opening(f,x,1.44,.98,1.78)
        if m.detail:
            for dx in [-.29,-.1,.1,.29]:
                f.panel(x+dx,1.45,.04,1.53,iron,.2)
    for x in [1.56,4.93]:
        opening(side,x,1.44,1,1.8)
    for x in [8.15,16.35,18.36]:
        if x==16.35:
            f.box(x,.62,1.57,.25,2.86,stone,.07)
            f.panel(x,.63,1.2,2.37,"543628",.24)
        else:
            opening(f,x,.61,1.38,2.77,glass("30292b"))
            opening_trim=1.94
            f.arch(x,.56,opening_trim,3.1,stone,.042,8)
        for i in range(4):
            f.box(x,.15*i,1.67,.28,.16,stone,1.01-.27*i)
        if m.detail:
            for dx in [-.74,.74]:
                f.box(x+dx,.58,.1,.52,1.97,edge,.19)
            f.panel(x,.67,.055,2.09,iron,.27)
    f.box(8.15,2.69,1.82,1.02,.19,"883344",.5)
    f.arch(8.15,2.87,1.72,.89,"a44251",.96,10)
    for x in (10.38,12.38):
        opening(f,x,9.96,.96,1.89)
    opening(f,12.46,4.78,.94,2.18)
    for i in range(5):
        opening(f,15.13+i*.78,4.92,.56,1.68)
    f.arch(16.25,9.86,2.26,2.61,stone,.045,10)
    f.arch(16.25,10.03,1.88,2.19,red,.08,10)
    twin=room_window("405160",*f.pt(16.25,10.2))
    for x in [15.81,16.69]:
        opening(f,x,10.22,.64,1.35,twin,offset=.09)
    f.panel(18.53,9.96,.76,1.74,stone)
    f.panel(18.53,10.1,.38,1.43,"634338",.09)

    # Attic loggia, alternate pairs of blank panels and window triplets.
    f.box(14.27,14.12,10.29,.29,2.46,stone)
    for i in range(12):
        x=9.53+i*.86
        if i in (2,3,4,7,8,9):
            f.panel(x,14.39,.56,1.62,room_window("344858",*f.pt(x,14.39)),.2)
        else:
            f.panel(x,14.39,.56,1.62,"cfb998",.2)
        if i:
            f.box(x-.43,14.14,.125,.24,2.13,edge,.2)
            if m.detail:
                f.box(x-.43,16.03,.26,.3,.21,stone,.24)
    f.box(14.24,16.3,10.32,.56,.34,shade,.14)
    g=m.wall((9.22,-1.15),(east,-1.15))
    for x in (1.72,5.04):
        opening(g,x,14.21,1.85,2.13,red)
    m.tri(g.pt(0,16.7),g.pt(6.76,16.7),g.pt(3.38,18.39),red)
    m.tri((east,north,16.7),(9.22,north,16.7),(12.6,north,18.39),red)
    if m.detail:
        for i in range(21):
            f.box(.2+i*.436,14.13,.045,.05,.54,iron)
        f.box(4.56,14.65,8.8,.065,.055,iron)
    for r,out,c in [(.43,.06,stone),(.28,.1,iron)]:
        for i in range(12):
            def rim(j):
                return g.pt(3.38+r*cos(j*pi/6),16.91+r*sin(j*pi/6),out)
            m.tri(g.pt(3.38,16.91,out),rim(i),rim(i+1),c)
    for a,b,za,zb in [(8.93,12.6,16.68,18.51),(12.6,16.27,18.51,16.68)]:
        m.quad((a,-1.5,za),(b,-1.5,zb),(b,north,zb),(a,north,za),shingle("bf6648"))
        m.beam((a,-1.5,za),(b,-1.5,zb),.11,"dc9069")
        if m.detail:
            for i in range(1,9):
                x=a+(b-a)*i/9
                z=za+(zb-za)*i/9
                m.beam((x,-1.49,z),(x,north,z),.043,"d4805f",4)
    m.beam((12.6,-1.48,18.51),(12.6,north,18.51),.12,"d7855e")
    m.box(13.1,8.14,17.4,1,.61,1.18,red)
    # High Line and internal classroom elevations. Plain party walls.
    for w,count,levels in [
        (m.wall((west,north),(west,.15)),4,4),
        (m.wall((west,.15),(west,-10.28)),4,3),
        (m.wall((-8.45,.15),(9.22,.15)),8,4),
        (m.wall((-7.21,-10.28),(-7.21,-.66)),4,3),
        (m.wall((9.22,.15),(9.22,-10.28)),4,3)]:
        for j in range(levels):
            z=1.47+j*(3.88 if levels==4 else 4.26)
            for i in range(count):
                x=(i+.5)*w.length/count
                if j==0 and w.a[0]==-7.21 and i<1:
                    continue
                w.panel(x,z-.08,1.5,2.41,shade,.05)
                w.panel(x,z,1.31,2.24,room_window("516373",*w.pt(x,z)),.1)
                if m.detail:
                    w.panel(x,z,.075,2.24,iron,.15)
                    w.panel(x,z+1.55,1.32,.074,iron,.15)
                    w.box(x,z-.14,1.58,.23,.14,stone,.08)
        w.box(w.length/2,16.29 if levels==4 else 13.58,w.length,.27,.26,stone)
    # Parapets and small roof vents.
    for x,y,dx,dy,z in [(west+.1,-5,.2,10.5,14),(-10.65,-10.17,6.9,.2,14),
                         (-2.52,9.02,23.16,.21,16.7),(-2.52,.26,23.16,.21,16.7),
                         (-14,4.64,.2,8.99,16.7),(-9,-14.36,10.2,.2,6.6),
                         (-14,-12.4,.2,4.15,6.6)]:
        m.box(x,y,z,dx,dy,.32,red)
        m.box(x,y,z+.32,dx+.04,dy+.04,.08,"d2c5ad")
    for x,y,size in [(-10,5.9,1.3),(-7,4,1),(-4,4,1),(-1.9,5.3,1.1),(4.4,4.2,.83),(5.65,4.2,.83)]:
        m.box(x,y,16.7,size,size,.44,iron)
        m.box(x,y,17.14,size+.12,size+.12,.1,"897f74")
