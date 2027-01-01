"""West 23rd Street loft. Local north points toward the back of the lot."""
from art import brick, glass, metal, room_window

PLACE = dict(name="521 West 23rd Street", group="building",
             at=[-74.00486183, 40.74830158], angle=-28.92,
             view=[0, -6, 21, 19.04, 41, 40], replace=[[0, 0, 3, 3]])

# NYC footprint split at the rear roof break.
A, B = (-7.400, -14.876), (7.404, -14.872)
C, D = (7.400, 12.06), (-7.403, 12.06)
front = [A, B, (7.401, 10.180), C, D, (-7.401, -6.603)]
back = [D, C, (7.400, 14.330), (7.400, 14.876), (-.239, 14.874),
        (-.983, 14.874), (-7.404, 14.872)]
stone, pale, shadow = 'c6af8d', 'eddbb6', '796452'
iron, zinc = metal('383937'), metal('959a97')
roof = '494649'


def build(m):
    m.prism(front, 0, 41.76, brick('97664e'), cap=roof)
    m.prism(back, 0, 7.3, brick('936349'), cap='797574')
    w = m.wall(A, B)
    w.panel(7.4, 0, 14.8, 8.49, 'd5c5ac', .05)
    w.panel(7.4, 8.49, 14.8, 33.27, brick('b67954'), .05)
    # Gallery glazing, double-height surround and separate lobby door.
    for s, width in [(2.05, 2.34), (5.42, 2.93), (9.38, 2.93), (12.75, 2.34)]:
        for z, h in [(.13, 3.98), (5.14, 2.2)]:
            w.panel(s, z, width+.18, h+.17, iron, .085)
            w.panel(s, z+.07, width, h, glass('39484b' if z < 1 else '536063'), .13)
        if m.detail:
            w.panel(s, 2.91, width, .13, iron, .17)
            w.panel(s, 4.57, width+.2, .36, 'af9e87', .12)
            if s in (9.38, 12.75):
                for delta in (-.85, 0, .85):
                    w.panel(s+delta, .13, .095, 3.98, iron, .18)
                for delta in (-.12, .12):
                    w.box(s+delta, 1, .04, .07, .69, pale, .22)
    for s in (.36, 3.56, 7.4, 11.24, 14.44):
        w.box(s, 0, .59, .17, 7.6, 'dfcfb6', .13)
    for z, h, dep, paint in [(7.55,.15,.32,shadow), (7.7,.65,.25,stone),
                             (8.35,.24,.42,pale), (16.3,.13,.32,shadow),
                             (16.43,.21,.43,pale), (32.32,.15,.35,shadow),
                             (32.47,.25,.46,pale), (40.14,.22,.33,pale),
                             (40.36,1.4,.28,stone)]:
        w.box(7.4,z,14.8,dep,h,paint,dep/2)
    # Paired end lights and a four-light centre sharing one projecting sill.
    for i in range(8):
        z = 8.85 + i*3.99
        for s, width in [(2.05,2.14), (4.94,1.08), (6.58,1.08),
                         (8.22,1.08), (9.86,1.08), (12.75,2.14)]:
            paint = room_window('61747a', *w.pt(s,z))
            w.panel(s,z,width+.17,2.71,iron,.10)
            w.panel(s,z+.09,width,2.51,paint,.15)
            if width > 2:
                w.panel(s,z+.06,.095,2.59,'dbceba',.19)
            if m.detail:
                w.panel(s,z+2.56,width+.14,.11,shadow,.2)
                if i in (0,3,4,5,7):
                    w.panel(s,z+1.34,width,.067,'ded3bf',.2)
                for dx in (-width/2,width/2):
                    w.panel(s+dx,z+.06,.062,2.56,'c9bba8',.195)
        if i not in (0,2,6):
            for s,width in [(2.05,2.34),(7.4,6.25),(12.75,2.34)]:
                w.box(s,z-.1,width,.29,.15,stone,.19)
    if m.detail:
        for z, centers in [(8.03,[.6+1.7*k for k in range(9)]),
                           (9,[.55,3.8,11,14.25]),(12,[.55,3.8,11,14.25]),
                           (36,[.55,3.8,11,14.25]),(39.8,[.55,3.8,11,14.25])]:
            for s in centers:
                w.box(s,z-.27,.54,.12,.54,pale,.29)
                w.panel(s,z-.18,.36,.36,shadow,.37)
                w.panel(s,z-.12,.24,.24,stone,.405)
        for s in (.52,14.28):
            for z in (16.48,32.5):
                w.box(s,z-.75,.39,.32,.77,stone,.29)
                w.box(s,z-.3,.65,.45,.4,pale,.32)
    # Dentils follow the central rise of the crown.
    for out in (-.1,.29):
        m.tri(w.pt(4.65,41.74,out), w.pt(10.15,41.74,out), w.pt(7.4,42.84,out), stone)
    for s in (4.65,10.15):
        m.quad(w.pt(s,41.74,-.1),w.pt(s,41.74,.29),
               w.pt(7.4,42.84,.29),w.pt(7.4,42.84,-.1),stone)
    for a,b,h,k in [(0,4.65,41.76,41.76),(4.65,7.4,41.76,42.86),
                    (7.4,10.15,42.86,41.76),(10.15,14.8,41.76,41.76)]:
        for dz,depth,color in [(-.28,.43,shadow),(0,.54,pale)]:
            m.beam(w.pt(a,h+dz,depth),w.pt(b,k+dz,depth),.17,color,4)
        if m.detail:
            n=round((b-a)/.36)
            for j in range(n):
                t=(j+.5)/n
                w.box(a+(b-a)*t,h+(k-h)*t-.61,.18,.34,.29,stone,.39)
    rear = m.wall(C,D)
    for i in range(8):
        z = 8.88+i*3.99
        for s in (1.08,2.48,4.86,6.26,8.54,9.94,12.32,13.72):
            rear.panel(s,z,1.06,2.61,'503e35')
            rear.panel(s,z+.09,.9,2.4,room_window('596b73',*rear.pt(s,z)),.085)
            if m.detail:
                rear.panel(s,z+1.33,.92,.07,stone,.12)
                rear.panel(s,z+2.56,1.16,.15,stone,.12)
    if m.detail:
        rear.box(2.98,7.31,.17,.16,34.6,iron,.18)
    side = m.wall(B,C)
    for i in range(8):
        z = 8.88+i*3.99
        side.panel(23.7,z,1.17,2.16,room_window('49575d',*side.pt(23.7,z)))
    rooftop(m)


def rooftop(m):
    for x in (-7.29,7.29):
        m.box(x,-1.4,41.76,.22,26.9,.46,'87604e')
    m.box(0,11.94,41.76,14.35,.23,.46,'87604e')
    m.prism([(4.08,-8.51),(7.4,-8.51),(7.4,-.42),(4.78,-.42),
             (4.78,-4.5),(4.08,-4.5)],41.76,44.6,brick('7c5142'),cap='605857')
    # Shallow ridge lights.
    for y in (-8.6,-3.7,1.2):
        m.box(-.6,y,41.76,4.84,2.37,.34,zinc)
        for sign in (-1,1):
            def point(x,t):
                return (x,y+t*sign,42.62-.49*t)
            m.quad(point(-2.9,1.1),point(1.7,1.1),point(1.7,0),point(-2.9,0),glass('99b8bc'))
            if m.detail:
                for j in range(7):
                    x=-2.9+j*4.6/6
                    m.beam(point(x,0),point(x,1.1),.048,zinc,4)
        for x in (-2.9,1.7):
            m.tri((x,y-1.1,42.08),(x,y+1.1,42.08),(x,y,42.62),zinc)
    for j in range(9):
        y=-6.9+j*1.83
        m.box(-5.91,y,41.76,1.52,1.32,1.03,zinc,top='c5c1b3')
        if m.detail:
            m.column(-5.91,y,42.79,.45,.085,iron,8)
    m.box(-5.8,-10.24,41.76,2.08,3.5,1.36,'bdb8ad')
    for x,paint,cap in [(-1.12,'534e4b',iron),(3.47,'9b6b47','bf8353')]:
        m.column(x,8.56,41.76,1.47,1.02,iron)
        m.column(x,8.56,42.78,1.78,3.38,paint)
        m.column(x,8.56,46.16,1.94,.98,cap,12,0)
        if m.detail:
            for z in (42.91,43.65,44.64,45.85):
                m.column(x,8.56,z,1.82,.07,iron,12,cap=False)
