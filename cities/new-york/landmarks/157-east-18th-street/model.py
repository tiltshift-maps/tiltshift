"""The Gramercy Regent. X along East 18th, Y up Third Avenue."""
from art import brick, glass, metal, room_window, warm

PLACE = dict(name="The Gramercy Regent", at=[-73.98552773, 40.73610792],
             angle=-28.61, group="building", replace=[[0, 0, 2, 2]],
             frame=410, view=[0, -2, 10.3, 19.07, 31, -2])

# Footprint in the pack's local projection. The entrance court splays twice.
FRONT = [(-16.659,-12.674),(-4.35,-12.67),(-4.351,-10.391),
         (-3.533,-8.624),(-3.535,-4.864),(.491,-4.863),(.493,-8.622),
         (1.331,-10.389),(1.332,-12.667),(13.847,-12.663)]
WEST = [(-4.146,10.492),(-4.145,9.035),(-13.347,9.031),
        (-13.342,-.691),(-15.046,-.692),(-15.046,-1.986),
        (-16.664,-1.986),(-16.661,-8.233)]
# The northern one-storey extension meets the generated wall behind it.
BASE = FRONT + [(13.836,13.575),(-4.11,13.56),(-6.292,13.568),
                (-6.291,10.491)] + WEST
HIGH = FRONT + [(13.842,-.9),(12.89,-.9),(12.89,3.48),(13.84,3.48),
                (13.838,10.492)] + WEST
HEAD = [(-7.67,-.8),(-1.98,-.8),(-1.98,.81),(1.84,.81),
        (1.84,3.22),(-4.68,3.22),(-4.68,1.4),(-7.67,1.4)]
BUFF = brick("d9c6a5")
ROOF = "534f50"
SASH = "533c38"
STONE = "eee1c7"
IRON = "998d78"


def apartments(m, wall, bays, first=0, coursing=False):
    for row in range(first, 6):
        z = 4.22 + 2.78*row
        if coursing and m.detail:
            for j in range(6):
                wall.panel(wall.length/2, z+.08+.27*j, wall.length-.12,
                           .052, "af987e", .024)
        for i, (s, count) in enumerate(bays):
            w = .91*count+.06
            assert s-w/2 > .1 and s+w/2 < wall.length-.1
            tint = ("607784","495866","71828a","536475")[(row*3+i*7)%4]
            pane = room_window(tint, *wall.pt(s,z))
            wall.panel(s,z,w,1.62,SASH,.045)
            wall.panel(s,z+.1,w-.16,1.42,pane,.075)
            if m.detail:
                wall.panel(s,z+.77,w-.08,.065,SASH,.11)
                wall.panel(s,z-.08,w+.16,.092,STONE,.09)
                if count == 2:
                    wall.panel(s,z+.08,.105,1.46,SASH,.115)
                if (i*5+row*7+round(wall.length))%11 == 1:
                    a = s-.43*(count-1)
                    wall.box(a,z+.04,.73,.43,.39,metal("c3bdb1"),.18)
                    wall.panel(a,z+.12,.58,.22,"665e58",.405)


def escape(m, wall, center):
    def rod(s,z,d,t,h,e,r=.035):
        m.wire(wall.pt(center+s,z,d),wall.pt(center+t,h,e),r,IRON)
    for row in range(1,6):
        z = 3.99+2.78*row
        wall.box(center,z-.12,4.02,1.34,.12,IRON,.64)
        for j in range(-8,9,1 if m.detail else 4):
            rod(j*.245,z,1.27,j*.245,z+.91,1.27)
        for h in ([.44,.91] if m.detail else [.91]):
            rod(-1.96,z+h,1.27,1.96,z+h,1.27,.046)
            for side in (-1.96,1.96):
                rod(side,z+h,0,side,z+h,1.27)
        for d in (.35,1.07):
            rod(-1.43,z,d,1.43,z-2.78,d,.075)
        for j in range(1,12,1 if m.detail else 2):
            x = -1.43+2.86*j/12
            y = z-2.78*j/12
            rod(x,y,.35,x,y,1.07,.064)


def shop(m, wall, start, width, color, n):
    s = start+width/2
    wall.panel(s,.08,width,3.34,"504844",.053)
    step = width/n
    assert step > .4 and start >= 0 and start+width <= wall.length
    for j in range(n):
        x = start+step*(j+.5)
        sill = .16 if j==1 else .48
        wall.panel(x,sill,step-.11,2.64-sill,glass("455c64"),.09)
        if m.detail:
            wall.panel(x,2.22,step-.1,.08,"b6a788",.12)
            if j==1:
                wall.panel(x+.24,1,.055,.6,"dcc096",.135)
    wall.box(s,2.7,width-.04,.65,.77,color,.31)
    if m.detail:
        wall.box(s,2.72,width-.08,.08,.055,"dec89e",.655)


def build(m):
    m.prism(BASE,0,3.56,BUFF,cap=False)
    m.prism(HIGH,3.56,20.85,BUFF,cap=ROOF)
    m.prism([HIGH[10],HIGH[9],HIGH[12],HIGH[11]],3.56,3.59,BUFF,cap=ROOF)
    m.prism([WEST[0],HIGH[13],*BASE[10:14]],3.56,6,BUFF,cap="716863")
    walls = list(m.walls(HIGH))
    for wall in walls:
        wall.box(wall.length/2,20.85,wall.length,.23,.29 if m.detail else .35,BUFF)
        if m.detail:
            wall.box(wall.length/2,21.14,wall.length,.29,.06,STONE)
    wide = [(1.64,2),(4.98,2),(7,1),(8.47,1),(10.86,2)]
    apartments(m,walls[0],wide,coursing=True)
    apartments(m,walls[8],[(1.53,2),(4,1),(5.48,1),(7.48,2),(10.82,2)],coursing=True)
    apartments(m,walls[9],[(5.36,1),(7.87,1),(10.4,1)],coursing=True)
    apartments(m,walls[11],[(1.1,2),(3.13,1)])
    apartments(m,walls[13],[(1.52,2),(3.58,1),(5.76,2)])
    apartments(m,walls[14],[(1.8,2),(4.32,1),(6.5,2),(9.4,2),
                             (11.74,1),(14,2),(16.52,1)],1)
    apartments(m,walls[16],[(1.35,1),(3.74,2),(6.48,2),(8.32,1)])
    apartments(m,walls[17],[(1.33,1),(3.78,2),(6.37,1),(8.51,1)])
    apartments(m,walls[21],[(1.4,1),(4.41,1)])
    for i in (3,5):
        apartments(m,walls[i],[(1.07,1),(2.68,1)])
    apartments(m,walls[4],[(2,2)])
    escape(m,walls[11],2.19)
    escape(m,walls[8],5.02)

    # Retail on Third and a short return around the coffee shop.
    avenue = m.wall(BASE[9],BASE[10])
    for start,width,color,n in [(0,6,"39373a",4),(6,5,"865049",3),
                                (11,5,"52565a",3),(16,5,"456177",3),
                                (21,5.18,"56684e",3)]:
        shop(m,avenue,start,width,color,n)
    shop(m,walls[8],8.72,3.72,"39373a",3)
    walls[8].box(4.35,2.71,8.7,1.15,.73,"39373a",.56)
    for s in (1.5,4.9,7,8.47,10.8):
        walls[0].panel(s,.49,1.31,2.15,SASH)
        walls[0].panel(s,.61,1.1,1.91,glass("435660"),.072)
    door = walls[4]
    door.panel(2,0,3.82,3.43,"544941")
    for x in (.78,2,3.22):
        door.panel(x,.1,1.12,2.73,warm("927256") if x==2 else glass("425056"),.09)
    door.box(2,2.98,3.58,7.96,.38,"344444",3.96)
    for s in (.33,3.67):
        door.box(s,0,.115,.115,3,metal("bda575"),7.68)

    m.prism(HEAD,20.85,25.2,brick("b09983"),cap="454649")
    for x,y in [(6,-4),(8.3,-4),(-9,5),(5,6),(-4,5)]:
        m.box(x,y,20.85,.89,.93,.41,"a0978b")
        if m.detail:
            m.column(x,y,21.26,.31,.16,"605c59",8)
    for x,y in [(13,-11.8),(-12,8),(12.95,9.44)]:
        m.box(x,y,20.85,.59,.62,.62,"ab9988")
        m.column(x,y,21.47,.11,1.94,IRON,6)
        for dx in (-.39,.39):
            m.box(x+dx,y,22.05,.23,.19,1.1,"ddd8c9")
        m.box(x,y,22.45,1.05,.12,.11,IRON)
