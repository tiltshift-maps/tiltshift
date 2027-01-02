"""Gramercy Square Apartments. X follows East 19th, Y runs up Irving."""
from math import cos, sin, pi, ceil, dist
from art import brick, glass, metal, room_window

PLACE = dict(name="81 Irving Place", at=[-73.98670925, 40.73730034],
             angle=-29.29, group="building", replace=[[0, 0, 2, 2]],
             view=[0, -2, 26, 19.0, 48, -9])

wall = brick("93604c")
rust = brick("784639")
stone = "efd6aa"
shade = "bc946b"
steel = "353437"
tile = "ba8269"
roof = "c5beb0"
W, E, S, N = -14.665, 14.015, -7.425, 7.705


def build(m):
    # Leave relief for the rear windows of the three compiled neighbors.
    east = [(E, N), (7.04, N), (7.04, 6.95), (6.5, 6.95),
            (6.5, 6.78), (3.13, 6.78), (3.13, 6.95), (2.64, 6.95)]
    low = [(2.64, 6.93), (2.22, 6.93), (2.22, 6.75), (-7.03, 6.75),
           (-7.03, 6.95), (-8.02, 6.95), (-8.02, 7.7), (-8.93, 7.7),
           (-8.93, 7.58), (-11.31, 7.58), (-11.31, 7.7)]
    notch = [(-11.85, N), (-11.85, 3.94), (W, 3.94)]
    base = [(W, S), (E, S)] + east
    m.prism(base + low + notch, 0, 9.8, wall, cap=False)
    m.prism(base + [(2.64, N)] + notch, 9.8, 36, wall, tile, bottom=True)
    m.box((W+E)/2, (S+3.94)/2, 36, E-W, 3.94-S, .2, rust, top=tile, bottom=False)

    # Alternating shallow projecting bays interrupt the two corner terraces.
    upper = [(W,-5.5), (-9.82,-5.5), (-9.82,-6.23), (-8.59,-6.23),
             (-8.59,-5.5), (-6.36,-5.5), (-6.36,S), (5.55,S),
             (5.55,-5.39), (7.44,-5.39), (7.44,-6.1), (8.94,-6.1),
             (8.94,-5.45), (12.16,-5.45), (12.16,-.64)]
    back = [(W,3.94)]
    m.prism(upper + [(E,-.64),(E,3.94)] + back, 36.2, 41.7, wall, tile)
    side = [(13.28,-.64),(13.28,3.94)]
    m.prism(upper + side + back, 41.7, 42, wall, tile)
    next_floor = [(W,-4.43),(-6.36,-4.43),(-6.36,-6.42),(5.55,-6.42),
                  (5.55,-4.65),(11.24,-4.65),(11.24,-.64)] + side + back
    m.prism(upper[:8] + next_floor[4:], 42, 42.1, wall, tile)
    m.prism(next_floor, 42.1, 45.2, wall, tile)
    pent = [(-11.14,-2.98),(-4.67,-2.98),(-4.67,-4.73),(3.73,-4.73),
            (3.73,-2.79),(9.6,-2.79),(9.6,2.68),(6.42,2.68),
            (6.42,3.94),(-7.14,3.94),(-7.14,2.72),(-11.14,2.72)]
    m.prism(pent, 45.2, 48.1, wall, roof)
    m.box(-.4,1.11,48.1,5.88,5.66,9.98,rust,bottom=False)
    m.box(-.4,1.11,58.08,6.1,5.88,.32,shade,top=roof)
    for x in (-3.18,2.38):
        m.box(x,-1.78,48.1,.32,.18,9.98,wall)
    for x in (-1.9,-.4,1.1):
        m.box(x,-1.76,55.6,.69,.1,1.15,steel)
        if m.detail:
            for j in range(4):
                m.box(x,-1.84,55.75+j*.24,.76,.09,.06,shade)
    for x,y in [(-10,2),(7.5,2),(8.7,2),(-4.9,3)]:
        m.box(x,y,48.1,.85,.84,.73,metal("797775"),top="ded8c6")

    def rail(a,b,z):
        n = ceil(dist(a,b)/(1 if m.detail else 2))
        for j in range(n+1):
            x,y = [u+(v-u)*j/n for u,v in zip(a,b)]
            m.wire((x,y,z-.04),(x,y,z+.91),.038,steel)
        for h in ([.38,.91] if m.detail else [.91]):
            m.wire((*a,z+h),(*b,z+h),.045,steel)

    for path,z in [([(W,-5.5),(W,S),(-6.36,S)],36.2),
                   ([(5.55,S),(E,S),(E,-.64)],36.2),
                   ([(E,3.94),(E,N),(7.04,N)],36),
                   ([(-6.36,S),(5.55,S)],42.1),
                   ([(8.94,-5.45),(12.16,-5.45),(12.16,-.64)],42),
                   (next_floor[:9],45.2), (pent[:8],48.1)]:
        for a,b in zip(path,path[1:]):
            rail(a,b,z)

    # Facade coordinates increase to the viewer's right. Positive depth is out.
    def face(side, line, bays, floors, special=()):
        def p(u,z,d):
            return ((u,line-d,z),(line+d,u,z),(-u,line+d,z),(line-d,-u,z))[side]

        def panel(x,z,w,h,d,color):
            m.quad(p(x-w/2,z,d),p(x+w/2,z,d),p(x+w/2,z+h,d),p(x-w/2,z+h,d),color)

        def block(x,z,w,h,d,color,offset=0):
            a,b,_ = p(x,z,d/2+offset)
            m.box(a,b,z,w,d,h,color,angle=side*pi/2)

        def arcade(x,z,w,count):
            radius = w/(2*count)
            for j in range(count):
                center=x-w/2+radius*(2*j+1)
                for k in range(6):
                    def arc(i,r):
                        return p(center+r*cos(i*pi/6),z+r*sin(i*pi/6),.195)
                    m.quad(arc(k,radius-.13),arc(k,radius),arc(k+1,radius),
                           arc(k+1,radius-.13),stone if k%3 else shade)
                panel(center-radius,z-.14,.15,.17,.205,stone)
            panel(x+w/2,z-.14,.15,.17,.205,stone)

        def balcony(x,z,w):
            # Faceted parapet on a solid slab with three corbels.
            r=w/2+.15
            edge=[(-r,.25),(-r*.4,.89),(r*.4,.89),(r,.25)]
            def ring(points):
                return [p(x+u,z,d)[:2] for u,d in points]
            m.prism(ring([(-r,0)]+edge+[(r,0)]),z-.18,z,shade,bottom=True)
            m.prism(ring([(-r,0)]+edge+[(r,0),(r-.15,0),(r-.15,.19),
                          (.38*r,.72),(-.38*r,.72),(.15-r,.19),(.15-r,0)]),
                    z,z+.69,stone)
            if m.detail:
                for u in (-.72*r,0,.72*r):
                    block(x+u,z-.58,.19,.4,.43,shade)
                for u,d in edge:
                    block(x+u,z,.12,.79,.14,stone,d-.09)
                panel(x,z+.14,.46,.41,.91,shade)

        if m.detail and side in (0,1) and min(floors)>=12:
            for x,w in bays:
                block(x,10.02+(max(floors)-3)*2.96+1.94,w+.19,.13,.18,shade)
        if special and 0 in floors:
            start,end = (W,E) if side==0 else (S,N)
            mid=(start+end)/2
            block(mid,9.49,end-start,.23,.32,stone)
            block(mid,9.14,end-start,.12,.19,rust)
            block(mid,0,end-start,.38,.13,shade)
            if m.detail:
                for j in range(int((end-start)/.62)):
                    block(start+.32+.62*j,9.27,.16,.22,.235,shade)
                for i in special:
                    x,w=bays[i]
                    for s in (-1,1):
                        block(x+s*(w/2+.23),9.72,.15,26.48,.115,rust)

        for f in floors:
            for i,(x,w) in enumerate(bays):
                featured=i in special
                z = [0.61,3.83,7.03][f] if f<3 else 10.02+(f-3)*2.96
                h = 2.02 if f<3 else 1.77
                if side==1 and f==0 and i==len(bays)-1:
                    block(x,.38,2.62,2.68,.17,shade)
                    panel(x,.4,2.18,2.39,.19,glass("302820"))
                    block(x,.39,.09,2.4,.26,stone)
                    continue
                ornate = bool(special) and w>1.6 and (f==0 or (f==1 and featured)
                         or (featured and f in (4,11,13)))
                pane=room_window("51616a" if (i+f)%3 else "46515d",*p(x,z,0))
                if m.detail:
                    panel(x,z-.07,w+.16,h+.15,.035,"422f2a")
                panel(x,z,w,h,.07,pane)
                if m.detail and not special:
                    panel(x,z+h*.61,w,.06,.105,steel)
                    if w>1.35:
                        for sign in (-1,1):
                            panel(x+sign*w*.17,z,.051,h,.125,steel)
                    panel(x,z-.08,w+.15,.08,.14,shade)
                if m.detail and special:
                    for j in range(1,5 if w>1.6 else 2):
                        u=x+w*(j/(5 if w>1.6 else 2)-.5)
                        panel(u,z,.047,h,.105,steel)
                    for dz in (.43,h-.43):
                        panel(x,z+dz,w,.051,.125,steel)
                    panel(x,z-.085,w+.17,.085,.14,shade if ornate else "624436")
                    if featured and f in (1,5,10):
                        for j in (-1,0,1):
                            panel(x+j*.61,z-.77,.29,.42,.12,shade)
                    if not featured and w>2 and (f*7+i*3+side)%5==1:
                        block(x+w*.29,z,.63,.43,.5,"bcb8a8")
                        panel(x+w*.29,z+.06,.51,.31,.52,steel)
                if ornate:
                    if m.detail:
                        arcade(x,z+h+.09,w+.25,3)
                    if f<2 or f==13:
                        for j in (-1,1):
                            block(x+j*w/6,z,.13,h+.09,.17,stone)
                if f>=12:
                    landings = (13,) if i!=1 else ()
                elif featured and (i==special[0] or (side==0 and i==special[-1])):
                    landings = (4,10)
                else:
                    landings = (7,)
                if featured and f in landings:
                    balcony(x,z-.1,w)
                if m.detail and special and f==2 and w>2 and not featured:
                    arcade(x,z+h+.05,w+.2,4)

    south=[(-12.85,2.45),(-9.53,2.44),(-7.13,.97),(-4.4,2.58),
           (-.4,2.55),(3.58,2.58),(6.25,.97),(8.59,2.42),(12.03,2.5)]
    irving=[(-5.37,2.38),(-2.43,.79),(-.95,1.11),(1.47,2.19),(5.35,2.39)]
    face(0,S,south,range(12),(0,4,8))
    face(1,E,irving,range(12),(0,3))
    face(0,S,south[3:6],range(12,14),(1,0,2))
    face(0,-5.5,[(-12.85,2.21),(-7.37,1)],range(12,14))
    face(0,-6.23,[(-9.2,.84)],range(12,14))
    face(0,-6.1,[(8.19,1.12)],range(12,14))
    face(0,-5.45,[(10.56,2.11)],range(12,14))
    face(1,E,[(1.58,2.36)],range(12,14))
    face(1,12.16,[(-3,2.3)],range(12,14))
    face(3,W,[(-2.1,1.4),(.57,1.82),(3.34,1.41)],range(14))
    face(2,N,[(-12.24,1.72),(-9.13,1.45),(10.23,1.47)],range(4,12))
    face(2,N,[(-1.16,1.59),(2.02,1.52),(5.47,1.83)],range(4,12))
    face(2,3.94,[(x,1.61) for x in (-11,-8,-5,4,7,10,12.3)],range(12,15))
    face(0,-6.42,south[3:6],[14])
    face(0,-4.43,[(-12,2),(-8.6,2)],[14])
    face(0,-4.65,[(7.21,2),(10,1.4)],[14])
    face(1,13.28,[(1.38,2)],[14])
    for line,xs in [(-4.73,[-3.2,-.51,2.18]),(-2.98,[-9.45,-6.58]),(-2.79,[5.27,8.06])]:
        face(0,line,[(x,1.84) for x in xs],[15])
    face(1,9.6,[(0,2.4)],[15])
    face(3,-11.14,[(0,2.4)],[15])

    # Vaulted entrance awning over the northmost Irving Place bay.
    for j in range(8):
        def end(k):
            return (5.35+1.46*cos(k*pi/8),2.92+.41*sin(k*pi/8))
        y,z=end(j)
        v,h=end(j+1)
        m.quad((E,y,z),(E+3.3,y,z),(E+3.3,v,h),(E,v,h),"23342e")
        m.quad((E+3.3,y,2.71),(E+3.3,y,z),(E+3.3,v,h),(E+3.3,v,2.71),"263831")
    for y in (3.89,6.81):
        m.box(E+1.65,y,2.71,3.3,.07,.21,"263831")
        m.column(E+3.12,y,0,.054,2.74,steel,6)
    m.light(E+.8,5.35,2.45,3.6)
