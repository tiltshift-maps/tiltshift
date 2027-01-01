"""McCaddin Memorial Hall, with its south circulation gallery."""
from art import ashlar, brick, glass, metal, room_window

PLACE = dict(name="Ss. Peter and Paul–Epiphany Church & Emmaus Center",
             at=[-73.96417877, 40.71361136], angle=-26.123, group="building",
             view=[6, 0, 11, 19.52, 53, -16], detail=52, replace=[[0, 0, 4, 4]])

buff = brick("d9ad71")
stone = ashlar("e5cba5")
cream = "f3dfbb"
shade = "967657"
iron = metal("3c3735")
roof = "b6b2a8"
wood = "82472b"


def build(m):
    fine = m.detail
    # Survey axes along the long walls. The north rear corner tapers.
    hall = [(-20.94,-7.39),(23.71,-7.38),(23.71,9.45),
            (-13.4,9.45),(-20.95,8.52)]
    m.prism(hall, 0, 22.1, buff, cap=roof)
    m.box(-16.925,-11.445,0,8.03,8.11,14.8,buff,top=roof)
    # Low ridge and hipped end behind the front parapet.
    a,b,c,d = (-12.7,-7.23,22.11),(23.5,-7.23,22.11),(23.5,9.3,22.11),(-12.7,9.3,22.11)
    e,f = (-12.7,1.035,22.6),(17,1.035,22.6)
    m.quad(a,b,f,e,"e6e1d6")
    m.quad(e,f,c,d,"c6c5bf")
    m.tri(b,c,f,"dad7cb")
    m.tri(a,e,d,roof)
    for side in m.walls(hall):
        side.box(side.length/2,21.98,side.length,.29,.4,stone)
    for x,y,z,w,d in [(-16.9,-11.45,14.8,8,8),(-16.85,.6,22.1,7.5,15)]:
        for sign in (-1,1):
            m.box(x,y+sign*(d/2-.13),z,w,.24,.43,stone)
            m.box(x+sign*(w/2-.13),y,z,.24,d-.52,.43,stone)

    def pane(w,s,z,width,h,arched=True,offset=0,trim=True):
        tint = room_window("455865", *w.pt(s,z))
        face = w.arch if arched else w.panel
        if trim and fine:
            face(s,z-.08,width+.5,h+.4,stone,offset+.04)
        if fine:
            face(s,z,width+.16,h+.09,iron,offset+.08)
        face(s,z+.06,width,h-.06,tint,offset+.13)
        if fine:
            w.box(s,z-.1,width+.39,.18,.13,cream,offset+.12)
            for fraction in ([.36,.79] if h>6 else [.51]):
                w.panel(s,z+h*fraction,width,.082,iron,offset+.17)
            if width>1.3:
                w.panel(s,z,.08,h,iron,offset+.17)

    front = m.wall((23.71,-7.38),(23.71,9.45))
    mid = 8.415
    def band(z,w,depth,h,color,out=0):
        front.box(mid,z,w,depth,h,color,out)

    band(0,16.85,.22,2.36,stone)
    band(2.36,16.9,.44,.18,cream)
    band(7.33,16.88,.25,.4,stone)
    band(7.73,16.95,.35,.1,cream)
    band(7.84,5.68,.48,14.52,buff)
    for center in (3.23,13.6):
        for z in (2.8,8.4,14.6):
            for j in (-1,0,1):
                s = center+j*1.26
                pane(front,s,z,.76,3.98 if z<10 else 3.55,z!=8.4,trim=z!=8.4)
                if fine and z==2.8:
                    front.panel(s,.45,.79,.86,iron,.16)
            front.box(center,z-.18,4.19,.28,.15,stone,.09)
        front.box(center,12.48,4.16,.28,.65,stone,.07)
        front.box(center,13.13,4.34,.38,.12,cream,.1)
        if fine:
            front.box(center,19.52,4.61,.14,.14,shade,.01)
            for dx in (-2.33,2.33):
                front.box(center+dx,7.83,.28,.18,11.87,buff,.055)

    # Superposed arches over the central double doors and paired balcony doors.
    for dx in (-.84,.84):
        pane(front,mid+dx,15,.82,3.86,offset=.25)
    front.arch(mid,7.75,5.32,6.52,stone,.3)
    front.arch(mid,7.75,4.61,5.93,shade,.34)
    front.arch(mid,7.75,4.32,5.69,cream,.38)
    for dx in (-.98,.98):
        pane(front,mid+dx,8.13,1.27,3.33,offset=.4)
        front.panel(mid+dx,8.15,1.3,1.88,wood,.62)
    band(13.64,.55,.49,.88,stone,.49)
    band(1.22,5.36,.66,6.41,stone,.3)
    front.arch(mid,1.2,3.94,5.49,cream,.66)
    front.arch(mid,1.2,3.41,5.07,iron,.71)
    front.arch(mid,1.2,3.14,4.87,glass("393638"),.75)
    for sign in (-1,1):
        s = mid+sign*.69
        front.panel(s,1.23,1.34,3.06,wood,.81)
        if fine:
            for dx in (-.31,.31):
                for z,h in [(1.44,.93),(2.5,1.52)]:
                    front.panel(s+dx,z,.5,h,"a26137",.86)
        for dx in (2.13,2.58):
            x,y=front.xy(mid+sign*dx,.76)
            m.column(x,y,1.2,.22,3.14,stone,8)
            m.column(x,y,4.34,.18,2.41,cream,8,.14)
            if fine:
                for z in (4.23,4.53,6.47):
                    m.column(x,y,z,.27,.19,stone,8)
        if fine:
            front.box(mid+sign*2.59,3.56,.19,.25,.5,iron,.84)
    for z,w,h,d,col in [(4.34,5.66,.18,.32,stone),(6.7,5.61,.2,.63,shade),
                         (6.9,5.85,.74,.62,stone),(7.64,6,.24,.77,cream),
                         (7.88,5.76,.87,.45,stone),(8.75,5.94,.18,.59,cream)]:
        band(z,w,d,h,col,.65)
    for i in range(7):
        band(i*.175,4.35,3.1-i*.32,.18,stone,(3.1-i*.32)/2)

    # Projecting cornice with raised centre, pierced rail and four tapered pinnacles.
    for z,d,h,col in [(20.28,.61,.18,shade),(20.46,.72,.36,stone),
                      (20.82,1,.17,cream),(20.99,1.24,.2,shade),(21.19,1.3,.14,stone)]:
        band(z,17.36,d,h,col)
    for s,w,rise in [(3.2,5.35,0),(mid,5.1,.38),(13.63,5.35,0)]:
        front.box(s,21.33,w,.41,1+rise,shade)
        front.box(s,22.33+rise,w,.56,.19,stone)
        if fine:
            for i in range(13):
                front.box(s+(i-6)*.39,21.42+rise,.16,.28,.9,stone,.25)
    for s in (.48,5.88,10.95,16.35):
        front.box(s,21.33,.87,.92,1.61,stone)
        x,y=front.xy(s)
        m.column(x,y,22.94,.46,.55,shade,8,.52)
        m.column(x,y,23.49,.52,1.95,stone,8,.13)
        m.column(x,y,25.44,.16,.2,cream,8,.08)

    # New gallery occupies part of the open return south of the old auditorium.
    pale = brick("c8aa87")
    for start,end,south,height in [(-12.91,6,-12.6,18.1),(6,13,-13.55,20),
                                   (13,20,-11.44,18.1)]:
        w=end-start
        m.box(start+w/2,(south-7.39)/2,0,w,-7.39-south,height,pale,top=roof)
        side=m.wall((start,south),(end,south))
        side.box(w/2,0,w,.15,6.1,stone)
        side.box(w/2,6.1,w,.33,.28,cream)
        side.box(w/2,height-.12,w,.36,.34,cream)
        if start==6:
            pane(side,3.5,6.54,4.6,11.7,False)
            side.arch(3.5,.12,5.68,5.48,cream,.16)
            for s in (2.26,4.74):
                side.arch(s,.14,2.1,3.98,wood,.22)
            if fine:
                for i in (-2,-1,1,2):
                    side.panel(3.5+i*.76,6.6,.08,11.64,iron,.23)
        else:
            for s in ([2.41,7.11,11.81,16.51] if start<0 else [4.28]):
                pane(side,s,7.53,1.94,9.08)
                pane(side,s,1.87,1.75,2.65,False,.09)
                side.arch(s,4.62,2.36,1.36,cream,.13)
    end=m.wall((20,-11.44),(20,-7.39))
    pane(end,2,7.53,1.94,9.08)
    pane(end,2,1.87,1.75,2.65,False)
    for z in (6.1,18):
        end.box(2,z,4.06,.25,.26,cream)
    reveal=m.wall((20,-7.38),(23.71,-7.38))
    for z in (2.8,8.4,14.6):
        pane(reveal,1.85,z,1,3.76,z!=8.4)

    north=m.wall(hall[2],hall[3])
    rear=m.wall(hall[-1],hall[0])
    for wall,count in [(north,11),(rear,4)]:
        for z in (2.8,8.4,14.6):
            for j in range(count):
                pane(wall,(j+.5)*wall.length/count,z,1.23,3.78,z!=8.4,trim=fine)
        for z in (2.34,7.32,20.75):
            wall.box(wall.length/2,z,wall.length,.31,.25,stone)
    wing=m.wall((-20.94,-15.5),(-12.91,-15.5))
    for z in (2,6.1,10.2):
        for s in (1.6,4,6.4):
            pane(wing,s,z,1,2.7,False,trim=False)

    # Embed both pitched-roof bases below the downhill edges (22.26 and 22.27 m).
    for x,y,z,w,d,h in [(-17,4,22.1,4,3,1.25),(-17,-1.6,22.1,4,2,1),
                         (-16,-12,14.8,3,3,.9),(9,-10,20,4,2,1.1),
                         (-3,-10,18.1,10,1.9,.78),(16,-9,18.1,3,2,.9),
                         (15,6,22.2,4,1.6,.71),(16,-4,22.2,3.5,1,.66)]:
        m.box(x,y,z,w,d,h,metal("96928a"),top="dbd7cd")
        if fine:
            for sign in (-1,1):
                m.column(x+sign*w*.23,y,z+h,min(d*.34,w*.2),.13,iron,8)
