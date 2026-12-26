"""North 5th Street Pier and Park. A curved timber boardwalk and three piers
that fan out over the East River, with the ferry landing between them.

Local x runs along the timber pier toward Brooklyn, y toward North 7th Street.
Heights are above the river. The map's shore is flatter than the real one, so
the decks sit a little low to meet it.
"""
from math import atan2, cos, hypot, pi, sin
from art import clear_glass, glass, leaf, lit, metal, pavers, water, window
from details import shrub

G = 1.5                 # boardwalk, park paths and low piers
HIGH = 2.45             # long diagonal pier
BARGE = .85             # floating ferry landing

BOARDS = ("ab9c8d", "9f9081")
JOIST = "6b6058"
CONCRETE = pavers("d3cdc2")
EDGE = "ddd8cd"
GRAY = pavers("a9a3a1")
FASCIA = "8d8982"
PILE = "6b645d"
STEEL = metal("9aa19f")
POST = metal("857f74")
MESH = "a7adaa"
SLAT = "ab8a6d"
SEAT = metal("c9cdca")     # steel benches on the diagonal pier
SILVER = metal("c3c9ca")
LAWN = "8dbb62"
FAKE = "5a9f52"
BED = "8fa660"
STONE = "9b9994"
HULL = "f1f2ef"
DARK = metal("39434a")
SHADE = water("2f7f9b")   # river in the shadow of a deck

# Shore edge of the boardwalk and the matching inner edge, from North 5th Street south.
OUTER = [(-.9,38.7),(.95,22.8),(2.4,15.1),(4.3,7.6),(6.8,.2),(9.9,-6.9),(13.4,-13.8),
         (18.3,-21.9),(23.7,-29.6),(29.6,-37),(33.7,-41.7),(38.1,-44.4)]
INNER = [(9.4,36.6),(10.6,23.7),(12.4,16.5),(14.7,9.9),(17.1,3.6),(20,-2.4),(23.2,-8),
         (27.5,-17),(32.4,-25),(37,-31.8),(43,-39.1),(46.5,-39.3)]
TIP = [(-61.2,39.1),(-.9,38.7),(-.7,47.6),(-61.1,48.1)]
NORTH = [(60.6,47.6),(74.3,47.6),(73.4,61),(72.8,70.3),(86.8,73),(88.2,101.5),(81.4,110.8),
         (80,133.2),(48.5,133.3),(48,144.7),(33.1,144.7),(33.1,135.8),(31.6,135.8),(32.8,131),(34.3,127),(36.3,115.4),
         (37.8,106),(38.4,102.7),(39.5,91.5),(39.5,86.1),(45.7,85),(46.1,75.5),(47.9,69.5),
         (58.5,69.5),(60.4,62)]
SOUTH = [(20,-2.4),(23.2,-8),(27.5,-17),(32.4,-25),(37,-31.8),(43,-39.1),(46.5,-39.3),
         (69.3,-39.3),(68.2,-15.3),(48.7,-15),(41.7,-13.2),(40.4,-22.4),(39.8,-26.1),
         (34.5,-25.4),(32.3,-20.9),(23,-1.6)]
LONG_BED = [(9.4,41),(9.4,36.6),(10.6,23.7),(12.4,16.5),(14.7,9.9),(17.1,3.6),(20,-2.4),
            (22.6,-1.4),(19.8,1.6),(17.9,29.8),(34.4,31.2),(63.5,33.5),(63.5,40.6)]
GROVE = [(34.6,-28.6),(41,-26.8),(50,-23.6),(60,-23.4),(67.6,-26.5),(68.4,-38.7),
         (44.5,-38.7),(38.2,-32.6)]
ROCKS = [[(38.4,117),(43.4,115),(40.6,134.6),(36,134.6)],
         [(40.8,92.8),(46.8,92.8),(46.4,101.4),(40.9,104.2)]]
LAWNS = [[(56.8,130),(59.9,111.2),(71.4,107.2),(71.7,120.6)],
         [(49.9,121.4),(51.9,112.7),(54.6,112.7),(54.3,121.4)],
         [(51.6,98.8),(56,93.2),(59.3,93),(57.7,101)],
         [(62.2,99.4),(66,77.6),(69.8,77.6),(70.4,96.6)]]
EAST_BED = [(78.2,81),(86.2,78),(87.2,101),(81.6,108.6),(80.2,106.8),(82.8,102),(82.8,92.6),(78.2,88)]
RAMP = [(35.5,106.7),(75.2,95.8),(78.5,103.3),(38.3,114.7)]

# Diagonal pier. Positions along it are measured from the shore.
ROOT, AXIS, LONG, HALF = (36.9,110.7), (-.9414,.3374), 107, 4.25

PLACE = dict(name="North 5th Street Pier", at=[-73.9654,40.72005], angle=-39, group="park",
             order=20, anchor=[-28,44,4], view=[4,82,2,18.02,60,112], detail=100,
             area=TIP[:1]+OUTER+[(69.8,-56.4),(69,-15),(23,-1.6),(18,30),(64,34),(74.3,47.6),
                   (73,70.3),(87,73),(88.2,101.5),(80,133.2),(48,144.7),(1.5,144.7),(-62.2,150.8),
                   (-65,142.8),(-27.1,107),(-27.1,84),(39,86),(58,69.5),(60.5,47.7),(-61.1,48.1)],
             clear=[NORTH, OUTER+[(69.8,-56.4),(68.6,-14.8),(22.6,-1.4),(17.9,29.8),(64,33.5),
                                  (64,48),(-.7,48)]],
             pierCut=[[(-62,38.5),(-.8,38.5),(-.6,48.6),(-62,48.6)],
                      [(-65.8,142.6),(36.2,106.2),(36.2,115.8),(-62.4,151.6)],
                      [(-27.8,83),(-14.6,83),(-14.6,107.5),(-26,107.5)],
                      [(-16.5,90.6),(8.5,87.5),(39.3,87.5),(39.3,93),(-16.5,94.4)],
                      [(1.2,135.4),(33.2,135.4),(33.2,145),(1.2,145)]])

# City tree points inside the park: x, y, estimated height, species.
TREES = [
    (8.9, 38.3, 4.6, 'dogwood'), (13.3, 5.5, 5.2, 'oak'), (13.7, 11.1, 5.2, 'oak'), (13.8, 38.3, 4.6, 'blackgum'),
    (14.9, 38.7, 4.2, 'magnolia'), (15.2, 8.2, 4.6, 'oak'), (16.6, 37.7, 4.6, 'magnolia'), (17.6, 40.1, 3.9, 'oak'),
    (19.1, -3.5, 4.6, 'blackgum'), (20.8, 35.3, 5.5, 'magnolia'), (21.9, 38.5, 5.2, 'magnolia'), (29.9, 32.6, 4.6, 'oak'),
    (34.2, 33.2, 4.6, 'oak'), (35.6, -29.7, 4.6, 'serviceberry'), (37.5, -30.7, 4.6, 'serviceberry'), (37.6, -28.8, 4.6, 'serviceberry'),
    (38.4, 33.5, 4.6, 'oak'), (39.3, -29.0, 4.6, 'birch'), (40.1, -31.1, 4.6, 'birch'), (41.2, -34.2, 4.9, 'oak'),
    (41.2, -27.9, 4.6, 'serviceberry'), (41.8, -30.3, 4.6, 'birch'), (42.1, 130.9, 5.8, 'honeylocust'), (42.2, -32.4, 4.6, 'birch'),
    (43.3, 87.2, 5.5, 'pagoda'), (43.5, -34.1, 4.6, 'birch'), (44.0, -31.4, 4.6, 'birch'), (44.0, -29.2, 4.6, 'blackgum'),
    (44.2, -36.1, 4.6, 'birch'), (45.1, -26.9, 4.6, 'serviceberry'), (45.3, -30.3, 4.6, 'blackgum'), (45.4, -28.8, 4.6, 'blackgum'),
    (45.4, 100.6, 5.2, 'pagoda'), (45.7, -33.8, 4.6, 'birch'), (46.0, -36.9, 4.6, 'birch'), (46.8, -32.3, 4.6, 'birch'),
    (46.9, 87.0, 5.2, 'pagoda'), (47.2, -35.1, 4.6, 'birch'), (47.6, -37.8, 4.6, 'birch'), (47.6, -30.3, 4.6, 'blackgum'),
    (47.9, -27.9, 4.6, 'blackgum'), (48.6, 130.9, 5.2, 'honeylocust'), (49.0, 131.2, 5.5, 'oak'), (49.1, -32.6, 4.6, 'blackgum'),
    (49.9, -29.7, 4.6, 'blackgum'), (50.0, -28.1, 4.6, 'serviceberry'), (51.1, 128.2, 5.2, 'cherry'), (51.2, -36.6, 4.6, 'persimmon'),
    (51.5, 123.4, 5.2, 'cherry'), (51.7, -32.3, 4.6, 'persimmon'), (51.7, -26.8, 4.6, 'birch'), (52.4, -28.8, 4.6, 'birch'),
    (52.7, 111.5, 6.5, 'redbud'), (52.9, -30.3, 4.6, 'birch'), (53.0, -34.7, 4.6, 'persimmon'), (53.0, 111.2, 5.2, 'oak'),
    (53.5, -36.8, 4.6, 'persimmon'), (53.5, -27.6, 4.6, 'birch'), (54.1, 95.6, 4.6, 'oak'), (54.3, -33.0, 4.6, 'persimmon'),
    (54.4, -28.9, 4.6, 'birch'), (55.1, 131.1, 5.5, 'honeylocust'), (55.3, 98.4, 4.9, 'oak'), (55.4, 94.1, 7.6, 'redbud'),
    (55.7, -35.8, 4.6, 'persimmon'), (56.1, -30.6, 4.6, 'blackgum'), (56.3, -37.5, 4.6, 'serviceberry'), (57.0, -26.2, 4.6, 'persimmon'),
    (57.1, -32.8, 4.6, 'blackgum'), (57.3, -38.5, 4.6, 'serviceberry'), (58.4, -27.5, 4.6, 'persimmon'), (58.6, 39.8, 5.2, 'redbud'),
    (58.8, -36.8, 4.6, 'serviceberry'), (58.9, -30.1, 4.6, 'blackgum'), (59.7, -25.8, 4.6, 'persimmon'), (60.0, -32.5, 4.6, 'serviceberry'),
    (60.2, -38.8, 4.6, 'birch'), (60.4, 83.0, 7.6, 'redbud'), (60.4, 85.4, 4.6, 'oak'), (60.9, -36.1, 4.6, 'birch'),
    (60.9, 80.9, 4.9, 'oak'), (61.4, 130.2, 5.2, 'honeylocust'), (62.7, -38.1, 4.6, 'birch'), (64.2, -28.0, 4.6, 'serviceberry'),
    (64.3, -47.7, 4.6, 'oak'), (66.2, -29.4, 4.6, 'serviceberry'), (66.6, -35.2, 6.2, 'birch'), (66.7, 128.9, 5.5, 'honeylocust'),
    (67.1, -26.6, 4.6, 'serviceberry'), (67.5, 66.9, 5.2, 'sweetgum'), (67.6, -47.1, 5.5, 'maple'), (67.7, -28.5, 4.6, 'serviceberry'),
    (68.0, 44.9, 5.2, 'cherry'), (68.2, -51.0, 5.8, 'cherry'), (70.1, 54.9, 5.5, 'birch'), (73.1, 130.1, 5.2, 'honeylocust'),
    (76.0, 129.3, 5.5, 'honeylocust'), (83.4, 84.1, 5.8, 'oak'),
]


def mix(a, b, t):
    return tuple(p+(q-p)*t for p,q in zip(a,b))


def diag(t, s=0):
    """Point on the diagonal pier, t metres out and s metres to its north side."""
    return ROOT[0]+AXIS[0]*t+AXIS[1]*s, ROOT[1]+AXIS[1]*t-AXIS[0]*s


def rise(t):
    return G+(HIGH-G)*max(0,min(1,(t-4)/22))


def railing(m, path, step=2.6):
    """Flat posts, a pipe handrail and mesh drawn as a few taut lines."""
    for a,b in zip(path,path[1:]):
        length = hypot(b[0]-a[0],b[1]-a[1])
        turn = atan2(b[1]-a[1],b[0]-a[0])
        top = [(*p[:2],p[2]+1.12) for p in (a,b)]
        m.beam(*top,.055 if m.detail else .09,STEEL,4 if m.detail else 3)
        n = max(1,round(length/step))
        if m.detail:
            for h in (.25,.5,.75):
                m.wire((*a[:2],a[2]+h),(*b[:2],b[2]+h),.014,MESH)
        for i in range(0,n+1,1 if m.detail else 5):
            x,y,z = mix(a,b,i/n)
            m.box(x,y,z,.09,.17,1.1,POST,turn,bottom=False)


def lamp(m, x, y, z=G, h=4.5):
    """Slim pole under a broad reflector dish."""
    m.column(x,y,z,.085,h,SILVER,6 if m.detail else 4,.06,cap=False)
    if m.detail:
        m.lathe(x,y,[(.12,z+h-.42),(.2,z+h-.18)],lit("fff0cf"),8)
        m.lathe(x,y,[(.2,z+h-.18),(.62,z+h),(.56,z+h+.07),(0,z+h+.1)],SILVER,10)
    else:
        m.column(x,y,z+h-.15,.5,.2,lit("ffe9c4"),5,cap=SILVER)
    m.light(x,y,z+h-.2,13,"ffc987",True)


def bench(m, x, y, turn=0, w=2.4, back=False, z=G, tint=SLAT):
    def at(u,v):
        return x+u*cos(turn)-v*sin(turn), y+u*sin(turn)+v*cos(turn)
    if not m.detail:
        m.quad(*[(*at(u,v),z+.5) for u,v in ((-w/2,-.3),(w/2,-.3),(w/2,.3),(-w/2,.3))],tint)
        return
    for u in (-.36,.36):
        m.box(*at(u*w,0),z,.08,.5,.42,STEEL,turn,bottom=False)
    for v in (-.2,0,.2):
        m.box(*at(0,v),z+.42,w,.16,.07,tint,turn)
    if back:
        for h in (.62,.82):
            m.box(*at(0,.3),z+h,w,.06,.13,tint,turn)


def boards(m, a, b, c, d, z, step=1.05):
    """Deck between edges a-b and d-c, planked across the walking direction."""
    n = max(1,round((hypot(b[0]-a[0],b[1]-a[1])+hypot(c[0]-d[0],c[1]-d[1]))/2/step)) if m.detail else 1
    for i in range(n):
        p,q = i/n,(i+1)/n
        m.quad((*mix(a,b,p),z),(*mix(a,b,q),z),(*mix(d,c,q),z),(*mix(d,c,p),z),BOARDS[i%2 if m.detail else 0])


def piles(m, x, y, turn, width, top, r=.32, n=3):
    """One pile bent with its cap beam."""
    m.box(x,y,top-.95,.7,width,.5,FASCIA,turn)
    for i in range(n if m.detail else 2):
        s = (i/((n if m.detail else 2)-1)-.5)*(width-1.3)
        m.column(x-sin(turn)*s,y+cos(turn)*s,-1.2,r,top+.3,PILE,7 if m.detail else 4,cap=False)


def timber(m):
    # Pier over the water, then the boardwalk that turns the corner.
    a,b,c,d = TIP
    m.quad((-61.9,38.4,.14),(-.9,38,.45),(-.7,48.3,.45),(-61.8,48.8,.14),SHADE)
    boards(m,a,b,c,d,G)
    m.sides(TIP,G-.45,TIP,G,JOIST)
    m.cap(TIP[::-1],G-.45,JOIST)
    for i in range(10 if m.detail else 5):
        piles(m,-58.5+(6.2 if m.detail else 12.4)*i,43.4,0,8.6,G)
    corner = [(-.9,38.7),(9.4,36.6),(9.4,41),(-.75,41)]
    m.cap(corner,G,BOARDS[0])
    boards(m,(-.75,41),(60.6,41),(60.6,47.6),(-.7,47.6),G)
    for i in range(len(OUTER)-1):
        boards(m,OUTER[i],OUTER[i+1],INNER[i+1],INNER[i],G)
    boards(m,(38.1,-44.4),(69.4,-44.6),(69.3,-39.3),(46.5,-39.3),G)
    m.cap([(38.1,-44.4),(69.8,-56.4),(69.4,-44.6)],G,GRAY)
    face = OUTER+[(69.8,-56.4)]
    for p,q in zip(face,face[1:]):
        m.quad((*p,-.6),(*q,-.6),(*q,G),(*p,G),FASCIA)
    m.quad((60.6,47.6,-.6),(-.7,47.6,-.6),(-.7,47.6,G),(60.6,47.6,G),FASCIA)
    # Rails run round the pier without a break.
    edge = [(*p,G) for p in OUTER]+[(69.6,-56.2,G)]
    railing(m,[(-61,48,G),(-61,39.3,G)]+edge)
    railing(m,[(60.5,47.5,G),(-.7,47.5,G),(-61,48,G)])
    for x in (-57,-45,-33,-21,-9,3,15,27,39,51):
        lamp(m,x,47)
    for i in (1,3,5,6,8,10):
        lamp(m,*mix(INNER[i],OUTER[i],.06))
    for x in (-54,-51,-41,-38,-26,-23,-13):
        bench(m,x,40.3)
    for i in range(11):
        bench(m,13.5+4.5*i,41.7)
    for i in (1,2,3,4,7,8):
        p,q = INNER[i],INNER[i+1]
        for t in (.3,.7):
            x,y = mix(mix(p,q,t),mix(OUTER[i],OUTER[i+1],t),.09)
            bench(m,x,y,atan2(q[1]-p[1],q[0]-p[0]))
    for i in range(4):
        bench(m,48.5+4.5*i,-40)
    if m.detail:
        # Little round tables with pairs of lounge chairs.
        for x,y in ((-35.5,46.4),(-29.5,46.4),(-9.5,40.6),(6.5,46.3)):
            m.column(x,y,G,.07,.5,STEEL,5,cap=False)
            m.column(x,y,G+.5,.42,.06,SILVER,10)
            for s in (-1,1):
                m.box(x+s*1.25,y,G+.24,1.15,.62,.1,SLAT)
                m.beam((x+s*1.75,y,G+.3),(x+s*2.05,y,G+.92),.09,SLAT,4)


def planting(m, ring, tint=BED, h=.3, wall=EDGE):
    m.prism(ring,G-.05,G+h,wall,cap=tint)


def park(m):
    m.prism(NORTH,-.7,G,FASCIA,CONCRETE)
    m.prism(SOUTH,.1,G-.01,FASCIA,CONCRETE)
    # Ease the two inland ends down onto the map's street plazas.
    m.quad((69.8,-56.4,G),(73.8,-56,.6),(73.2,-15.3,.85),(68.2,-15.3,G),CONCRETE)
    m.quad((74.3,47.6,G),(77.5,47.6,1.36),(76.6,61,1.4),(73.4,61,G),CONCRETE)
    m.quad((73.4,61,G),(76.6,61,1.4),(76.5,70.6,1.4),(72.8,70.3,G),CONCRETE)
    m.quad((48.5,133.3,G),(80,133.2,G),(80,136.4,1.46),(48.4,136.4,1.05),CONCRETE)
    m.quad((48,144.7,G),(36,144.7,G),(37,147.6,.8),(48,147.6,.95),CONCRETE)
    planting(m,LONG_BED)
    planting(m,GROVE,"98ab66")
    planting(m,EAST_BED,"9aa35e")
    # The diagonal pier carries on through the lawns as a dark paved ramp.
    m.cap(RAMP,G+.035,GRAY)
    m.cap([(47.2,133),(43.9,115.4),(49.4,113.2),(50.6,121.8),(48.4,124),(48.4,133)][::-1],G+.03,GRAY)
    m.cap([(47.2,92.6),(51,92.6),(50.6,102),(47,103)],G+.03,GRAY)
    for ring in LAWNS:
        planting(m,ring,LAWN,.16)
    for ring in ROCKS:
        planting(m,ring,"8d9668",.08,STONE)
        if m.detail:
            for i in range(12):
                u,v = .08+.84*(i*.618%1), .06+.88*(i+.5)/12
                x,y = mix(mix(ring[0],ring[1],u),mix(ring[3],ring[2],u),v)
                m.ellipsoid(x,y,G+.12,.45+.17*(i*7%4),.4+.09*(i%3),.26+.08*(i%3),(STONE,"aaa8a2","878580")[i%3],6,3,i*.9)
    # Raised timber platform beside the north lawn.
    m.box(51.2,128,G,5.6,7.2,.42,JOIST,top=BOARDS[0],bottom=False)
    m.box(51.2,123.9,G,5.6,1,.21,JOIST,top=BOARDS[1],bottom=False)
    for x in (50.2,52.6):
        bench(m,x,128.4,pi/2,2.6,True,G+.42)
    slope = atan2(AXIS[1],AXIS[0])
    for i in range(3):
        for s in (-1,1):
            x,y = 62.4+3.3*i+.25*s,106.7-1.18*i+.75*s
            bench(m,x,y,slope+(pi if s>0 else 0),2.2,True)
    for x,y in ((71.4,90.7),(71.4,86.8)):
        bench(m,x,y,pi/2)
    for x,y in ((73,118),(73,113.5)):
        bench(m,x,y,pi/2)
    for x,y in ((45.6,127),(46.6,119),(74.4,109.4),(76.8,93),(75.5,83.5),(48.6,88),(57.6,86),
                (63.6,73),(67.5,56),(44,139.8)):
        lamp(m,x,y)
    railing(m,[(47.9,69.7,G),(46.3,75.5,G),(45.9,84.8,G),(39.7,86.2,G)])
    railing(m,[(60.6,47.7,G),(60.5,62,G),(58.4,69.6,G),(47.9,69.7,G)])
    railing(m,[(39.6,92,G),(38.5,102.7,G),(37.9,105.8,G)])
    railing(m,[(36.4,115.6,G),(34.4,127,G),(32.9,131,G),(32.4,135.6,G)])
    if m.detail:
        grass = ("7f9a4d","a3a65a","6f9150","b1a968")
        for ring,n in ((LONG_BED,0),(GROVE,1),(EAST_BED,2)):
            for i,(p,q) in enumerate(zip(ring,ring[1:]+ring[:1])):
                length = hypot(q[0]-p[0],q[1]-p[1])
                k = int(length/3.8)
                nx,ny = -(q[1]-p[1])/max(length,.1),(q[0]-p[0])/max(length,.1)
                for j in range(k):
                    x,y = mix(p,q,(j+.5)/k)
                    shrub(m,x+nx*1.05,y+ny*1.05,G+.25,.62+.13*((i+j)%3),leaf(grass[(i+j*3+n)%4]),5)
    for x,y,h,kind in TREES:
        m.tree(x,y,G+.1,h,kind)


def diagonal(m):
    # Long concrete deck, ramping up from the bulkhead to a level run.
    stops = (0,4,26,LONG)
    m.quad((*diag(LONG+.7,-HALF-.7),.42),(*diag(1,-HALF-.7),1),(*diag(1,HALF+.7),1),(*diag(LONG+.7,HALF+.7),.42),SHADE)
    for p,q in zip(stops,stops[1:]):
        for s in (-1,1):
            a,b = diag(p,s*HALF),diag(q,s*HALF)
            low,high = rise(p),rise(q)
            face = ((*a,low-.5),(*b,high-.5),(*b,high),(*a,low))
            m.quad(*(face if s<0 else face[::-1]),EDGE)
            c,d = diag(p,s*(HALF-.45)),diag(q,s*(HALF-.45))
            strip = ((*a,low+.02),(*b,high+.02),(*d,high+.02),(*c,low+.02))
            m.quad(*(strip if s<0 else strip[::-1]),EDGE)
        a,b,c,d = diag(p,-HALF),diag(q,-HALF),diag(q,HALF),diag(p,HALF)
        m.quad((*a,rise(p)),(*b,rise(q)),(*c,rise(q)),(*d,rise(p)),GRAY)
        m.quad((*d,rise(p)-.5),(*c,rise(q)-.5),(*b,rise(q)-.5),(*a,rise(p)-.5),FASCIA)
    a,b = diag(LONG,-HALF),diag(LONG,HALF)
    m.quad((*a,HIGH-.5),(*b,HIGH-.5),(*b,HIGH),(*a,HIGH),EDGE)
    turn = atan2(AXIS[1],AXIS[0])
    for i in range(14 if m.detail else 7):
        t = 8+(7.4 if m.detail else 14.8)*i
        piles(m,*diag(t),turn,8.1,rise(t)+.02,.36)
    out = [(*diag(t,-HALF+.15),rise(t)) for t in stops]
    end = [(*diag(LONG-.15,HALF-.15),HIGH)]
    back = [(*diag(t,HALF-.15),rise(t)) for t in stops[:-1][::-1]]
    railing(m,out+end+back)
    # Benches stand in pairs down both sides and turn to face the skyline.
    for i in range(7):
        t = 12+12.6*i
        for s in (-1,1):
            for k in (0,3.1):
                q = t+k+(3 if s>0 else 0)
                bench(m,*diag(q,s*(HALF-1.05)),turn+(0 if s>0 else pi),2.3,True,rise(q),SEAT)
    for t,s in ((99,-1.2),(99,1.4),(103,-1.2),(103,1.4)):
        bench(m,*diag(t,s),turn+pi/2,1.6,True,HIGH,SEAT)
    for i in range(9):
        t = 9+12*i
        x,y = diag(min(t,LONG-1),HALF-.5 if i%2 else -HALF+.5)
        z = rise(t)
        m.column(x,y,z,.09,.8,STEEL,5)
        m.column(x,y,z+.8,.1,.16,lit("ffe2b0"),5)
        m.light(x,y,z+.95,8.5,"ffc987",True)


def steps(m):
    # Short pier with synthetic lawn panels stepping toward the river.
    ring = [(1.5,135.8),(33,135.8),(36,144.7),(1.5,144.7)]
    end = G-.4
    m.sides(ring,.35,ring,end,EDGE)
    m.cap(ring[::-1],.35,FASCIA)
    m.quad((1.5,135.8,end),(9.6,135.8,end),(9.6,144.7,end),(1.5,144.7,end),CONCRETE)
    for y0,y1 in ((135.8,138.1),(142.9,144.7)):
        m.quad((9.6,y0,end),(33.4,y0,G),(33.4,y1,G),(9.6,y1,end),CONCRETE)
    for y in (135.8,144.7):
        face = ((9.6,y,end),(33.4,y,end),(33.4,y,G))
        m.tri(*(face if y<140 else face[::-1]),EDGE)
    for i in range(4):
        x = 11.2+5.45*i
        z = end+.1*(i+1)
        m.box(x+2.7,140.5,end-.2,5.45,4.8,z-end+.2,EDGE,bottom=False)
        m.box(x+2.85,140.5,z,4.75,4.7,.035,FAKE,bottom=False)
    m.box(10.4,140.5,end-.2,1.6,4.8,.28,EDGE,bottom=False)
    for i in range(5 if m.detail else 3):
        piles(m,3.5+(7 if m.detail else 14)*i,140.2,0,8.4,end+.05)
    railing(m,[(33.2,136,G),(9.6,136,end),(1.7,136,end),(1.7,144.5,end),(9.6,144.5,end),(35.8,144.5,G)])
    for y in (138.2,142.8):
        if m.detail:
            m.beam((11,y,end+.95),(32.5,y,G+.95),.035,STEEL,4)
            for i in range(8):
                x = 11+3.07*i
                m.beam((x,y,end+.017*(x-11)),(x,y,end+.95+.0186*(x-11)),.03,STEEL,3)
    for x,y in ((3,137),(3,143.6)):
        lamp(m,x,y,end)


def ferry(m):
    # Fixed approach, hinged gangway and the floating landing.
    fixed = [(7.9,89.8),(8,87.9),(19.4,87.9),(19.6,89.4),(39.5,88.2),(39.5,91.6),(8.2,93.5)]
    m.prism(fixed,G-.4,G,FASCIA,GRAY,bottom=True)
    for x,y,w in ((10.5,90.7,5),(18,90.6,4.6),(26,90.6,3),(33.5,90.2,3)):
        piles(m,x,y,-.05,w,G,.26,2)
    railing(m,[(39.4,91.5,G),(8.2,93.4,G)])
    railing(m,[(8,89.7,G),(8.1,88,G),(19.4,88,G),(19.6,89.5,G),(39.4,88.3,G)])
    for y0,y1 in ((89.9,91.5),(92.2,93.8)):
        for h in (0,1.15):
            m.beam((8,y0,G+h),(-16.5,y1,BARGE+.25+h),.08,STEEL,4)
        for i in range(12 if m.detail else 0):
            p,q = i/12,(i+1)/12
            lo = mix((8,y0,G),(-16.5,y1,BARGE+.25),p if i%2 else q)
            hi = mix((8,y0,G+1.15),(-16.5,y1,BARGE+1.4),q if i%2 else p)
            m.beam(lo,hi,.05,STEEL,3)
    m.quad((-16.5,91.5,BARGE+.25),(8,89.9,G),(8,92.2,G),(-16.5,93.8,BARGE+.25),"cbb28f")
    m.quad((-16.5,93.8,BARGE+.15),(8,92.2,G-.1),(8,89.9,G-.1),(-16.5,91.5,BARGE+.15),FASCIA)
    deck = [(-27.1,84),(-16.4,83.3),(-15,106.3),(-25.6,107)]
    m.prism(deck,-.5,BARGE,DARK,GRAY)
    railing(m,[(-16.7,90.8,BARGE),(-16.5,83.6,BARGE),(-26.9,84.2,BARGE),(-26.7,86.5,BARGE)])
    railing(m,[(-15.7,94.6,BARGE),(-15.2,106,BARGE),(-25.4,106.8,BARGE)])
    # Two boarding ramps with white gate frames, and a glazed windbreak.
    for y in (89,104):
        m.box(-23.8,y,BARGE,7.2,1.9,.42,"cbb28f",bottom=False)
        for s in (-1,1):
            m.box(-27,y+s*1.25,BARGE,.22,.22,3,HULL)
        m.box(-27,y,BARGE+2.9,.24,2.75,.24,HULL)
    for s in (-1,1):
        m.box(-18.7,97.5+s*2.7,BARGE,.12,.12,2.4,SILVER)
    m.box(-18.7,97.5,BARGE+.2,.08,5.4,1.9,clear_glass("a9cfd8"))
    m.box(-19.5,97.5,BARGE+2.4,2.5,6.2,.14,SILVER)
    m.light(-19.6,97.5,BARGE+2.3,7,"ffe0ac",True)
    bench(m,-19.2,97.5,pi/2,3,z=BARGE)
    for x,y,h in ((-28.2,107.6,5.4),(-28.6,83.2,5.4),(-14.3,105.4,5.4),(-15.5,84.6,5.4),
                  (-39,113,5.8),(-46.4,97.6,5.8),(-39.4,97.6,5.8),(-41.6,81.2,5.8)):
        m.column(x,y,-1.2,.46,h+1.2,"3b4043",8 if m.detail else 5,cap="565d5f")
    boat(m)


def boat(m):
    """A plain small passenger ferry, bow to the landing."""
    y = 89
    for s in (-1,1):
        c = y+s*2.55
        hull = [(-54,c-1.15),(-34,c-1.15),(-29.3,c),(-34,c+1.15),(-54,c+1.15)]
        m.prism(hull,-.5,1.2,HULL,cap=False)
    deck = [(-54.2,y-3.75),(-34.5,y-3.75),(-30.2,y-2.2),(-30.2,y+2.2),(-34.5,y+3.75),(-54.2,y+3.75)]
    m.prism(deck,1.05,1.55,HULL,GRAY,bottom=True)
    cabin = [(-51.5,y-3.3),(-36.4,y-3.3),(-33.6,y-2),(-33.6,y+2),(-36.4,y+3.3),(-51.5,y+3.3)]
    m.prism(cabin,1.55,3.95,HULL,"b4bbbd")
    for w in m.walls(cabin):
        if w.length>5:
            n = 8 if w.length>9 else 4
            for i in range(n):
                w.panel((i+.5)*w.length/n,2.45,w.length/n-.28,.95,window("5d7482") if i%3 else glass("2f4552"))
        else:
            w.panel(w.length/2,2.45,w.length-.4,.95,glass("2f4552"))
    m.box(-38.3,y,3.95,4.4,3.6,2,HULL,top="e2e5e3",bottom=False)
    for w in m.walls([(-40.5,y-1.8),(-36.1,y-1.8),(-36.1,y+1.8),(-40.5,y+1.8)]):
        w.panel(w.length/2,4.75,w.length-.35,.85,glass("2b3f4a"),.04)
    m.beam((-39.5,y,5.9),(-40,y,8.1),.07,SILVER,4)
    railing(m,[(-41,y-3.2,3.95),(-51.4,y-3.2,3.95),(-51.4,y+3.2,3.95),(-41,y+3.2,3.95)])
    if m.detail:
        for x in (-43.5,-45.5,-47.5,-49.5):
            for s in (-1,1):
                m.box(x,y+s*1.6,3.95,.5,2.2,.45,"5b7fa0",bottom=False)
    m.light(-44,y,3.2,8,"ffd9a0")


def build(m):
    park(m)
    timber(m)
    diagonal(m)
    steps(m)
    ferry(m)
