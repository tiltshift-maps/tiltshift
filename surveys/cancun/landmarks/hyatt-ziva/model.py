"""Punta Cancún · suite terraces, two tower cores and the arrival podium."""
from math import radians
from art import rectangle, glass, metal, warm, water, lit

PLINTH=[(-74,-57),(-64,-31),(-53,-21),(-53,8),(-64,16),(-49,33),
        (11,32),(11,11),(22,9),(25,-21),(53,-27),(48,-43),(57,-48),
        (52,-87),(17,-87),(15,-78),(-12,-75),(-29,-57)]
PLINTH.reverse()
CLUB=rectangle(44,-68,35,28,radians(6))
TURQUOIZE=rectangle(-33,-91,77,23,radians(45))
LOW=rectangle(62.5,68,43,124,radians(1.55))
PLACE=dict(name='Hyatt Ziva Cancún',at=[-86.741825024,21.135683079],
           angle=0,group='building',view=[4,-2,15,17.45,56,142],detail=180,
           replace=[LOW,CLUB,TURQUOIZE,PLINTH,[-85,55,39,30],[78,-17,14,48],
                    rectangle(-68,-85,30,30,radians(45))])

WALL='e4e2d6'
BAND='f5f1e5'
COOL='c5c7c4'
SHADE='868e93'
PANE=glass('446472')
SCREEN=metal('717776')


def high(m,ring,count,bays,core):
    z=6.8+count*3.22
    m.prism(ring,0,z,WALL,cap=COOL)
    for j,f in enumerate(m.walls(ring)):
        w=f.length
        if j==2:
            # Mostly solid service side. One taller band highlights the
            # lift stack and dark louvres mark the circulation decks.
            f.box(w*.52,7,w*.135,1.1,z-5.1,SCREEN,.46)
            f.panel(w*.52,7,w*.065,z-6,glass('273f4c'),1.1)
            for k in range(0,count,1 if m.detail else 2):
                h=6.8+3.22*k
                for t in (.36,.655):
                    f.panel(w*t,h+.54,w*.111,2.19,PANE)
                    f.box(w*t,h,w*.129,1.23,.26,BAND,.52)
            for s in (.12,.26,.78,.83,.88):
                for i in range(count):
                    if not m.detail and i%2:continue
                    f.panel(w*s,7.7+3.22*i,1.14,1.38,glass('586878'))
        elif j==0:
            pitch=(w-2.4)/bays
            for i in range(count):
                h=6.8+3.22*i
                f.panel(w/2,h,w-2,3.18,PANE)
                f.box(w/2,h,w-1.2,2.11,.22,BAND,.99)
                f.panel(w/2,h+.24,w-1.42,.95,glass('78b6bf'),2.01)
                if m.detail:
                    for k in range(bays):
                        s=1.2+(k+.5)*pitch
                        if (11*i+19*k+count)%23<7:
                            f.panel(s,h+.35,pitch*.9,2.59,warm('ffd495'),.13)
                        f.panel(s,h+.31,.114,2.71,SCREEN,.18)
            for i in range(bays+1):
                f.box(1.2+i*pitch,6.8,.23,2.12,z-6.76,WALL,1.)
            f.box(w*.5,z,w-1.1,2.31,.54,WALL,1.)
        else:
            f.panel(w*.68,7,1.97,z-9,SCREEN)
            for i in range(count):
                for s in (.18,.28,.38):
                    if m.detail or s==.28:
                        f.panel(w*s,i*3.22+7.6,1.3,1.37,PANE)
        f.box(w/2,z,w,.24,.63,BAND)
        m.light(*f.xy(w*.5,1.35),4.81,7,'ffcd91')
    x,y,angle=core
    m.box(x,y,z,7.1,6.5,3.04,COOL,angle,top=BAND,bottom=False)
    if m.detail:
        for t in (-1,1):
            m.column(x+t*1.77,y,z+3.04,1.09,.52,SCREEN,12)
    return z


def pyramid(m):
    # The narrow ridge sits between the cove and the ocean. Low stairs
    # recede on both long sides. The ridge and short ends stay solid.
    a=radians(1.55)
    m.box(62.5,68,0,8,121,21.8,COOL,a,bottom=False)
    for i in range(6):
        h=3.42*i
        width=43-5.55*i
        ring=rectangle(62.5,68,width,121,a)
        m.prism(ring,h,h+3.42,WALL,cap=BAND)
        for j,f in enumerate(m.walls(ring)):
            if j%2:
                f.panel(60.5,h+.26,118,2.83,PANE)
                f.panel(60.5,h+.28,118,.83,glass('73a2aa'),.78)
                f.panel(60.5,h+1.12,118,.11,BAND,.8)
                for k in range(26):
                    s=2.06+k*4.67
                    f.panel(s,h+.21,.42,3.1,BAND,.91)
                    if m.detail:
                        f.box(s,h+.05,.25,1.1,3.22,BAND,.5)
                        if k<25 and (5*k+7*i+j)%11<3:
                            f.panel(s+2.36,h+.36,4.1,2.69,warm('ffd392'),.16)
    m.box(62.5,68,21.8,3.1,114,.51,SCREEN,a,bottom=False)
    for y in (13,119):
        m.box(64, y,0,10,11.2,22.6,WALL,a,top=COOL,bottom=False)
        m.light(55,y,2,6.4,'ffda94',True)


def build(m):
    pyramid(m)
    m.prism(PLINTH,0,6.8,COOL,cap=WALL)
    m.box(-28,4,6.8,58,43,7.82,WALL,top=BAND,bottom=False)
    m.box(-21,2,14.62,41,30,2.53,COOL,top=SHADE,bottom=False)
    m.box(-85,55,0,38,29,7.52,WALL,top=BAND,bottom=False)
    m.box(-60,40,4.82,23,10,.9,WALL,radians(-39))
    for x in range(-99,-67,5):
        m.box(x,40,1,4.4,1.2,5.12,PANE)
    m.box(78,-15,0,14,46,9.76,WALL,top=BAND,bottom=False)
    m.box(-68,-85,0,30,30,9.19,WALL,radians(45),bottom=False)
    m.box(-57,-37,6.8,27,36,2.52,BAND,bottom=False)
    m.box(-70,-38,5.14,35,14,.81,SCREEN)
    for s in (-1,1):
        m.column(-85,-38+s*5.8,0,.56,5.16,WALL,8)
        m.light(-83,-38+s*5.8,4.61,7.6,'ffc987',True)
    if m.detail:
        for x in range(-46,-3,5):
            m.box(x,15,17.15,3.12,3.45,.96,WALL,top=SCREEN,bottom=False)
        for j in range(7):
            m.box(-72+j*3.74,-38,5.95,.27,14.12,.39,lit('ffcc82'),bottom=False)
    high(m,CLUB,15,7,(40,-61,radians(6)))
    z=high(m,TURQUOIZE,11,14,(-19,-70,radians(45)))
    m.box(-39,-98,z,40,9,.44,BAND,radians(45),top=water('62c6c7'),bottom=False)
    # Angular stepped basins face the cove. The southern sun deck
    # remains independent of the taller diagonal suite range.
    cove=[(-58,82),(-45,69),(-38,75),(-24,61),(-8,77),(1,73),
          (10,86),(-5,98),(-17,93),(-24,99),(-36,91),(-48,96)]
    south=[(-3,-114),(10,-114),(10,-121),(24,-121),(24,-115),
           (44,-115),(44,-96),(22,-96),(22,-92),(-3,-92)]
    for pool in (cove,south,rectangle(-7,56,13,13,radians(45))):
        m.prism(pool,0,.58,WALL,cap=water('198fa9'))
        if m.detail:
            for f in m.walls(pool):
                f.box(f.length/2,.53,f.length+.49,.68,.17,BAND)
    m.box(30,67,0,16,69,.42,WALL,top=water('397975'),bottom=False)
    m.box(30,24,0,26,8,1.34,WALL,bottom=False)
    m.box(30,24,1.34,26,8,.18,COOL,bottom=False)
    for i,(x,y) in enumerate([(-55,59),(-34,54),(-18,45),(-6,41),(15,54),
                              (17,80),(-18,106),(51,-102),(8,-121),(38,-121),
                              (91,26),(92,66),(93,95),(-77,-48)]):
        m.tree(x,y,0,6.8+i%5,'palm')
    for y in (-27,-20,-13,-6):
        m.box(-60,y,0,9,5.9,1+(y+27)*.21,WALL,top=COOL,bottom=False)
