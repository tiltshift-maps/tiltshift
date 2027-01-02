"""JW Marriott · intersecting pitched guest ranges and arched loggias."""
from art import glass, metal, rectangle, warm, water

PLACE = dict(name='JW Marriott Cancún Resort & Spa', at=[-86.770817072,21.087506859],
             angle=-20, group='building', view=[16,12,16,17.87,53,92], detail=165,
             replace=[[4,-5,25,91],[50,-6,83,29],[-26,-2,42,94],
                      [-3,73,45,64],[34,37,24,30]])
CREAM='f4eddf'
SAND='d7c9b5'
TILE='35534f'
EDGE='fdf9ef'
GLASS=glass('485563')
RAIL=metal('7e7669')


def hip(m,x,y,z,w,d,rise):
    cut=min(w,d)*.94
    m.prism(rectangle(x,y,w+1,d+1),z,z+rise,TILE,
            roof=rectangle(x,y,w-cut,d-cut))


def build(m):
    # The trunk stops at the transverse block so their balcony rows
    # meet only on the open parts of the two courtyard elevations.
    outer=[(-7,-49),(15,-49),(15,-19),(91,-19),(91,7),
           (15,7),(15,40),(-7,40)]
    m.prism(outer,0,50.8,CREAM)
    hip(m,4,-4.5,50.8,22,89,2.8)
    hip(m,52,-6,50.8,78,26,3.5)
    m.box(6,-6,51,14,17,6.1,CREAM,bottom=False)
    hip(m,6,-6,57.1,14,17,1.56)
    for j,f in enumerate(m.walls(outer)):
        n=[4,6,16,5,16,7,4,18][j]
        # Solid service plinth behind the hotel reception.
        for k in range(3 if j==7 else 0,14,1 if m.detail or j==3 else 2):
            z=2.5+3.4*k
            if m.detail or j==3:
                for i in range(n):
                    s=f.length*(i+.5)/n
                    paint=warm('ffda9f') if (11*i+5*k+j)%17==1 else GLASS
                    if k in (2,3,13):
                        f.arch(s,z,2.48,2.83,paint,n=5)
                    else:
                        f.panel(s,z,2.48,2.6,paint)
                    if j==3:
                        f.box(s,z-.12,3.64,2.21,.21,CREAM,.99)
                        f.box(s,z+.86,3.64,.17,.16,RAIL,2.04)
                        if m.detail:
                            for t in range(-3,4):
                                f.panel(s+t*.51,z+.07,.09,.81,RAIL,2.05)
                    else:
                        f.panel(s,z+.88,3.32,.19,RAIL,.91)
                    if j!=3:
                        f.panel(s-1.5,z,.13,.95,RAIL,.9)
                if j!=3:
                    f.box(f.length/2,z-.23,f.length-.4,1.23,.25,EDGE,.49)
            else:
                if j in (2,4) and k in (2,12):
                    for i in range(n):
                        f.arch((i+.5)*f.length/n,z,2.8,3.3,GLASS,n=4)
                else:
                    f.panel(f.length/2,z,f.length-2,3.9,GLASS)
        if j==3:
            for k in range(n+1):
                f.box(k*f.length/n,.2,.88,1.28,50.51,EDGE,.56)
        if j in (2,4):
            for k in range(1,n,2):
                f.box(k*f.length/n,1,.48,1.61,49.82,SAND,.61)
    for x,y,w,d,h in [(-26,-1,37,94,10),(-3,73,40,60,12),(-21,31,40,23,16),
                       (34,37,21,26,8),(-24,-39,32,16,11)]:
        m.box(x,y,0,w,d,h,CREAM,bottom=False)
        hip(m,x,y,h,w,d,2.1)
        if m.detail:
            for f in m.walls(rectangle(x,y,w,d)):
                f.row(int(f.length/5),2,4,2.83,GLASS)
    # Shaded octagonal dining pavilion with a recessed glazed enclosure.
    m.column(32,25,0,9.2,6.4,GLASS,8)
    for x,y in rectangle(32,25,17,17):
        m.column(x,y,0,.51,6.4,CREAM,8)
    m.column(32,25,6.4,14,3.5,TILE,8,upper=7)
    hip(m,-49,1,6.5,17,20,2.23)
    for side in (-1,1):
        m.column(-55,1+8*side,0,.68,6.5,CREAM,8)
        m.light(-53,1+8*side,5.6,7,'ffce91',True)
    # Scalloped infinity edge in front of the sheltered court and the
    # shallower basin below the south loggias.
    north=[(55,24),(67,18),(76,23),(86,18),(95,19),(99,24),(97,34),
           (100,42),(96,48),(83,47),(80,39),(73,35),(63,39),(56,34)]
    south=[(55,-38),(65,-47),(74,-44),(81,-50),(90,-47),(91,-39),
           (84,-32),(72,-35),(65,-30),(56,-32)]
    for pool in (north,south):
        m.prism(pool,0,.68,SAND,cap=water('2196bb'))
        if m.detail:
            for f in m.walls(pool):
                f.box(f.length/2,.56,f.length+.26,.55,.21,EDGE)
    for i,(x,y) in enumerate([(40,-31),(53,-51),(66,-26),(73,-56),
                              (85,-28),(95,-38),(47,16),(68,13),(76,45),
                              (51,36),(42,54),(60,59),(89,57),(39,-52)]):
        m.tree(x,y,0,7.1+i%5,'palm')
    for x in (54,72,85):
        m.light(x,11,2.7,7,'ffda9c',True)
