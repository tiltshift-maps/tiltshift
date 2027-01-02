"""Grand Fiesta Americana Coral Beach · twin bows along the northern beach."""
from math import hypot
from art import circle, glass, warm, metal, lit, rectangle, water

# Two concave runs turn out to the sea. The taller ends of the street
# podium remain behind these suites and are not additional guest slabs.
WEST = [(-111,64),(-130,26),(-89,-1),(-54,-12),(-17,-16),(-10,-5)]
EAST = [(11,-5),(23,-12),(70,-20),(112,-27),(147,-20),(142,13)]
SERVICE = [(-128,-1),(-106,-37),(-68,-57),(-46,-52),(-32,-58),
           (6,-55),(9,-70),(66,-61),(62,-15),(-29,-11),(-82,-6)]
PLACE = dict(name='Grand Fiesta Americana Coral Beach Cancún',
             at=[-86.745001443,21.135954036], angle=0, group='building',
             view=[3,-8,13,17.50,58,169], detail=190, anchor=[3,2,19],
             replace=[SERVICE,[-4,-14,35,44],rectangle(76,30,28,26,-.21)])
CREAM='ffead0'
SLAB='e6bda3'
PINK='ce9271'
BRONZE=metal('836655')


def ribbon(points,half):
    # Shared miter on each floor and each wing joint.
    normals=[]
    for (a,b),(c,d) in zip(points,points[1:]):
        n=hypot(c-a,d-b)
        normals.append(((b-d)/n,(c-a)/n))
    ends=[]
    for i,(a,b) in enumerate(points):
        x,y=normals[max(0,i-1)]
        u,v=normals[min(i,len(normals)-1)]
        scale=half/(1+x*u+y*v)
        ends.append([(a+s*scale*(x+u),b+s*scale*(y+v)) for s in (-1,1)])
    return ends


for axis in (WEST,EAST):
    edges=ribbon(axis,11)
    PLACE['replace'].append([p for p,q in edges]+[q for p,q in edges[::-1]])


def arc(m,path,west):
    wide=ribbon(path,10.8)
    rooms=ribbon(path,9.5)
    for i,((a,b),(u,v)) in enumerate(zip(rooms,rooms[1:])):
        # End suites, intermediate floors and central pavilion rise
        # independently rather than stepping as one flat shared roof.
        floors=([10,10,10,9,8] if west else [8,9,9,10,10])[i]
        top=5.4+3.35*floors
        ring=[a,u,v,b]
        p,q=wide[i];r,s=wide[i+1]
        edge=[p,r,s,q]
        m.prism(ring,0,top,SLAB,cap='dcb493')
        m.prism(edge,top,top+.54,CREAM,cap='efcbae')
        m.wall(v,b).panel(hypot(v[0]-b[0],v[1]-b[1])/2,.33,
                           hypot(v[0]-b[0],v[1]-b[1])-.21,4.55,glass('405256'))
        for side,(c,d) in enumerate([(v,b),(a,u)]):
            f=m.wall(c,d)
            bays=max(3,round(f.length/4.83))
            pitch=f.length/bays
            for j in range(floors):
                z=5.4+3.35*j
                f.panel(f.length/2,z+.2,f.length-.42,2.93,glass('647e7a'),.08)
                if m.detail:
                    for k in range(bays):
                        if (17*k+11*j+7*i+3*side)%25<6:
                            f.panel((k+.5)*pitch,z+.48,pitch*.78,2.34,warm('ffdf9c'),.14)
                        f.panel(k*pitch+.27,z+.21,.51,3.14,CREAM,.27)
                f.panel(f.length/2,z,f.length,.49,CREAM,1.35)
                if side==0:
                    f.panel(f.length/2,z+.5,f.length,.7,BRONZE,1.33)
                    if m.detail:
                        f.panel(f.length/2,z+1.21,f.length,.095,CREAM,1.34)
            if m.detail:
                for k in range(bays+1):
                    f.panel(k*pitch,5.4,.145,top-5.4,PINK,1.39)
        if (west and i==0) or (not west and i==4):
            f=m.wall(b,a) if west else m.wall(u,v)
            for k in range(floors):
                z=5.4+3.35*k
                f.panel(9.5,z+.4,17,2.73,glass('536864'))
                f.box(9.5,z,20,2.4,.43,CREAM,.93)
                f.panel(9.5,z+.45,19.8,.76,BRONZE,2.08)
                if m.detail:
                    for j in (2,6,10,14,18):
                        f.box(j,z+.43,.44,2,2.92,SLAB,.75)
        for t in (p,q):
            if m.detail:
                m.column(*t,.05,.61,top+.54,SLAB,6)
            m.light(*t,3.9,6.3,'ffc886',True)
        m.column(*tuple((a0+b0)*.5 for a0,b0 in zip(a,b)),top+.52,2.7,1.28,SLAB,10,cap=CREAM)
        if m.detail:
            for j in range(3):
                t=(j+1)/4
                x=path[i][0]*(1-t)+path[i+1][0]*t
                y=path[i][1]*(1-t)+path[i+1][1]*t
                m.box(x,y,top+.53,2.75,2.5,.98,CREAM,top='ab9381',bottom=False)
                m.column(x,y,top+1.51,.93,.12,BRONZE,8)


def build(m):
    arc(m,WEST,True)
    arc(m,EAST,False)
    m.prism(SERVICE,0,10.1,PINK,cap='debfa1')
    m.box(19,-39,10.1,61,17,3.82,SLAB,top=CREAM,bottom=False)
    m.box(-83,-26,10.1,41,15,3.38,SLAB,-.54,top=CREAM,bottom=False)
    # Open porte cochère and deep, stepped balconies in the central notch.
    for x in range(-12,13,4):
        m.column(x,4,0,.48,5.5,CREAM,8)
    m.box(0,-7,5.15,28,25,.56,CREAM)
    m.box(0,-11,5.71,23,11,7.57,glass('546968'),top=CREAM)
    for side in (-1,1):
        for k in range(8):
            x=side*(6.6+k*.91)
            z=5.71+3.35*k
            depth=13.5-k*.82
            m.box(x,-9+depth/2,z,9.7,depth,.41,CREAM)
            m.box(x,-10+depth/2,z+.41,8.5,depth-2.4,2.94,glass('556d6d'),top=SLAB)
            m.box(x,-9.2+depth,z+.41,9.6,.26,.83,BRONZE)
            if m.detail:
                for dx in (-4,0,4):
                    m.box(x+dx,-10+depth,z+.41,.41,.57,2.94,SLAB)
    # The narrow vertical lift belongs to the east arc, off the lobby axis.
    m.column(46,-7,0,5.3,39.7,CREAM,16)
    for x in (43.8,46,48.2):
        m.box(x,-2.5,5,1.08,1.94,32.9,glass('41534f'))
    m.column(46,-7,39.7,5.65,.74,SLAB,16)
    # The open-sided palapa occupies the separate rotated beach roof.
    for x,y in rectangle(76,30,22,20,-.21):
        m.column(x,y,0,.48,5.38,BRONZE,8)
    m.prism(rectangle(76,30,27,25,-.21),5.35,11.4,'987453',
            roof=rectangle(76,30,5,3,-.21))
    lagoon=[(-95,33),(-86,26),(-76,25),(-68,26),(-62,19),(-52,19),
            (-43,14),(-32,14),(-26,16),(-16,13),(-3,18),(7,17),
            (22,12),(35,14),(43,11),(54,14),(59,23),(51,30),(41,29),
            (34,24),(25,27),(16,25),(6,31),(-7,27),(-19,30),(-29,26),
            (-39,31),(-46,29),(-57,36),(-68,34),(-79,42),(-91,39)]
    m.prism(lagoon,0,.38,CREAM,cap=water('229db3'))
    m.prism([(98+11*u,14+7*v) for u,v in circle(0,0,1,16)],
            0,.38,CREAM,cap=water('229db3'))
    for i,(x,y) in enumerate([(-102,38),(-88,23),(-70,17),(-66,42),
                              (-52,12),(-36,37),(-24,9),(-4,35),
                              (18,33),(29,6),(51,37),(64,7),(95,29),(107,4)]):
        m.tree(x,y,0,7+i%4,'palm')
    m.box(-9,-54,4.3,34,15.8,1.01,SLAB,top=CREAM)
    for x in (-24,-14,-4,6):
        m.column(x,-60,0,.56,4.31,CREAM,8)
        m.light(x,-60,4,7,'ffca86',True)
    if m.detail:
        for x in range(-6,48,7):
            m.box(x,-38,13.92,4,6,.89,'b29681',top=CREAM)
            m.box(x,-38,14.81,3,4,.22,BRONZE,bottom=False)
        m.box(-1,-56,5.32,11,.54,.27,lit('ffe593'))
