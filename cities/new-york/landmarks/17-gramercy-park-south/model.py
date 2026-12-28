"""Gramercy Park South. Local +Y faces the park, +X points toward No. 18."""
from art import brick, glass, lit, metal, room_window

PLACE = dict(name="Gramercy Women’s Residence", group="building",
             at=[-73.98658155, 40.73752807], angle=-29.296488,
             replace=[[0, 0, 2, 2]], view=[.55, 10, 13, 20.02, 44, -142])

# Finish the three survey decks at the adjoining custom walls. The Players
# steps back at the park end. Leave the approach beyond our facade open.
WEST = -5.05
EAST = 5.607
REAR = [(-2.111,-6.802), (WEST,-6.775), (WEST,-20.373),
        (EAST,-20.398), (EAST,-15.529), (-2.086,-15.531)]
WELL = [(1.718,7.96), (WEST,7.916), (WEST,.977),
        (3.563,.968), (3.576,3.627), (1.7,3.65)]
HIGH = [(EAST,18.891), (WEST,18.885), WELL[1], WELL[0],
        WELL[5], WELL[4], WELL[3], WELL[2], REAR[1], REAR[0], REAR[5], REAR[4]]
IRON = metal("282730")
STONE = "dcc6a4"
CREAM = "fff2d9"
WALL = brick("ae6349")


def sash(m, wall, s, z, width, h, front=False, ac=False):
    pane = room_window("547081", *wall.pt(s, z))
    wall.panel(s, z-.05, width+.14, h+.15, "372b2a", .038)
    wall.panel(s, z, width, h, pane, .082)
    wall.panel(s, z+h/2, width, .065, IRON, .122)
    if m.detail:
        wall.box(s, z-.11, width+.24, .24, .095, STONE, .055)
        if front:
            if width > .7:
                for sign in (-1, 1):
                    wall.panel(s+sign*width/6, z, .034, h, IRON, .14)
                    wall.panel(s, z+h*(.5+sign*.25), width, .035, IRON, .12)
            wall.panel(s, z+h+.12, width+.21, .18, brick("934d39"), .04)
    if ac:
        wall.box(s, z, .73, .51, .42, "d3cfc1", .27)
        wall.panel(s, z+.055, .57, .3, "505156", .56)


def porch(m):
    x = 3.54
    for i in range(3):
        m.box(x, 19.91, i*.15, 3.26, 2.55-.32*i, .15, brick("934a37"))
    m.box(x, 19.86, .44, 3.27, 1.98, .08, STONE)
    m.box(x, 18.98, .52, 2.1, .18, 3.17, IRON)
    m.box(x, 19.11, .54, 1.11, .1, 2.52, "415054")
    m.box(x, 19.19, 1.21, .91, .05, 1.71, glass("735038"))
    m.box(x, 19.12, 3.15, 1.9, .06, .43, glass("ad8553"))
    for sign in (-1, 1):
        m.box(x+sign*.8, 19.12, .65, .31, .06, 2.35, glass("947656"))
        m.box(x+sign*1.32, 19.02, .52, .23, .24, 3.29, CREAM)
        for r in (1.06, 1.43):
            a = x+sign*r
            m.column(a, 20.6, .52, .137, 3.27, CREAM, 10, upper=.107)
            for z in (.52, 3.64):
                m.box(a, 20.6, z, .31, .31, .15, CREAM)
    for z,w,h,c in [(3.79,3.37,.11,CREAM),(3.9,3.29,.3,"ebdcc4"),
                    (4.2,3.53,.12,CREAM),(4.32,3.62,.07,IRON)]:
        m.box(x, 19.95, z, w, 2.19, h, c)
    m.tri((x+1.76,21,4.39),(x-1.76,21,4.39),(x,21,5.07),CREAM)
    for sign in (-1,1):
        e = x+sign*1.82
        m.quad((min(e,x),18.88,4.37 if sign<0 else 5.1),
               (max(e,x),18.88,5.1 if sign<0 else 4.37),
               (max(e,x),21.1,5.1 if sign<0 else 4.37),
               (min(e,x),21.1,4.37 if sign<0 else 5.1), IRON)
        m.beam((x,21.06,5.06),(e,21.06,4.33),.066,CREAM)
    m.column(x,19.91,3.26,.125,.31,lit("ffd290"),6)
    m.column(x,19.91,3.57,.035,.22,IRON,5)
    m.light(x,19.91,3.26,3,"ffbd73",True)
    # Small cartouche and stone tails between the narrow bays.
    m.column(x,18.98,7.44,.24,.48,STONE,10)
    for sign in (-1,1):
        m.beam((x,19,7.7),(x+sign*.62,19,7.49),.071,STONE)
    for a in (-2.86,.12):
        m.box(a,19.71,0,2.72,.87,.58,"dbcfb9")
        m.box(a,19.71,.56,2.59,.81,.43,"48603c")
        if m.detail:
            for i in range(5):
                m.column(a-1+i*.5,19.71,.9,.34,.25+(i%3)*.11,"5d713f",6,upper=.18)
    for z in (.15,1.03):
        m.box(-1.39,20.76,z,6,.08,.08,IRON)
    for i in range(25 if m.detail else 7):
        m.box(-4.39+i*(.25 if m.detail else 1),20.76,0,.046,.05,1.06,IRON)


def escape(m):
    for level in range(5):
        z = 4.59+level*3.22
        m.box(-.98,19.59,z,4.11,1.39,.12,IRON)
        m.box(-.98,20.26,z+1,4.11,.07,.075,IRON)
        for i in range(7):
            x = -3.02+.68*i
            m.box(x,20.26,z+.12,.05,.055,.9,IRON)
            if i in (0,6):
                m.box(x,19.57,z+1,.065,1.4,.075,IRON)
                m.box(x,18.99,z+.12,.055,.05,.88,IRON)
            if m.detail and i<6:
                for a,b in ((.13,1),(1,.13)):
                    m.beam((x,20.26,z+a),(x+.68,20.26,z+b),.022,IRON,4)
        if level<4:
            for y in (19.25,20.02):
                m.beam((-2.55,y,z+.11),(.32,y,z+3.33),.084,IRON,4)
                m.beam((-2.55,y,z+.96),(.32,y,z+4.18),.033,IRON,4)
            if m.detail:
                for i in range(1,15):
                    m.box(-2.55+2.87*i/15,19.63,z+.11+3.22*i/15,.21,.8,.055,IRON)
    for x in (.46,1.01):
        m.box(x,20.35,1.5,.065,.065,4.08,IRON)
    for i in range(12):
        m.box(.735,20.35,1.62+i*.33,.55,.055,.042,IRON)


def build(m):
    for ring,z,roof in [(REAR,9.8,"95877a"),(WELL,14.2,"81786f"),(HIGH,21.2,"a2988b")]:
        m.prism(ring,0,z,WALL,cap=roof)
    front = m.wall(*HIGH[:2])
    for z,h,c in [(.78,.25,STONE),(3.87,.21,STONE),(20.28,.12,STONE),(21.18,.1,IRON)]:
        front.box(front.length/2,z,front.length,.19,h,c,.045)
    for i,x in enumerate((.84,-1.09,-3.17)):
        sash(m,front,EAST-x,1.48,.46 if not i else 1.04,1.96,True,i==1)
        if i:
            for sign in (-1,1):
                front.box(EAST-x+sign*.82,1.45,.45,.11,2.04,IRON,.115)
    for j in range(5):
        for i,x in enumerate((4.1,2.98,1.19,-.56,-2.05,-3.62)):
            sash(m,front,EAST-x,4.86+j*3.22,.42 if i<2 else .91,1.72,True,
                 i==2 or (i==5 and j!=1))
        if m.detail:
            front.box(EAST-3.038,7.04+j*3.22,.28,.18,.11,IRON,.11)
    porch(m)
    escape(m)
    # Keep original survey bay centres and hence room seeds as the jambs widen.
    for a,b,count,rows in [((-4.457,-20.373),(5.59,-20.398),5,range(3)),
                           (REAR[5],(5.581,-15.529),4,range(3,6)),
                           ((-4.492,7.916),HIGH[3],3,(4,5)),(HIGH[6],(-4.468,.977),4,(4,5)),
                           (HIGH[9],HIGH[10],3,range(3,6))]:
        wall = m.wall(a,b)
        for j in rows:
            for i in range(count):
                sash(m,wall,(i+.5)*wall.length/count,.98+3.22*j,.87,1.55)
    # Low perimeter coping and a service core on the park wing.
    for a,b in zip(HIGH,HIGH[1:]+HIGH[:1]):
        wall = m.wall(a,b)
        wall.box(wall.length/2,21.2,wall.length,.16,.23,"b9a99a",-.08)
    m.box(-2.49,10.05,21.2,3.26,3.48,1.57,brick("965d48"),top="c7c2b5")
    for x,y,z in [(2.98,9.43,21.2),(.27,12,21.2),(.6,-5,21.2),(-1,4,14.2),(2,-18,9.8)]:
        m.box(x,y,z,1.33,1.96,.64,metal("94908a"))
        for dy in (-.45,.45):
            m.column(x,y+dy,z+.64,.37,.1,IRON,8)
