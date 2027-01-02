"""50 North 5th. Local x runs from the parking lot to Wythe, y toward N 5th."""
from art import brick, glass, metal, room_window, pavers, leaf

PLACE = dict(name="50 North 5th", group="building", at=[-73.96234864, 40.71840846],
             angle=-39.4, replace=[[0, 0, 3, 3]], view=[0, 0, 10, 18.72, 59, -87])

CLAY = brick("a35d4a")
IRON = metal("373941")
RIM = metal("64646a")
ROOF = "998f84"
DECK = pavers("d6c9b3")
LOUVER = metal("484a50")
X, S, N = 37.567, -30.50, 30.802
A, B, C, D = 4.1, 12.86, 18.70, 21.64


def build(m):
    # Tiny shear of the two avenue-parallel walls in the city projection.
    def west(y):
        return (-X - .00034*(y-.15), y)

    def east(y):
        return (X - .00034*(y-.15), y)

    outline = [west(S), east(S), east(N), west(N)]
    well = [(-10.335,-.861), (-10.264,8.337), (10.407,8.170), (10.336,-1.027)]
    garden = [(-17,-20), (-17,11), (17,11), (17,-20),
              (5,-20), (5,-8), (-5,-8), (-5,-20)]
    m.sides(outline, 0, outline, A, CLAY)
    m.sides(well, 0, well, A, CLAY)
    m.cap(garden[::-1], A, DECK, [well])
    m.sides(outline, A, outline, B, CLAY)
    m.sides(garden, A, garden, B, CLAY)
    m.cap([(-17,S),(17,S),(17,-20),(5,-20),(5,-8),(-5,-8),(-5,-20),(-17,-20)], B, ROOF)
    wings = [west(S),(-17,S),(-17,11),(17,11),(17,S),east(S),east(N),west(N)]
    m.prism(wings, B, C, CLAY, DECK)
    # Set-back seventh floor, with two returns flush on the long sides.
    crown = [(-34,-26),(-17,-26),(-17,11),(17,11),(17,-26),(34,-26),
             (34,-15),east(-15),east(9),(34,9),(34,26),(14,26),(14,N),
             (5,N),(5,19),(-14,19),(-14,26),(-34,26),(-34,9),west(9),
             west(-15),(-34,-15)]
    m.prism(crown, C, D, CLAY, ROOF)

    def cornice(w, z):
        w.box(w.length/2,z-.34,w.length,.36,.34,IRON,.09)
        if m.detail:
            for h in (-.31,-.105):
                w.box(w.length/2,z+h,w.length,.12,.075,RIM,.31)

    def windows(w, count, first, stop, wrap=False, inside=False, narrow=False):
        pitch = w.length/count
        for i in range(count):
            corner = wrap and i in (0,count-1)
            single = narrow and i in (3,count-4)
            if narrow and count == 5:
                at_start = w.a[0] < 0
                corner = i == (0 if at_start else 4)
                single = i == (3 if at_start else 1)
            s = (i+.5)*pitch
            width = pitch*(.63 if inside else .70)
            if single:
                width = 1.2
            if corner:
                width = pitch-.15
                s = width/2 if i == 0 else w.length-width/2
            for floor in range(first,stop):
                z = A + floor*2.92
                tint = ("567082","688394","465e70","516575")[(i*7+floor*3+count)%4]
                pane = room_window(tint,*w.pt(s,z))
                w.panel(s,z+.43,width,2.08,pane,.083)
                if m.detail:
                    # Paired stories share a riveted metal spandrel. The other
                    # lintels retain exposed red brick between openings.
                    w.panel(s,z+.09,width+.05,2.49,IRON,.04)
                    w.panel(s,z+.12,width-.08,.28,LOUVER,.082)
                    if floor in (0,3) and not inside:
                        w.panel(s,z+2.58,width+.05,.43,RIM,.04)
                    w.panel(s,z+.43,.074,2.08,IRON,.122)
                    if not inside:
                        w.panel(s,z+.94,width,.075,IRON,.13)
                        if corner:
                            for side in (-1,1):
                                w.panel(s+side*width/4,z+.43,.07,2.08,IRON,.12)
            if corner and not m.detail and first == 0:
                w.panel(s,A+.1,width,14.2,IRON,.036)

    def base(w,count,face):
        pitch = w.length/count
        for i in range(count):
            s = (i+.5)*pitch
            lobby = face == 'fifth' and i == count//2
            garage = face == 'fourth' and i in (count-4, count-5)
            width = pitch-(.14 if garage else .51)
            w.panel(s,.12,width,3.57,IRON,.05)
            if garage:
                if m.detail:
                    for j in range(7):
                        w.panel(s,.34+.43*j,width,.055,RIM,.1)
                continue
            w.panel(s,.19,width-.16,3.32,glass("465865" if face=='west' else "536877"),.1)
            if m.detail:
                for k in (-1,0,1):
                    w.panel(s+k*width/4,.19,.077,3.32,IRON,.15)
                for h in (1.07,2.78):
                    w.panel(s,h,width,.085,IRON,.16)
            if lobby or (face in ('wythe','fifth') and i in (0,count-1)):
                for sign in (-1,1):
                    door = s+sign*.59
                    w.panel(door,.08,1.16,2.64,IRON,.196)
                    w.panel(door,.21,1.01,2.42,glass("84908d"),.23)
                    if m.detail:
                        w.panel(s+sign*.16,.88,.065,.69,"e4caa1",.27)
            if lobby:
                x,y = w.xy(s,.18)
                m.column(x,y,0,1.27,2.83,glass("76939a"),12)
                m.column(x,y,2.83,1.31,.24,IRON,12)
                for t in (-1,1):
                    w.box(s+t*2.32,0,.31,.44,3.57,IRON,.2)
        if face != 'west':
            for side in (-1,1):
                length = 10 if face != 'wythe' else 14
                mid = length/2 if side < 0 else w.length-length/2
                w.box(mid,3.75,length,1.35,.19,IRON,.65)
                if m.detail:
                    for t in (-3,0,3):
                        m.beam(w.pt(mid+t,3.94,1.24),w.pt(mid+t,4.46),.047,IRON,4)
        if face == 'fifth':
            w.box(w.length/2,3.56,10.7,3.3,.35,IRON,1.61,top=RIM)
            for t in (-4,4):
                w.box(w.length/2+t,0,.15,.15,3.56,IRON,2.9)

    for w,n,face in zip(m.walls(outline),(20,16,21,16),('fourth','wythe','fifth','west')):
        base(w, n if face=='fourth' else (11 if face=='fifth' else 10), face)
        windows(w,n,0,3 if face=='fourth' else 5,True,narrow=face=='fourth')
        if face == 'fourth':
            # Keep the piers above the garages on the same axes.
            for a,b in ((0,5),(15,20)):
                upper = m.wall(w.xy(w.length*a/20),w.xy(w.length*b/20))
                windows(upper,5,3,5,True,narrow=True)
            cornice(m.wall((-17,S),(17,S)),B)
        if face in ('west','wythe'):
            edge = west if face=='west' else east
            for a,b in ((S,-15),(9,N)):
                cornice(m.wall(edge(b),edge(a)) if face=='west' else m.wall(edge(a),edge(b)),C)
        elif face == 'fifth':
            for a,b in ((east(N),(14,N)),((5,N),west(N))):
                cornice(m.wall(a,b),C)
        else:
            cornice(m.wall(west(S),(-17,S)),C)
            cornice(m.wall((17,S),east(S)),C)

    for i,w in enumerate(m.walls(garden)):
        windows(w,round(w.length/3.9),0,3,inside=True)
    for w in list(m.walls(wings))[1:4]:
        windows(w,round(w.length/3.9),3,5,inside=True)
    for w in m.walls(crown):
        if w.length > 6:
            windows(w,round(w.length/3.7),5,6,inside=True)
            cornice(w,D)

    # Recessed coping and terrace guards, including the short returns.
    for w in m.walls(crown):
        w.box(w.length/2,D,w.length,.21,.26,LOUVER,-.13,top="c2bcb1")
    for a,b in [((-17,S),(17,S)),((-5,-20),(-17,-20)),((17,-20),(5,-20)),
                ((-5,-8),(-5,-20)),((5,-8),(-5,-8)),((5,-20),(5,-8))]:
        w = m.wall(a,b)
        w.box(w.length/2,B,w.length,.27,.37,LOUVER,-.15)
    for a,b in [(east(N),(14,N)),((5,N),west(N)),(east(S),east(-15)),
                (east(9),east(N)),(west(N),west(9)),(west(-15),west(S))]:
        w = m.wall(a,b)
        w.box(w.length/2,C,w.length,.16,.88,LOUVER,-.13)
        if m.detail:
            w.box(w.length/2,C+.88,w.length,.23,.075,RIM,-.13)
    for x,y in [(-15.5,28),(16.5,28),(-30,-28),(29,-28),(2,24),(-15.5,23)]:
        m.box(x,y,C,1.3,3.6,.61,"866551",bottom=False)
        m.box(x,y,C+.61,1.15,3.36,.68,leaf("657d50"),bottom=False)
    if m.detail:
        for y in (22,25,28):
            m.box(-.7,y,C,1.4,1.25,.68,"aea195",bottom=False,top="e2dac8")
            for sign in (-1,1):
                m.box(-.7+sign*1.12,y,C,.55,1,.45,"937256",bottom=False)
        for x in (-23,21):
            m.box(x,-10,D,6,.68,.52,"b5b6b3",bottom=False)
            m.box(x+2.35,-4,D,.7,11.4,.49,"b5b6b3",bottom=False)
            for y in (3,6,10):
                m.column(x,y,D,.37,.88,RIM,8)
                m.column(x,y,D+.88,.46,.19,"c4c2b9",8)
    # Front and rear edges of the two southern terraces.
    for w in m.walls(wings):
        if w.length < 22:
            w.box(w.length/2,C,w.length,.17,.9,RIM,-.1)
    for x in (-27,27):
        for y in (-18,16 if x < 0 else 20):
            m.box(x,y,D,3.1,5.6,2.33,LOUVER,top="b5b4aa",bottom=False)
            if m.detail:
                for k in range(5):
                    m.box(x,y,D+.32+k*.36,3.23,5.73,.1,RIM)
        m.box(x,2,D,1.9,16,.59,RIM,bottom=False)
        for y in (-8,-3,2,7,12):
            m.box(x-3,y,D,1.72,2.15,1.15,"bbb8ae",bottom=False)
            if m.detail:
                m.column(x-3,y,D+1.15,.68,.14,IRON,10)
                m.column(x-3,y,D+1.29,.23,.08,RIM,8)
    # Shaded dining area on the North 5th common roof.
    for x in (-11,-3):
        for y in (22,29):
            m.box(x,y,C,.22,.22,2.53,IRON,bottom=False)
    m.box(-7,25.5,C+2.53,8.6,7.6,.21,RIM)
    if m.detail:
        for k in range(12):
            m.box(-10.85+.7*k,25.5,C+2.74,.3,7.6,.11,"997457",bottom=False)
    for x in (-13.8,13.8):
        for y in (-13,-4,5):
            m.box(x,y,A,2.2,6,.65,CLAY,bottom=False)
            m.box(x,y,A+.65,2,5.75,.76,leaf("657545"),bottom=False)
            if m.detail:
                m.column(x,y,A+1.41,.16,1.75,"614832",6)
                m.ellipsoid(x,y,A+4,2.1,2.4,2.3,leaf("788e52"),8,4)
