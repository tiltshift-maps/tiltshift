"""Brooklyn Edison Building. Local long axis runs up Pearl Street."""
from art import glass, metal, room_window

PLACE = dict(name="Brooklyn Edison Building", at=[-73.98842797, 40.69273544],
             group="building", angle=-2.39, detail=76, view=[0, -4, 29, 18.35, 55, 48],
             replace=[[0, 0, 4, 4]],
             buildingCut=[[(-15.8, 38.08), (15.12, 37.77),
                           (15.12, 39.106), (-15.8, 39.496)]])

stone, cream, ivory = "cab9a2", "e3d9c5", "f1e6d0"
shadow, iron, copper = "95826e", "393838", metal("56817b")
tiles = "746e65"


def build(m):
    # Six corners after dissolving collinear survey points. The north
    # boundary is slightly out of square and is shared with 339.
    south = -40.737
    base = [(-13.682, south), (15.117, -40.739), (15.125, 39.106),
            (-15.941, 39.499), (-15.945, -9.306), (-13.68, -9.306)]

    def north(x):
        return (x, 39.2973 - .012645*x)

    def tier(s, east, join, extension, west, wing, court):
        return [(wing, s), (east, s), (east, join), (extension, join),
                north(extension), north(west), (west, -9.306), (wing, -9.306),
                (wing, court[1]), (-7.6, court[1]), (-7.6, court[0]), (wing, court[0])]

    low = tier(south, 13.51, 11.4, 13.86, -15.943, -13.68, (-20.9, -9.4))
    mid = tier(south, 13.51, 11.4, 12.06, -15.943, -13.68, (-20.9, -9.4))
    attic = tier(-39.75, 12.65, 9.8, 10.76, -15.943, -13.68, (-20.9, -9.4))
    crown = [(-11.7,-38.21), (10.83,-38.21), (10.83,8.22), (8.91,8.22),
             (8.91,37.35), (3.69,37.35), north(3.69), north(-7.86),
             (-7.86,36.91), (-12.93,36.91), (-12.93,6.46), (-11.7,6.46),
             (-11.7,-10.15), (-7.6,-10.15), (-7.6,-19.95), (-11.7,-19.95)]
    m.prism(base, 0, 9, stone, tiles)
    m.prism(low[:8], 9, 12.1, "d7c8b3", tiles)
    m.prism(low, 12.1, 28.4, cream, tiles)
    m.prism(mid, 28.4, 37.4, cream, tiles)
    m.prism(attic, 37.4, 41.7, stone, tiles)
    m.prism(crown, 41.7, 54.3, cream, False)
    m.box(-12.68, -2.85, 41.7, 1.96, 13.7, 7.9, cream, top=tiles)
    ledge = m.wall((-13.66,4),(-13.66,-9.7))
    for z in (42.28,46.03):
        row_height = 2.46
        ledge.row(4,z,row_height,1.62,lambda i: room_window("53616a",*ledge.pt((i+.5)*13.7/4,z)))

    def band(w, z, depth=.4, height=.3, color=ivory):
        w.box(w.length/2, z, w.length, depth, height, color)

    def course(ring, z, depth, h, color, skip):
        for i, w in enumerate(m.walls(ring)):
            if i not in skip and w.length > (.5 if m.detail else 7):
                band(w, z, depth, h, color)

    for ring,z,d,h,c,skip in [
        (base,8.55,.66,.45,cream,[2]), (mid,36.86,.89,.54,ivory,[4]),
        (attic,41.27,.82,.43,ivory,[4]), (crown,53.82,.96,.48,ivory,[6])]:
        course(ring,z,d,h,c,skip)
        if m.detail:
            course(ring,z-.21,d*.64,.21,shadow,skip)
            course(ring,z-.43,d*.52,.22,cream,skip)
    if m.detail:
        for z,r in [(12.1,low),(32.7,mid),(49.45,crown)]:
            course(r,z,.36,.19,stone,[6 if r is crown else 4])

    def row(w, n, z, width=1.53, h=2.46, margin=.48, blind=False):
        for i in range(n):
            s = margin+(i+.5)*(w.length-2*margin)/n
            pane = room_window("53616a", *w.pt(s,z)) if not blind else "b4a795"
            if m.detail:
                w.panel(s,z-.09,width+.25,h+.22,iron if not blind else shadow,.05)
                w.panel(s,z+h*.48,width,.125,iron,.15)
                w.panel(s,z-.19,width+.42,.17,stone,.14)
                if z>37:
                    w.panel(s,z,.095,h,iron,.16)
            w.panel(s,z,width,h,pane,.1)

    def arcade(w,n,z,h,door=-1):
        pitch = w.length/n
        for i in range(n):
            s = (i+.5)*pitch
            width = pitch*.69
            main = i==door
            pane = glass("283440") if main else room_window("34414a", *w.pt(s,z))
            if m.detail:
                w.arch(s,z,width+.68,h+.39,shadow,.07)
                w.arch(s,z,width+.49,h+.27,ivory,.12)
                w.box(s,z+h+.1,.46,.45,.46,cream)
                for sign in (-1,1):
                    w.box(s+sign*(width/2+.18),z+h-width/2-.13,.53,.44,.27,cream)
                    w.panel(s+sign*width*.24,z,width*.028,h-width*.09,iron,.29)
                w.panel(s,z,.14,h,iron,.29)
                w.panel(s,z+h-width/2-.3,width,.3,iron,.3)
                w.panel(s,z+h*.47,width,.19,iron,.3)
                if main:
                    w.arch(s,z,width-.55,h-.32,iron,.32)
                    w.panel(s,z,2.65,3.25,glass("27323a"),.4)
                    w.panel(s,z,.12,3.25,stone,.47)
                    w.box(s,3.5,3.8,1.8,.19,iron,.68)
            w.arch(s,z,width,h,pane,.2,10 if m.detail else 5)

    # Pearl, Willoughby and the converted shopfronts along Adams.
    S,E,_,W,_,SW = m.walls(base)
    arcade(E,12,.18,7.45,6)
    arcade(S,4,.18,7.45)
    arcade(m.wall((-13.68,-20.9),base[0]),3,.18,7.45)
    for w,n in [(W,8),(m.wall(base[-1],(-13.68,-20.9)),2)]:
        for i in range(n):
            s = (i+.5)*w.length/n
            w.panel(s,.2,4.8,6.6,room_window("364851",*w.pt(s,.2)),.09)
            if m.detail:
                w.box(s,5.25,5.15,1.12,.58,copper,.42)
                w.panel(s,3.4,4.8,.39,iron,.19)
                for a in (-1.2,0,1.2):
                    w.panel(s+a,.2,.12,6.6,iron,.16)
    if m.detail:
        for w,n in [(S,4),(E,12)]:
            for i in range(1,n):
                s=i*w.length/n
                for a in (-.77,.77):
                    w.box(s+a,.08,.36,.25,7.93,cream)
                    w.box(s+a,5.12,.61,.42,.47,ivory)
        S.box(17.9,3.69,21.2,1.75,.18,metal("596566"),.84)

    for j in range(7):
        z = 9.23 if j==0 else 12.92+(j-1)*4.02
        for i,n in [(0,8),(1,16),(3,8),(5,14),(9,3)]:
            if i == 9 and not j:  # court opens above the third floor
                continue
            row(m.walls(low if j<5 else mid)[i],n,z,h=2.31 if j==0 else 2.44)
        wing = m.walls(mid)[11]
        if j:
            row(wing,2,z,1.18,2.36,2.6)
        else:
            row(wing,6,z,blind=True)
        if j:
            for i in [8,10]:
                row(m.walls(mid)[i],2,z,1.1)
    for i,n in [(0,8),(1,16),(3,8),(5,14),(9,3)]:
        w=m.walls(attic)[i]
        row(w,n,37.9,1.94,2.5)
        if m.detail:
            # Seat each dentil under the lower fillet on the street wall.
            # The attic steps back above this cornice. Leave the court plain.
            if i in (0, 1, 3, 5):
                face = m.walls(mid)[i]
                for k in range(n):
                    face.box((k+.5)*face.length/n,35.93,.72,.42,.50,stone,.13)
            for k in range(1,n):
                w.box(k*w.length/n,37.45,.41,.38,3.5,cream)
            band(w,42.35,.13,.11,copper)
            for k in range(n*2):
                w.panel((k+.5)*w.length/(2*n),41.7,.1,.68,copper,.05)
    porch=m.walls(attic)[11]
    porch.panel(9.9,37.51,8,3.37,shadow)
    for k in range(5):
        porch.box(5.9+k*2,37.46,.46,.51,3.42,ivory)

    # Three monumental south lights flanked by small rectangular openings.
    for i,n in [(0,3),(1,8),(12,2)]:
        w=m.walls(crown)[i]
        margin=3.92 if i!=12 else 0
        arcade(m.wall(w.xy(margin),w.xy(w.length-margin)),n,45.76,6.52)
        row(w,n*2+(2 if margin else 0),42.21,1.5,2.08)
        if margin:
            for s in [2,w.length-2]:
                row(m.wall(w.xy(s-1.6),w.xy(s+1.6)),1,46.01,1.39,3)
                w.panel(s,50.85,1.02,1.1,stone)
    for i,n in [(3,8),(9,8),(11,5),(15,3)]:
        w=m.walls(crown)[i]
        for z in ([50.12] if i==11 else [42.28,46.03,50.12]):
            if i!=15 or z<50:
                row(w,n,z,1.66,2.44)
        if m.detail and i in (3,9):
            for k in range(n):
                w.box((k+.5)*w.length/n,45.66,2.14,.63,.29,copper)
    for z in (42.28,46.03,50.12):
        row(m.walls(crown)[13],1,z,1.57)
    if m.detail:
        for i,w in enumerate(m.walls(crown)):
            if i in (0,1,3,9,11,15):
                count=round(w.length/1.32)
                for j in range(count):
                    w.box((j+.5)*w.length/count,53.02,.42,.71,.62,ivory)

    # Standing seams across the two long slopes. Cut the west slope
    # around the court, with a vertical fascia at each return.
    e, r = 54.3,59.3
    def hip(x,y,size,z,rise):
        half=size/2
        m.prism([(x-half,y-half),(x+half,y-half),(x+half,y+half),(x-half,y+half)],
                z,z+rise,copper,roof=[(x-1.35,y-1.35),(x+1.35,y-1.35),
                                     (x+1.35,y+1.35),(x-1.35,y+1.35)])
    a,b=(-.45,-27,r),(-.45,26,r)
    m.tri((*crown[0],e),(*crown[1],e),a,copper)
    m.quad((*crown[1],e),(*crown[2],e),(-.45,8.22,r),a,copper)
    m.quad((*crown[3],e),(*crown[4],e),b,(-.45,8.22,r),copper)
    m.tri((*crown[4],e),(*crown[9],e),b,copper)
    m.cap([crown[9],*crown[4:9]],e,tiles)
    for x,y0,y1 in [(-11.7,-38.21,-19.95),(-7.6,-19.95,-10.15),
                     (-11.7,-10.15,6.46),(-12.93,6.46,36.91)]:
        m.quad((x,y1,e),(x,y0,e),(-.45,max(y0,-27),r),(-.45,min(y1,26),r),copper)
    for i in [2,10,12,14]:
        m.tri((*crown[i],e),(*crown[i+1],e),(-.45,crown[i][1],r),copper)
    m.box(-.45,-.5,r-.09,.35,53,.23,copper)
    if m.detail:
        for j in range(-26,26):
            for x in [10.83 if j<8 else 8.91,
                      -7.6 if -20<=j<-10 else -11.7 if j<6 else -12.93]:
                m.quad((x,j,e+.056),(x,j+.15,e+.056),(-.45,j+.15,r+.056),
                       (-.45,j,r+.056),metal("4f7873"))
    m.box(-.68,8.45,55,12,12,5.2,stone)
    m.box(-.68,8.45,59.84,12.56,12.56,.45,ivory)
    hip(-.68,8.45,12.56,60.29,2.91)
    m.box(-.68,2.35,57,3.31,2.32,5.76,cream)
    m.box(-.68,2.35,62.76,3.65,2.66,.44,stone,top=iron)
    if m.detail:
        stack=m.wall((-2.33,1.19),(.97,1.19))
        for s in [.8,2.5]:
            stack.arch(s,60.22,1.01,2,iron)
        for j in range(4):
            m.box(-14.5,-7+j*2.6,41.71,1.4,1.77,.88,"aaa69a",top=iron)
        for j in range(3):
            m.box(-11,-18.3+j*3.13,12.1,2.21,1.8,1.05,"aaa69a",top=shadow)
