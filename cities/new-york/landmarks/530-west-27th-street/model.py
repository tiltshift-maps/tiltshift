"""West 27th Street, looking south at the two paired window bays."""
from math import sin, cos, pi
from art import brick, glass, metal, room_window

PLACE = dict(name="530 West 27th Street", at=[-74.00386815, 40.75061597],
             angle=-28.67, group="building", replace=[[0, 0, 3, 3]],
             view=[0, 11, 13, 19.88, 28, -160], frame=350)


def build(m):
    red, flank = brick("a15446"), brick("81473e")
    stone, ivory = "d6b997", brick("f0dcb2")
    iron, zinc = metal("302e30"), metal("858584")
    felt, canvas = "665e5a", "302e32"
    w, front, back = 6.127, 14.976, -9.61
    box = m.box

    # Lower roof and the irregular west roof enclosure.
    box(0, (front+back)/2, 0, 2*w, front-back, 22.4, flank, top=felt)
    west = [(-w,-6.78), (-5.22,-6.78), (-5.22,-2.15), (-3.62,-2.15),
            (-3.62,7.2), (1.56,7.2), (1.56,front), (-w,front)]
    m.prism(west, 22.4, 26.14, brick("b9a88f"), cap="a49e92")
    m.prism(west, 26.14, 26.3, zinc, cap="bcb9af")
    box(3.82,13.48,22.4,4.46,2.82,3.48,"938983",top="beb8ac")
    box(3.82,13.48,25.88,4.54,2.92,.15,zinc)
    for x in (-w+.1,w-.1):
        box(x,1.1,22.4,.2,21.42,.63,flank,top=stone)
    box(0,back+.11,22.4,2*w-.42,.22,.63,flank,top=stone)

    # Low, three-part service wing. The inner court jogs to the west.
    a,b,c = -4.68,-3.45,.80
    m.prism([(-w,-front),(b,-front),(b,-11.66),(a,-11.66),(a,back),(-w,back)],
            0,8.8,flank,cap="797474")
    m.prism([(b,-front),(c,-front),(c,back),(a,back),(a,-11.66),(b,-11.66)],
            0,5.5,flank,cap="554f4e")
    box((w+c)/2,(back-front)/2,0,w-c,front+back,9.5,flank,top="cbc4b4")
    for x,y,z,width in [(3.4,-12,9.5,3.5),(-5,-13,8.8,1.5),(-1,-13,5.5,1.8)]:
        box(x,y,z,width,1.42,.23,zinc)
        box(x,y,z+.23,width-.18,1.24,.12,glass("6b797d"))
        if m.detail:
            for i in (-1,0,1):
                box(x+i*width/4,y,z+.29,.06,1.35,.11,iron)

    # Weathered equipment and duct run beside the stepped headhouse.
    for x,y,z in [(-2.44,4.8,22.4),(-2.44,1.5,22.4),(-4.6,10,26.3)]:
        box(x,y,z,1.84,2.86,.24,iron)
        box(x,y,z+.24,1.68,2.68,.82,metal("c6beb0"))
        for dy in (-.63,.63):
            m.column(x,y+dy,z+1.06,.51,.09,iron,12)
            if m.detail:
                m.column(x,y+dy,z+1.15,.16,.045,zinc,8)
                for t in (-.29,0,.29):
                    box(x+t,y+dy,z+1.13,.036,.83,.05,zinc)
    box(-.85,1,22.4,.68,11,.56,zinc)
    box(-2.4,-4.18,22.4,2.42,.64,.56,zinc)
    if m.detail:
        for y in range(-4,7):
            box(-.85,y,22.89,.74,.08,.11,"b9b5aa")
        for x in (-2.6,.16):
            box(x,7.15,23.4,1.68,.16,1.7,iron)
            for i in range(9):
                box(x,7.02,23.48+i*.18,1.56,.16,.07,zinc)

    def face(x,z,width,height,paint,out=.08,depth=.12):
        assert min(width,height,depth)>0
        box(x,front+out-depth/2,z,width,depth,height,paint)

    # Red face brick, broad uninterrupted centre pier and two shallow reveals.
    face(0,0,2*w,23.45,red,.02,.24)
    for x,width in [(0,2.23),(-5.51,1.22),(5.51,1.22)]:
        face(x,4.36,width,14.08,red,.16,.18)
    for z,h,p in [(0,.38,iron),(4.12,.29,ivory),(4.41,.13,stone),
                  (18.44,.28,ivory),(18.72,.105,stone),(21.96,.31,ivory),
                  (23.37,.13,zinc)]:
        face(0,z,12.24,h,p,.23,.28)
    if m.detail:
        for z in (4.2,18.48):
            for i in range(49):
                face((i-24)*.246,z,.112,.167,"f6e6c3",.305,.10)
        for z in (18.03,18.15,22.35):
            face(0,z,12.2,.06,stone,.12,.14)

    for row in range(5):
        z=4.68+3.55*row
        for side in (-1,1):
            mid=side*3
            face(mid,z+2.24,3.77,.32,stone,.19,.2)
            face(mid,z-.1,3.77,.1,stone,.22,.23)
            for offset in (-1.02,1.02):
                x=mid+offset
                tint=("594e50","687378","807b75","4c5054")[int(x*7+row)%4]
                face(x,z,1.43,2.24,iron,.07,.09)
                face(x,z+.09,1.24,2.05,room_window(tint,x,front+.105,z+.09),.105,.06)
                face(x,z+1.09,1.34,.086,iron,.15,.09)
                if m.detail:
                    for sign in (-1,1):
                        face(x+sign*.68,z,.075,2.22,"463735",.16,.11)
                    face(x,z+.015,1.29,.085,zinc,.14,.085)
                    face(x,z+2.15,1.42,.08,iron,.14,.09)
            # The rear fenestration is an estimate above the service roofs.
            if row>=2:
                for dx in (-.92,.92):
                    x=mid+dx
                    box(x,back-.04,z,1.46,.12,2.2,iron)
                    box(x,back-.11,z+.1,1.25,.08,2,room_window("525c60",x,back,z))
                    if m.detail:
                        box(x,back-.17,z+1.13,1.36,.08,.09,zinc)
                        box(x,back-.09,z-.12,1.66,.24,.12,stone)

    # Banded base interrupted by two dark doors. Canopy ends at the lot line.
    for z in (.87,1.68,2.49,3.3):
        for l,r in [(-6.12,-4.86),(-3.14,3.02),(5.57,6.12)]:
            face((l+r)/2,z,r-l,.19,stone)
    for x,width in [(-4,1.72),(4.295,2.55)]:
        face(x,0,width,3.22,iron,.14,.16)
        face(x,.07,width-.24,2.86,"211f22",.18,.08)
        if m.detail:
            face(x,0,.048,2.96,"443c39",.22,.07)
            for dx in (-.13,.13):
                face(x+dx,.93,.045,.46,metal("c09564"),.27,.1)
    box(-3.63,16.22,3.12,4.96,2.58,.16,canvas)
    m.quad((-6.11,17.51,3.28),(-1.15,17.51,3.28),(-1.15,14.93,3.78),(-6.11,14.93,3.78),canvas)
    for x in (-6.11,-1.15):
        m.tri((x,14.93,3.28),(x,17.51,3.28),(x,14.93,3.78),canvas)
    # Barrel awning over the eastern load-in.
    arc=[(4.295+1.42*cos(i*pi/12),3.18+.67*sin(i*pi/12)) for i in range(13)]
    for (x,z),(u,v) in zip(arc,arc[1:]):
        m.quad((x,14.94,z),(x,17.68,z),(u,17.68,v),(u,14.94,v),canvas)
        m.tri((x,17.68,z),(4.295,17.68,3.13),(u,17.68,v),canvas)
    box(4.295,16.31,3.05,2.84,2.74,.13,iron)
    if m.detail:
        for x in (2.93,5.66,-5.96,-1.3):
            m.beam((x,15,4.04),(x,17.42,3.16),.026,zinc)
