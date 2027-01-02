"""Six loft floors facing East 14th. Local north is out toward the street."""
from math import cos, sin, pi
from art import brick, metal, glass, room_window, window, standing_seam

W, F = 3.706, 24.642
PLACE = dict(name="18 East 14th Street", group="building",
             at=[-73.99286102, 40.73528161], angle=-28.884,
             view=[0, 16, 12, 20.19, 40, -143], frame=320,
             replace=[[0, 0, 2, 2]])


def build(m):
    iron = metal("37353b")
    rim = metal("605856")
    pale = "ecd7b4"
    sand = "c59871"
    red = brick("975f4e")
    tar = "565159"
    zinc = metal("969b97")
    box = m.box

    # Contours registered to the parcel. Step the rear face twice and
    # leave the east light court open above its low roof.
    # Registered east faces of 137 and 120, ordered from back to front.
    # Return to the parcel corner beyond the end of 120's high front bay.
    west = [(-3.1571,-25.3619), (-3.153,-17.8648), (-3.1354,-5.8633),
            (-3.1514,17.3263), (-3.1379,23.9006)]
    turn = west[-1][1]

    def boundary(y):
        if y > turn:
            return -W
        for (a,b),(c,d) in zip(west,west[1:]):
            if b <= y <= d:
                return a + (c-a)*(y-b)/(d-b)
        raise ValueError("Outside west survey")

    def side(b,d):
        points = [(boundary(d),d)]
        if b < turn < d:
            points.append((-W,turn))
        points.extend((x,y) for x,y in reversed(west) if b < y < d)
        return points

    def slab(a,b,c,d,z,h,color=red,cap=tar):
        start, end = (boundary(b),side(b,d)) if a == -W else (a,[(a,d)])
        m.prism([(start,b),(c,b),(c,d)] + end, z,h,color,cap=cap)

    slab(-W, -F, W, -20.6, 0, 7.2)
    slab(-W, -20.6, W, -13.32, 0, 25.9)
    slab(-W, -13.32, -.80, -11.45, 0, 25.9)
    m.prism([(-.8,-13.32),(W,-13.32),(W,-8.14),(1.47,-8.14),
             (1.47,-2.19),(.41,-2.19),(.41,-3.14),*side(-11.45,-3.14),
             (boundary(-11.45),-11.45),(-.8,-11.45)], 0, 29.1, red, cap=tar)
    slab(1.47,-8.14,W,-2.19,0,10.2)
    m.prism([(boundary(-3.14),-3.14),(.41,-3.14),(.41,-2.19),(W,-2.19),
             (W,9.71),(boundary(9.71),9.71)], 0,32.2,red,cap="b49174")
    slab(-W,-3.14,-1.36,4.36,32.2,37.65,brick("825547"))
    slab(-W,-3.14,-1.36,4.36,37.65,37.8,zinc,"656767")
    slab(-W,9.71,W,F,0,25.6,brick("b68362"))
    m.prism([(boundary(9.71),9.71),(W,9.71),(W,20.03),(.24,20.03),
             (.24,21.66),*side(9.71,21.66)],25.6,29,standing_seam("555055"),cap=tar)

    # The street elevation changes from panel cladding to yellow brick
    # to a black arcade. Positive relief is measured from the wall.
    def face(x,z,w,h,t,d=.1,o=0):
        box(x,F+o+d/2,z,w,d,h,t)

    face(0,0,7.4,6.5,"784b3f")
    face(0,3.05,7.4,3.45,"c86839",.20,.1)
    face(0,6.5,7.4,3.6,"e2cfb3")
    face(0,10.1,7.4,12.18,brick("deb487"))
    face(0,22.28,7.4,3.32,iron)
    for s in (-1,1):
        face(3.34*s,0,.69,3.05,brick("81685b"),.15,.1)
        face(s*2.21,.16,1.49,2.79,glass("34434a"),.06,.11)
        face(s*.70,.06,1.31,2.88,window("5e615b") if s==1 else glass("354553"),.06,.11)
        face(s*1.41,0,.10,3.05,iron,.17,.1)
        face(s*2.42,4,1.05,.57,"68392e",.08,.30)
        if m.detail:
            for i in range(4):
                face(s*2.42,4.04+i*.14,1.08,.054,"de8751",.12,.38)
            face(s*.14,1,.045,.57,zinc,.12,.18)
            box(s*1.21,F+1.72,0,.071,.071,2.99,zinc)
    face(0,2.47,6,.09,iron,.08,.17)
    face(0,3,7.38,.17,"91452f",.44)
    face(0,6.41,7.39,.15,pale,.36)
    # Barrel canopy with a closed, unlettered end.
    def arc(x,y,z,r,h,n):
        return [(x+r*cos(i*pi/n),y,z+h*sin(i*pi/n)) for i in range(n+1)]

    n = 10 if m.detail else 6
    edge = arc(0,F+1.82,3,1.32,.81,n)
    for a,b in zip(edge,edge[1:]):
        m.tri((0,F+1.82,3),b,a,"313044")
        m.quad(a,b,(b[0],F+.28,b[2]),(a[0],F+.28,a[2]),"40354b")

    for k,z in enumerate((6.82,10.56,14.57,18.58)):
        h = 2.24 if not k else 2.71
        xs = (-2.36,-.67,.67,2.36) if not k else (-2.17,-.68,.68,2.17)
        face(0,z-.18,6.15,.18,sand,.31)
        face(0,z+h,6.15,.13,pale,.27)
        for i,x in enumerate(xs):
            c = room_window(("516473","728392","546372")[(k+i)%3],x,F,z)
            face(x,z,1.33,h,iron,.07,.1)
            face(x,z+.1,1.15,h-.2,c,.04,.17)
            face(x,z+h*.49,1.2,.077,iron,.07,.2)
        for x in (-1.43,1.43):
            face(x,z,.29,h,iron if k else pale,.18,.10)
            if m.detail and k:
                face(x,z+h-.14,.39,.12,rim,.22,.11)
                face(x,z+.07,.09,h-.31,rim,.05,.28)
        for x in (-.53,2.22):
            face(x,z+h+.38,.92,.38,"493d38",.09,.11)
        if m.detail:
            for i in range(22):
                face((i-10.5)*.27,z-.27,.12,.11,pale,.12,.12)
            if k:
                for s in (-1,1):
                    for i in range(7):
                        face(s*3.31,z-.26+i*.53,.76,.052,sand,.06,.1)
    face(0,10.03,7.4,.26,"b39378",.37)
    face(0,22.04,7.4,.26,pale,.28)

    for i in range(-2,3):
        x = i*1.12
        tint = room_window("738591",x,F,22.35)
        face(x,22.35,.8,1.65,tint,.05,.11)
        face(x,23.2,.86,.08,iron,.09,.16)
        inner = arc(x,F+.16,24,.4,.55,n)
        outer = arc(x,F+.24,24,.54,.69,n)
        for a,b,u,v in zip(inner,inner[1:],outer,outer[1:]):
            m.tri((x,F+.16,24),b,a,tint)
            m.quad(a,b,v,u,rim)
        face(x,24.53,.14,.23,"776b60",.18,.1)
    for i in range(6):
        x = (i-2.5)*1.12
        face(x,22.32,.16,1.63,rim,.14,.1)
        face(x,23.91,.28,.12,iron,.22,.1)
        if m.detail:
            ring = arc(x,F+.29,25.02,.15,.15,6)
            for s in (-1,1):
                for a,b in zip(ring,ring[1:]):
                    m.tri((x,F+.29,25.02),(a[0],a[1],25.02+s*(a[2]-25.02)),
                          (b[0],b[1],25.02+s*(b[2]-25.02)),rim)
    for z,d,h,t in [(24.76,.3,.09,rim),(25.22,.34,.09,rim),
                    (25.31,.43,.19,iron),(25.50,.53,.1,rim)]:
        face(0,z,7.4,h,t,d)
    for s in (-1,1):
        face(s*3.28,22.32,.76,2.91,"433f41",.15,.10)
        face(s*3.28,25.24,.82,.43,iron,.55)
    box(3.52,F-1.43,25.6,.35,2.86,1.09,red,top=pale)
    m.prism([(-3.13,F-2.86),(-2.78,F-2.86),(-2.78,turn+.35),
             (-3.345,turn+.35),(-3.345,F),(-3.695,F),(-3.695,turn),
             (-3.13,turn)],25.6,26.69,red,cap=pale)
    for z in (26.37,26.56):
        box(0,F-.12,z,6.76,.064,.059,iron)
    count = 32 if m.detail else 8
    for i in range(count+1):
        box(6.6*(i/count-.5),F-.12,25.6,.046,.055,.97,iron)

    # Back apartments and recessed windows into the light court.
    for y,levels in [(-20.6,(8,11.6,15.2,18.8,22.4)),(20.03,(26,)),(21.66,(26,))]:
        for z in levels:
            xs = (-2.25,0,2.25) if y<0 else ((1.1,2.73) if y<21 else (-2.68,-.94))
            for x in xs:
                # Keep the original room key when fitting the setback jamb.
                pane = room_window("596976",x,y,z)
                if y == 21.66 and x < -2:
                    x = -2.39
                box(x,y+(.04 if y>0 else -.04),z,1.18,.08,2.14,pane)
                if m.detail:
                    box(x,y,z-.13,1.41,.36,.13,sand)
                    box(x,y,z+.98,1.22,.22,.08,iron)
    for y in (-6.78,-4.04):
        for z in (11.6,15.2,18.8,22.4,26):
            box(1.51,y,z,.08,1.25,2,room_window("526474",1.5,y,z))
    # Start the upper west coping beyond the bulkhead.
    for b,d,z,h in [(4.36,9.71,32.2,.44),(9.71,19.89,29,.44),
                    (-20.6,-11.45,25.9,.37)]:
        slab(-W,b,-2.95,d,z,z+h,red,pale)
    box(3.61,3.76,32.2,.18,11.9,.44,red,top=pale)
    box(3.61,14.8,29,.18,10.18,.44,red,top=pale)
    box(3.61,-16.96,25.9,.18,7.28,.37,red,top=pale)
    for x,y,z,w,d in [(-1.4,16.4,29,1.9,3.5),(.8,16.4,29,1.9,3.5),
                      (1.3,-14.73,25.9,3.54,1.35),(-1.7,-22.5,7.2,2.2,1.2)]:
        box(x,y,z,w,d,.29,zinc,top=glass("a7b8b1"))
        if m.detail:
            for i in (-1,0,1):
                # Keep the original room key when fitting the setback jamb.
                pane = room_window("596976",x,y,z)
                if y == 21.66 and x < -2:
                    x = -2.39
                box(x,y+i*d*.25,z+.29,w,.055,.05,iron)
    for x,y,z in [(-2,11.6,29),(1.4,-10.55,29.1),(0,-17.7,25.9),(-.24,.5,32.2)]:
        box(x,y,z,1.45,1.86,.82,zinc)
        m.column(x,y,z+.82,.54,.12,iron,10)
        if m.detail:
            m.column(x,y,z+.94,.18,.08,zinc,8)
            for i in range(4):
                box(x,y-.95,z+.14+i*.15,1.29,.09,.063,iron)
    if m.detail:
        for i in range(12):
            box(1.16,-2.3+i*.98,32.2,4.75,.05,.05,"97765f")
