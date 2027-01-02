"""The Pyramid and Grand Oasis Cancún guest wings, looking toward the sea."""
from art import glass, metal, warm, lit, rectangle, water

# Positive X points toward the Caribbean. Y runs along the hotel strip.
DIAMOND = [(-42,0),(6,-48),(54,0),(6,48)]
BLOCKS = [(-14,164,176,6), (-14,-164,140,6), (113,160,110,5), (113,-177,103,5)]
PLACE = dict(name='Grand Oasis Cancún · The Pyramid', at=[-86.774773158,21.077842713],
             angle=-20.5, group='building', view=[3,2,12,16.84,57,94],
             detail=280, anchor=[5,0,27],
             replace=[DIAMOND,[-23,65,72,54],[-41,0,20,30]]+
                     [[x,y,32,length] for x,y,length,_ in BLOCKS])

STONE = 'e3d7c0'
CREAM = 'faf0dd'
SHADE = 'a1998c'
GRILLE = metal('978066')


def terrace(m, base, top, levels, height):
    # The inclined sides of each independent prism carry recessed, staggered
    # rows. Each closer balcony forms the roof over the glazing below.
    m.prism(base, 0, height, STONE, cap=CREAM, roof=top)
    for face in range(4):
        u,v=face,(face+1)%4
        if not m.detail and len(base)==4 and abs(base[u][0]-base[v][0])==32:
            continue
        def point(i,t):
            return tuple((1-t)*a+t*b for a,b in zip(base[i],top[i]))
        for j in range(levels):
            floor = 1+j*(height-1)/levels
            h = (height-1)/levels
            t=(floor+h*.48)/height
            a,b=point(u,t),point(v,t)
            f=m.wall(a,b)
            if f.length < 32 and base[u][1]==base[v][1]:
                continue
            f.panel(f.length/2,floor+.65,f.length-1,h-.88,glass('526c73'),.91)
            f.panel(f.length/2,floor+.18,f.length-.55,.65,CREAM,1.2)
            if m.detail:
                f.panel(f.length/2,floor+.83,f.length-.8,.11,GRILLE,1.28)
                f.panel(f.length/2,floor+h-.55,f.length-.7,.39,SHADE,1.)
                count=round(f.length/4.66)
                pitch=f.length/count
                for k in range(count):
                    if (k*17+face*29+j*13)%23<5:
                        f.panel((k+.5)*pitch,floor+.91,pitch*.73,h-1.56,warm('ffdcaa'),1.01)
                    f.panel(k*pitch+.12,floor+.83,.34,h-1.08,CREAM,1.22)
                    f.panel((k+.5)*pitch,floor+.83,.092,h-1.08,GRILLE,1.21)


def pyramid(m):
    top=[(-22,0),(6,-28),(34,0),(6,28)]
    terrace(m,DIAMOND,top,7,26)
    m.prism([(-13,0),(6,-19),(25,0),(6,19)],26,27.3,SHADE,
            cap=glass('7c999a'),roof=[(-10,0),(6,-16),(22,0),(6,16)])
    if m.detail:
        for j in range(-12,13,3):
            length=2*(16-abs(j))
            m.box(j+6,0,27.3,.19,length,.14,CREAM,bottom=False)
            m.box(6,j,27.3,length,.19,.14,CREAM,bottom=False)
    # Folded west and east arrival fins. The abstract lighting follows
    # the fin edges without reproducing the hotel's decorative relief.
    for sign in (-1,1):
        x=6+sign*43
        ring=rectangle(x,0,8,17)
        m.prism(ring,0,30,STONE,roof=rectangle(x-sign*2,0,5,17))
        m.prism(rectangle(x-sign*2,0,5,17),30,38,CREAM,
                roof=rectangle(x-sign*3,0,3,.46))
        for j in range(-2,3):
            y=j*3.15
            m.beam((x+sign*4.05,y,4),(x+sign*.75,y,29.8),.32,
                   lit('ffc360') if j%2==0 else GRILLE,4)
            m.beam((x+sign*.75,y,29.8),(x-sign*1.37,0,37.9),.24,lit('ffc371'),4)
        m.light(x+sign*6,0,13,17,'ffb140')


def build(m):
    pyramid(m)
    for ix,(x,y,length,levels) in enumerate(BLOCKS):
        height=3.64*levels+.65
        terrace(m,rectangle(x,y,32,length),rectangle(x,y,8,length-9),levels,height)
        m.box(x,y,height,4.3,length-15,.44,SHADE,top='c0b7a7',bottom=False)
        if m.detail:
            for k in range(-3,4):
                m.box(x,y+k*(length-20)/8,height+.44,2.78,3.61,.83,STONE,top=GRILLE,bottom=False)
        for end in (-1,1):
            m.light(x,y+end*length/2,1.8,8,'ffd099',True)
    m.box(-23,62,0,71,39,8.26,STONE,top=CREAM,bottom=False)
    m.box(-36,36,0,35,15,6.58,STONE,top='d6c8ae',bottom=False)
    m.box(-54,-14,4.8,25,14,.74,STONE,top='b9ab91')
    for y in (-20,-8):
        for x in (-65,-53,-44):
            m.column(x,y,0,.45,4.81,CREAM,6)
        m.light(-56,y,4.5,6,'ffe39a',True)
    for y in (48,61,74):
        m.box(-58.6,y,.4,.3,10,4.36,glass('4d6669'))
        m.light(-59,y,3,6,'ffcf91')
    if m.detail:
        for x in range(-63,-42,3):
            m.box(x,-14,5.54,.54,14,.12,GRILLE,bottom=False)
        for x in (-42,-25,-8):
            m.box(x,65,8.26,13,9,.45,STONE,top='c5bda9',bottom=False)
    # A meandering pool follows the open strip between the two pairs
    # of guest wings. Keep the planted gaps and beach pavilions clear.
    banks=[(-130,53,6),(-121,55,10),(-114,58,9),(-102,68,7),
           (-91,71,8),(-72,77,6),(-64,72,8),(-53,76,9),(-42,85,6),
           (-31,89,8),(-17,82,6),(-7,78,5),(4,73,6),(17,71,7),
           (32,69,10),(44,70,6),(58,77,8),(71,81,6),(86,75,5),
           (97,82,8),(106,82,9),(116,80,7)]
    pool=[(x+r,y) for y,x,r in banks]+[(x-r,y) for y,x,r in reversed(banks)]
    m.prism(pool,0,.39,STONE,cap=water('27adbf'))
    for i,(y,x,r) in enumerate(banks):
        for side in (-1,1):
            tx=x+side*(r+6+i%6)
            if abs(y)<30 and tx<57 or 89<y<124 or -119<y<-88 or tx>94:
                continue
            m.tree(tx,y+side*1.5,0,6.4+(i*3+side)%6,'palm')
        if i%3==1:
            m.light(x+r,y,1.3,5,'ffd59d')
    for x,y,w in [(77,-56,29),(76,86,20),(78,-7,19)]:
        m.box(x,y,.55,w,3.5,.34,'bea383')
        for side in (-1,1):
            m.box(x,y+side*1.56,1.69,w,.13,.16,GRILLE)
            if m.detail:
                for j in range(-int(w/2),int(w/2)+1,3):
                    m.box(x+j,y+side*1.56,.89,.13,.13,.83,GRILLE)
    for side in (-1,1):
        for i in range(10):
            m.tree(16+(i*13)%23,side*(121+i*10),0,8+i%5,'palm')
        for i in range(6):
            m.tree(76+(i*7)%16,side*(137+i*13),0,6+i%4,'palm')
