"""Schepp Building. Local east faces Hudson, south faces Duane."""
from math import pi, cos, sin
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Schepp Building", group="building",
             at=[-74.0093659, 40.71750724], angle=-8.961894,
             view=[1,-2,21,19.31,55,-46], detail=64,
             replace=[[0,0,3,3]], buildingCut=[
                 [(-15.268,10.91),(14.908,10.91),(14.908,11.861),(-15.268,11.861)]])

W, E, S, N = -15.27, 14.909, -11.578, 11.861
A, B, C, D = 9.417, 15.632, -12.46, -6.267
plan = [(W,S),(A,S),(A,C),(B,C),(B,D),(E,D),(E,N),(W,N)]
red = brick("a34736")
terra = "c76a4e"
rust = "80372c"
iron = metal("383b40")
copper = metal("72978b")
granite = ashlar("d8b79b")
slate = "696862"


def build(m):
    fine = m.detail
    m.prism(plan,0,5.5,granite,False)
    m.prism(plan,5.5,31.9,red,False)
    # Fold the slate skirt back along Staple for two bays.
    low = [(W,S),(A,S),(A,D),(E,D),(E,N),(W,N),(W,-2.2),(W,-2.21)]
    high = [(W+1.38,S+1.38),(A,S+1.38),(A,D),(E-1.38,D),
            (E-1.38,N),(W,N),(W,-2.2),(W+1.38,-2.21)]
    m.prism(low,31.9,38.8,slate,"726a64",roof=high)
    m.box((A+B)/2,(C+D)/2,31.9,B-A,D-C,9.75,red,top=False,bottom=False)
    m.box((A+B)/2,(C+D)/2,41.65,B-A+.45,D-C+.45,.35,iron)
    m.box(12.5,-9.35,42,4.7,4.7,.2,"b3aaa1")

    def opening(w,x,z,b,h,r,paint,out=.09):
        # Recess shadow, arch ring and meeting rail.
        if not fine:
            w.panel(x,z,b,h-r*.5,paint,out)
            return
        for edge,color,d in [(.105,"542e29",out-.04),(0,paint,out)]:
            radius = b/2+edge
            w.panel(x,z-edge,2*radius,h-r+edge,color,d)
            if r:
                center = w.pt(x,z+h-r,d)
                pts = [w.pt(x+radius*cos(i*pi/6),z+h-r+(r+edge)*sin(i*pi/6),d)
                       for i in range(7)]
                for p,q in zip(pts,pts[1:]):
                    m.tri(center,p,q,color)
            elif edge:
                w.panel(x,z+h,2*radius,edge,color,d)
        if paint != rust:
            w.panel(x,z+h*.48,b,.085,iron,out+.036)

    faces = [(0,5),(2,1),(5,4),(7,5),(3,1)]
    for index,count in faces:
        w = m.wall(plan[index],plan[(index+1)%8])
        length = w.length
        pitch = length/count
        tower = index in (2,3)
        west = index == 7
        for z,h,d,col in [(5.35,.22,.32,"a88368"),(9.35,.16,.25,terra),
                          (17.12,.19,.26,terra),(27.98,.15,.26,terra),
                          (31.62,.28,.48,iron)]:
            if fine or z in (5.35,31.62):
                w.box(length/2,z,length,d,h,col)
            else:
                w.panel(length/2,z,length,h,col)
        if fine:
            for z in (8.12,12.24,16.12,19.94,23.5,27.06,30.38):
                w.panel(length/2,z,length,.16,terra,.026)
            for i in range(count+1):
                x = .23+(length-.46)*i/count
                w.box(x,.1,.56,.46,3.83,granite)
                w.box(x,3.91,.75,.56,.31,"bc9779")
                w.box(x,5.57,.41,.14,25.96,brick("ab4d38"))
                for z in (9.28,17.05,27.9):
                    w.box(x,z,.64,.33,.27,terra)
        for j in range(count):
            x = (j+.5)*pitch
            door = index == 0 and j == 3
            width = pitch-.98
            opening(w,x,.4,width,3.99,.55,glass("31404a"))
            if fine:
                for k in (-1,0,1):
                    w.panel(x+k*width/4,.38,.11,3.46,iron,.15)
                w.panel(x,3.35,width,.14,iron,.16)
                w.box(x,4.25,.38,.31,.46,"e6c9ac")
                if door:
                    w.box(x,3.03,4.16,1.9,.24,"615953",.89)
                    for side in (-1,1):
                        w.box(x+side*.91,.25,.15,.26,2.78,"a78059",.18)
                if index in (3,5) or door:
                    for k in range(3):
                        w.box(x,k*.14,width,1.19-k*.31,.14,"948779",.62-k*.15)
            for floor,(z,h,n,r) in enumerate([
                    (5.92,2.82,2,.78),(9.96,2.65,2,.28),(13.8,2.65,2,.28),
                    (17.66,2.65,3,.48),(21.22,2.65,3,.48),(24.78,2.65,3,.48),
                    (28.42,1.99,4,0)]):
                if west:
                    n,r = 2,.23
                step = (pitch-.67)/n
                for k in range(n):
                    u = x+(k-(n-1)/2)*step
                    blind = tower and ((n==3 and k==1) or (n==4 and k in (1,2)))
                    col = rust if blind else room_window(("354452","475764","394451")[(j+k+floor)%3],*w.pt(u,z))
                    opening(w,u,z,step*.71,h,r,col)
                    if fine and floor in (1,2):
                        w.panel(u,z+h-.07,.24,.32,terra,.19)
                    if fine and floor==0:
                        for side in (-1,1):
                            w.box(u+side*step*.405,z,.13,.22,2.11,"bf8565",.08)
                if fine:
                    w.box(x,z-.15,pitch-.52,.27,.13,terra)
            if fine:
                for k in range(5):
                    u = x+(k-2)*pitch/5
                    w.arch(u,30.65,pitch*.163,.79,rust,.08,6)
                    w.box(u,31.38,pitch*.19,.38,.19,terra)
            if tower:
                for z in (32.3,35.46,38.57):
                    crown = z>38
                    if crown and fine:
                        opening(w,x,z-.1,4.72,2.02,.66,rust)
                    for k in range(3 if crown else 4):
                        u = x+(k-(1 if crown else 1.5))*(1.41 if crown else 1.09)
                        col = rust if z==32.3 and k in (1,2) else room_window("3c4852",*w.pt(u,z))
                        opening(w,u,z,1.13 if crown else .8,
                                (1.74 if k==1 else 1.53) if crown else 2.11,.14,col,.18)
                    w.panel(x,z-.23,pitch,.2,terra,.17)
            elif not west or j>=3:
                for upper in (False,True):
                    z,d = (35.6,-.57) if upper else (31.91,.12)
                    width = 2.48 if upper else 3.02
                    w.box(x,z,width,1.48,2.98,iron if upper else red,d-.74)
                    for side in (-1,1):
                        u = x+side*width*.218
                        opening(w,u,z+.21,width*.34,2.37,0,room_window("42525d",*w.pt(u,z)),d+.1)
                    if not upper:
                        w.box(x,34.78,3.55,1.82,.21,iron,-.52)
                        m.prism([w.xy(x+u,v) for u,v in [(-1.8,.42),(1.8,.42),(1.8,-1.44),(-1.8,-1.44)]],
                                34.99,35.64,copper,roof=[w.xy(x+u,v) for u,v in
                                [(-1.26,-.52),(1.26,-.52),(1.26,-1.44),(-1.26,-1.44)]])
            elif west:
                for z in (32.45,35.7):
                    for u in (x-.92,x+.92):
                        opening(w,u,z,1.24,2.22,.2,room_window("404950",*w.pt(u,z)))
        if not tower:
            span = pitch*2 if west else length
            inset = 1.08 if index == 0 or west else 0
            mid = length-span/2 + (-inset if west else inset)/2
            w.box(mid,38.65,span-inset,.49,.23,copper,-1.27)
        if index==5:
            # Hudson escape bridges the central pier.
            x = pitch*2
            for z,t in zip([5.66,9.55,13.4,17.3,20.9,24.46,28.14],[9.55,13.4,17.3,20.9,24.46,28.14,31.9]):
                if not fine:
                    # Carry the landing into the masonry even without the fine piers.
                    w.box(x,z,4.62,1.30,.15,iron,.63)
                    w.box(x,z+1.1,4.62,.10,.09,iron,1.24)
                    for u in (-2.24,-1.12,0,1.12,2.24):
                        w.panel(x+u,z+.15,.085,.95,iron,1.24)
                    for v in (.39,1.03):
                        m.beam(w.pt(x-1.62,z+.10,v),w.pt(x+1.62,t+.05,v),.09,iron,4)
                    if t == 31.9:
                        w.box(x+1.62,t,.98,1.2,.12,iron,.59)
                    continue
                w.box(x,z,4.62,1.16,.15,iron,.69)
                if fine:
                    w.box(x,z+1.1,4.62,.09,.08,iron,1.25)
                    for i in range(17):
                        w.panel(x-2.24+i*.28,z,.055,1.11,iron,1.26)
                    for v in (.39,1.03):
                        m.beam(w.pt(x-1.62,z,v),w.pt(x+1.62,t,v),.083,iron,4)
                    for i in range(12):
                        w.box(x-1.62+i*.27,z+(t-z)*i/12,.26,.72,.07,iron,.71)

    # CityGML service roof corrected into the building frame.
    core = [(-2.31,7.52),(-2.31,-2.55),(-5.94,-2.55),(-5.94,-6.9),
            (-.59,-6.9),(-.59,-11.1),(2.84,-11.1),(2.84,-6.94),
            (5.27,-6.94),(5.27,-5.1),(2.63,-5.1),(2.63,7.52)]
    m.prism(core,38.8,42.5,brick("96604e"),"4c5052")
    m.box(1.12,-11.29,38.8,3.43,.55,3.7,red,top="4c5052")
    m.box(1,-10,42.5,1.18,1.07,1.32,iron)
    m.box(-12.25,-.86,38.8,3.51,3.51,2.03,iron)
    m.column(-12.25,-.86,40.83,2.04,4.47,"806651",16)
    for z in ((41.38,42.51,43.67,45.14) if fine else (45.14,)):
        m.column(-12.25,-.86,z,2.09,.11,iron,16)
    m.column(-12.25,-.86,45.3,2.22,.87,"99958a",16,upper=.13)
    for x,y in [(-9,6),(-9,9),(6,8),(9,5),(7,-3)]:
        m.box(x,y,38.8,2.32,2.15,.72,"c2b8a6")
        if fine:
            m.column(x,y,39.52,.81,.14,iron,10)
            m.column(x,y,39.66,.31,.1,"99958d",8)
    if fine:
        for x,y in [(6,3),(10,2),(-8,2),(-9,-6)]:
            m.box(x,y,38.8,2.16,1.26,.55,"705143")
            for i in (-.62,0,.62):
                m.column(x+i,y,39.35,.63,.91,"636a41",6,upper=.42)
        # Raised rim on the roof deck and seams on the metal bulkhead.
        for wall in (m.wall((W+1.5,S+1.6),(A,S+1.6)),
                     m.wall((E-1.6,D),(E-1.6,N)),
                     m.wall((W+1.6,-2.2),(W+1.6,S+1.6))):
            wall.box(wall.length/2,38.8,wall.length,.12,.33,iron)
        for y in range(-6,8,2):
            m.box(.14,y,42.5,4.92,.08,.06,"687073")
        for x in (-5.5,2.22):
            m.box(x,-5,42.5,.68,1.32,.34,"99988f")
        for x in (-1.5,1.5):
            m.box(x,4.7,42.5,.95,1.32,.15,iron)
            m.box(x,4.7,42.65,.75,1.12,.07,glass("70858a"))
