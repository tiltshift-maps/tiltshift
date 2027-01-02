"""The west range of Chelsea Square, in a frame aligned to West 21st."""
from art import brick, ashlar, metal, room_window, glass
from math import cos, sin, pi

PLACE = dict(name="The High Line Hotel and Hoffman Hall",
             at=[-74.00482664, 40.74599697], angle=-29.05, group="building",
             view=[-5,-4,10,18.59,55,88], detail=52, replace=[[0,0,1,1]])

# Clockwise from the inside corner. Keep the surveyed curved stair projection.
P = [(-1.352,7.881),(-1.354,2.072),(-1.355,.82),(-1.006,.721),
     (-.682,.559),(-.393,.34),(-.151,.07),(.037,-.239),(.165,-.579),
     (.226,-.936),(.221,-1.298),(.147,-1.653),(.009,-1.988),
     (-.189,-2.292),(-.44,-2.553),(-.735,-2.764),(-1.064,-2.915),
     (-1.416,-3.003),(-1.454,-25.699),(1.242,-26.058),(2.679,-27.28),
     (2.744,-36.21),(-18.748,-36.51),(-18.784,-27.571),(-17.122,-25.781),
     (-14.645,-25.771),(-14.663,-21.219),(-15.494,-21.222),
     (-15.405,-12.062),(-14.784,-12.057),(-14.716,-3.222),
     (-19.969,-3.271),(-21.282,-1.851),(-21.3,.091),(-20.011,1.317),
     (-19.079,1.326),(-19.096,3.183),(-19.094,7.898),(-25.105,7.9),
     (-25.101,19.805),(-3.63,19.8),(17.274,19.795),(41.483,19.789),
     (41.552,7.87),(17.887,7.876),(14.8,7.877),(5.936,7.879)]
red = brick("a45543")
stone = ashlar("987163")
trim = "c1967b"
iron = metal("384449")
slate = "59616a"
lead = "777e81"
shadow = "512f2a"
E = 15.2


def build(m):
    m.prism(P[::-1],0,1.15,stone,cap=False)
    m.prism(P[::-1],1.15,E,red,cap="47464a")
    def wall(i,j):
        return m.wall(P[i],P[j])

    def bay(w,s,z,n=2,h=2.18,width=None):
        b = width or n*.83
        tint = room_window("385261",*w.pt(s,z))
        w.panel(s,z,b,h,tint,.08)
        if m.detail:
            w.panel(s,z-.11,b+.29,h+.31,shadow,.04)
            w.panel(s,z+h,b+.37,.27,stone,.1)
            w.panel(s,z-.12,b+.28,.13,trim,.11)
            for k in range(1,n):
                w.panel(s+b*(k/n-.5),z,.105,h,iron,.13)
            w.panel(s,z+h*.61,b,.085,iron,.14)

    def pointed(w,s,z,b,h,paint,d):
        spring = z+h-.53*b
        w.panel(s,z,b,spring-z,paint,d)
        for sign in (-1,1):
            side = sign*b
            a,b1,c = (w.pt(s+side*x,spring+abs(side)*y,d)
                      for x,y in [(0,0),(.5,0),(.35,.28)])
            tip = w.pt(s,spring+abs(side)*.53,d)
            if sign==1:
                m.tri(a,b1,c,paint)
                m.tri(a,c,tip,paint)
            else:
                m.tri(a,c,b1,paint)
                m.tri(a,tip,c,paint)

    def portal(w,s,b=2):
        pointed(w,s,0,b+.62,3.98,trim,.11)
        pointed(w,s,0,b+.29,3.73,shadow,.16)
        pointed(w,s,.08,b,3.54,glass("263638"),.21)
        if m.detail:
            w.box(s,.05,.12,.14,2.53,iron,.25)
            w.box(s,2.55,b,.14,.15,iron,.25)
            for k in range(3):
                w.box(s,k*.13,b+1.1-k*.18,.98-.25*k,.13,stone,.5-.125*k)

    def courses(w,hall=False):
        for z in ((1.13,5.63,14.92) if hall else (1.13,11.56,14.92)):
            w.panel(w.length/2,z,w.length,.22,stone,.036)
        if m.detail:
            for z in ((4.91,5.71,15.03) if hall else (4.55,8.04,11.55,15.03)):
                w.box(w.length/2,z,w.length,.19,.14,shadow,.055)
            w.box(w.length/2,15.17,w.length,.34,.15,trim,.07)

    def rooms(w,pattern,entries=()):
        courses(w)
        for i,(s,n) in enumerate(pattern):
            for j in range(4):
                if i in entries and j==0:
                    portal(w,s)
                else:
                    bay(w,s,1.69+3.49*j,n)

    # Intersecting slate roofs. The narrow flat centres take the flues.
    def roof(w,span,run,rise,z=E):
        for side in (0,-span):
            back = -run if side==0 else run-span
            a,b = (0,w.length) if side==0 else (w.length,0)
            m.quad(w.pt(a,z,side),w.pt(b,z,side),w.pt(b,z+rise,back),
                   w.pt(a,z+rise,back),slate)
            for end in (0,w.length):
                tri = [w.pt(end,z,side),w.pt(end,z,back),w.pt(end,z+rise,back)]
                m.tri(*(tri if end==b else tri[::-1]),red)
        if span>2*run:
            m.cap([w.xy(s,d) for s,d in [(0,-run),(w.length,-run),
                   (w.length,run-span),(0,run-span)]],z+rise,lead)
            for end in (0,w.length):
                d,e = (-run,run-span) if end else (run-span,-run)
                m.quad(w.pt(end,z,d),w.pt(end,z,e),w.pt(end,z+rise,e),
                       w.pt(end,z+rise,d),red)

    def gable(w,s,b,rise,dormer=False):
        half = b/2
        z = E+1.62 if dormer else E
        peak = z+rise
        depth = 3.65 if dormer else 5.3
        front = .17
        face = m.wall(w.xy(s-half,front),w.xy(s+half,front))
        if dormer:
            face.panel(half,E,b,1.62,iron,0)
            bay(face,half,E+.11,2,1.33,b-.44)
        m.tri(face.pt(0,z),face.pt(b,z),face.pt(half,peak),iron if dormer else red)
        for sign in (-1,1):
            t = s+half*sign
            a,c = (t,s) if sign<0 else (s,t)
            za,zc = (z,peak) if sign<0 else (peak,z)
            m.quad(w.pt(a,za,.29),w.pt(c,zc,.29),w.pt(c,zc,-depth),
                   w.pt(a,za,-depth),slate)
            if dormer:
                ends = [front,-depth] if sign>0 else [-depth,front]
                m.quad(*(w.pt(t,E,i) for i in ends),*(w.pt(t,z,i) for i in ends[::-1]),iron)
            if m.detail:
                m.beam(w.pt(t,z,.28),w.pt(s,peak,.28),.115,iron if dormer else stone,4)
        if not dormer:
            if b<4:
                bay(face,half,E+.14,2,1.02,1.21)
            else:
                bay(face,half,E+.24,3,1.53,2.33)
                m.tri(w.pt(s+half,E,-depth),w.pt(s-half,E,-depth),
                      w.pt(s,peak,-depth),red)

    south = wall(22,21)
    west = wall(28,27)
    court = wall(18,17)
    rooms(west,[(2.2,1),(5.95,3)])
    rooms(wall(30,29),[(1.52,1),(4.3,3),(7.37,1)])
    rooms(wall(26,25),[(2.25,3)])
    rooms(wall(24,23),[(1.2,1)])
    rooms(wall(23,22),[(1.4,1),(5.65,2)])
    rooms(wall(21,20),[(2,2),(6.6,2)])
    rooms(wall(19,18),[(1.33,2)])
    rooms(court,[(2.1,2),(5.9,3),(9.3,1),(12.7,3),(16.4,2),(20.5,3)],(5,))
    rooms(south,[(2.3,2),(6.55,3),(11.2,2),(15.6,2),(19.52,2)],(2,3))
    # Projecting eastern bay on 20th Street
    for j in range(1,4):
        z=1.69+j*3.49
        south.box(19.48,z-.48,3.12,.76,3.49,stone,.34)
        bay(m.wall(south.xy(18,.73),south.xy(20.96,.73)),1.48,z,3)
    roof(m.wall((-14.72,-3.22),(-14.72,-26.7)),13.29,4.16,3.62)
    roof(south,10.41,3.96,3.56)
    gable(west,4.57,9.12,4.32)
    gable(wall(23,22),4.47,8.91,4.27)
    for w,centres in [(wall(30,29),[1.56,4.4,7.28]),(wall(26,25),[2]),
                      (south,[2.4,6.6,11.2,15.6,19.3]),(court,[2,6,10,14,18,21])]:
        for s in centres:
            gable(w,s,2.12,1.07,True)

    # Lobby and faceted stair tower
    rooms(wall(37,35),[(1.68,2),(4.8,2)],(1,))
    lobby = wall(37,35)
    lobby.box(4.8,4.02,3.33,1.4,.34,stone,.63)
    lobby.box(4.8,4.36,3.52,1.52,.14,iron,.63)
    for post in (3.38,6.22):
        lobby.box(post,.0,.31,.38,4.02,stone,1.03)
    rooms(wall(31,30),[(2.61,3)])
    for i in [32,33,34]:
        rooms(wall(i,i-1),[(wall(i,i-1).length/2,1)])
    rooms(wall(2,0),[(1.74,2),(5,2)])
    turret=P[31:35][::-1]+[(-17.55,-3.26),(-16.24,-1.95),(-16.24,.03),(-17.45,1.32)]
    m.prism(turret,E,15.72,stone)
    for a,b in zip(turret,turret[1:]+turret[:1]):
        m.tri((*a,15.72),(*b,15.72),(-18.8,-1,19.41),slate)
    m.column(-1.72,-1.1,E,1.94,1,stone,16)
    m.column(-1.72,-1.1,16.2,2,2.27,metal("537577"),16,.09)
    for j in range(4):
        m.wall((.24,-1.65),(.24,-.55)).panel(.55,1.62+3.49*j,.62,1.94,glass("384950"))

    # Refectory, lofty transomed windows above the lower arcade
    hall = [P[38],(3.8,7.88),(3.8,19.798),P[39]]
    m.prism(hall,E,16.28,red,cap=False)
    roof(m.wall(*hall[:2]),11.91,5.955,4.99,16.28)
    for w,count in [(m.wall(hall[2],hall[3]),8),(m.wall((-1.35,7.88),(3.8,7.88)),1),
                    (wall(38,37),1)]:
        courses(w,True)
        for i in range(count):
            s=w.length*(i+.5)/count
            bay(w,s,1.68,3,2.66)
            bay(w,s,7.12,3,6.03,2.32)
            if m.detail:
                for z in (8.72,11.98):
                    w.panel(s,z,2.35,.14,stone,.17)
                w.box(s,13.15,2.81,.25,.31,stone,.09)
                w.box(s,6.9,2.76,.29,.21,trim,.1)
    end=wall(39,38)
    courses(end,True)
    for s in [2.48,9.43]:
        bay(end,s,1.69,2,2.83)
        pointed(end,s,7.32,2.1,6.45,stone,.09)
        pointed(end,s,7.48,1.69,5.97,glass("384855"),.14)
        end.panel(s,7.48,.12,5.58,trim,.19)
    end.box(5.95,0,1.29,.51,21.69,red,.19)
    if m.detail:
        for s in (5.57,5.95,6.33):
            end.box(s,7.4,.23,.22,14.29,red,.5)
    end.box(5.95,21.69,1.55,.73,.35,stone,.19)
    for z,r,h,tint,upper in [(20.1,1.34,1.46,slate,.96),(21.56,.94,1.18,iron,.94),
                              (22.74,1.15,1.03,slate,.09)]:
        m.column(-10.68,13.85,z,r,h,tint,8,upper)
    if m.detail:
        for k in range(8):
            m.column(-10.68+.96*cos(k*pi/4),13.85+.96*sin(k*pi/4),21.41,.09,1.61,lead,5)

    # Long range on 21st, attached to the next survey building only at its east end
    back=m.wall((3.8,7.88),(41.483,7.88))
    north=m.wall((41.483,19.789),(3.8,19.798))
    roof(back,11.91,3.73,3.46)
    for w in (back,north):
        rooms(w,[(1.89+3.76*i,3 if i%3!=1 else 2) for i in range(10)],(1,))
        for s in (5.65,16.93,28.21,35.73):
            gable(w,s,3.52,2.74)
    # Roof service pads and grouped masonry flues
    for x,y,z,angle in [(-8,-8,18.82,0),(-8,-21,18.82,0),(-12,-31,18.76,0),
                        (-3,-31,18.76,0),(10,13.8,18.66,pi/2),(23,13.8,18.66,pi/2),
                        (34,13.8,18.66,pi/2)]:
        m.box(x,y,z,2.14,.92,2.37,red,angle,bottom=False)
        m.box(x,y,z+2.37,2.41,1.13,.29,stone,angle)
        if m.detail:
            for t in (-.78,-.26,.26,.78):
                m.box(x+t*cos(angle),y+t*sin(angle),z+2.66,.39,.63,.31,shadow,angle)
    for x,y,z in [(-11,3,E),(-6,5,E),(-9,1,E),(-8,-14,18.82),(16,14,18.66),(29,14,18.66)]:
        m.box(x,y,z,1.86,2.46,.84,lead,bottom=False)
        if m.detail:
            for dy in (-.57,.57):
                m.column(x,y+dy,z+.84,.43,.1,iron,8)

    oriel = [(-23.9,7.9),(-23.24,6.96),(-20.96,6.96),(-20.3,7.9)]
    m.prism(oriel,5.43,6.53,stone)
    m.prism(oriel,6.53,13.46,trim)
    m.prism(oriel,13.46,13.94,stone)
    for w in m.walls(oriel)[:3]:
        n=4 if w.length>2 else 1
        for i in range(n):
            s=w.length*(i+.5)/n
            pointed(w,s,6.71,w.length/n-.11,6.45,glass("506373"),.06)
            w.box(s,13.94,.32,.3,.4,stone)
        if m.detail:
            for z in (8.21,10.82,12.15):
                w.panel(w.length/2,z,w.length,.12,stone,.13)
