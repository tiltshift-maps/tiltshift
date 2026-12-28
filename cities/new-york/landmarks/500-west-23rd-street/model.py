"""Ten23, with local x along West 23rd and y up Tenth."""
from art import metal, glass, room_window, window

PLACE = dict(name="Ten23 Apartments", group="building",
             at=[-74.00468887, 40.74754346], angle=-28.5,
             replace=[[0, 0, 3, 3]], view=[0, 1, 22, 18.91, 51, -96])

# Clockwise NYC ring reversed. Keep both collinear party line vertices.
LOT = [(14.96,-20.40), (14.87,20.45), (-14.94,20.41),
       (-14.94,16.98), (-14.89,-20.44), (-8.08,-20.43)]
CAST, EDGE, ROOF = "aaa6a0", "d1cec4", "918e88"
FRAME, VENT = metal("35363c"), metal("49484a")
TINT = ("78929b", "68828d", "829da4", "78929b")


def build(m):
    # The south wing falls in two steps. The High Line courtyard stays
    # open down to the single-storey shop roof.
    m.prism(LOT, 0, 6, CAST, cap="797877")
    south = [(-5.32,-20.4), (14.88,-20.4), (14.88,20.4),
             (-14.9,20.4), (-14.9,4.88), (-4.6,4.88),
             (-4.6,-9.32), (-5.32,-9.32)]
    mid = [(-5.32,-20.4), (11.88,-20.4), (11.88,-9.32),
           (14.88,-9.32)] + south[2:]
    street = [(-4.6,-9.32), (14.88,-9.32)] + south[2:6]
    crown = [(-4.6,-9.32), (11.88,-9.32), (11.88,18),
             (-14.9,18), (-14.9,4.88), (-4.6,4.88)]
    for ring,z,h in [(south,6,18.5),(mid,18.5,24.9),(street,24.9,28.1),
                     (crown,28.1,41.5)]:
        m.prism(ring,z,h,CAST,cap="c3bcac")

    def elevation(a,b,weights,z,end,rows,guard=False):
        wall = m.wall(a,b)
        step = (end-z)/rows
        pitch = wall.length/sum(weights)
        s = 0
        for j,weight in enumerate(weights):
            span = weight*pitch
            narrow = weight < .7
            gap = .14 if narrow else (.94 if j in (1,len(weights)-2) else .56)
            width = span-gap
            center = s+span/2
            if j and m.detail:
                # Broad return piers on either side of the central run.
                thick = j in (1,2,len(weights)-2,len(weights)-1)
                w = .63 if thick else .36
                wall.box(s,z,w,.36 if thick else .19,end-z,CAST,.08)
                if thick:
                    wall.panel(s-w*.36,z,.11,end-z,"bebbb4",.275)
            for i in range(rows):
                sill = z+i*step
                pane = room_window(TINT[(j*3+i//2)%4], *wall.pt(center,sill+.38))
                wall.panel(center,sill+.12,width,step-.23,pane,.06)
                if m.detail:
                    # Alternating handed casements, grille under the opening
                    # half, pale insulated foot panel and transom.
                    hand = 1 if j%2 else -1
                    leaf = center if narrow else center+hand*.24*width
                    lw = width if narrow else .46*width
                    wall.panel(center,sill+.11,width,.33,"c3cdd0",.085)
                    wall.panel(leaf,sill+.46,lw,.48,FRAME,.098)
                    wall.panel(leaf,sill+step-.52,lw,.095,FRAME,.104)
                    for offset in (-1,1):
                        wall.panel(leaf+offset*(lw/2-.055),sill+.12,.105,step-.24,FRAME,.12)
                    wall.panel(center,sill+step-.19,width,.1,FRAME,.1)
                    wall.panel(center,sill+.4,width,.08,FRAME,.105)
            s += span
        for i in range(rows+1):
            line = z+step*i
            if m.detail:
                wall.box(wall.length/2,line-.11,wall.length,.44,.17,EDGE,.12)
            else:
                wall.panel(wall.length/2,line-.11,wall.length,.17,EDGE,.14)
        if guard:
            wall.box(wall.length/2,end,wall.length,.24,.28,EDGE)
            wall.panel(wall.length/2,end+.28,wall.length,.76,glass("93adb4"),.02)
            wall.box(wall.length/2,end+1.04,wall.length,.13,.09,FRAME)
            wall.box(wall.length/2,end,wall.length*.43,.32,1.17,CAST)
            for f in (.08,.92):
                wall.box(wall.length*f,end,.73,.53,1.27,CAST)

    def bays(n):
        return [.51]+[1]*n+[.51]

    for x,y,z,h,n in [(14.88,20.4,6,28.1,8),(11.88,18,28.1,41.5,4)]:
        elevation((x,-9.32),(x,y),bays(7 if z==6 else 6),z,h,n,True)
        elevation((x,y),(-14.9,y),bays(7 if z==6 else 6),z,h,n,True)
    elevation((-14.9,20.4),(-14.9,4.88),bays(4),6,28.1,8)
    elevation((-14.9,18),(-14.9,4.88),bays(3),28.1,41.5,4,True)
    for z,h,n in [(6,28.1,8),(28.1,41.5,4)]:
        elevation((-14.9,4.88),(-4.6,4.88),[1,1,1],z,h,n,h==41.5)
        elevation((-4.6,4.88),(-4.6,-9.32),bays(3),z,h,n,h==41.5)
    elevation((-4.6,-9.32),(11.88,-9.32),bays(4),24.9,41.5,5,True)
    elevation((11.88,-9.32),(14.88,-9.32),[1],18.5,28.1,3)
    elevation((14.88,-20.4),(14.88,-9.32),[1,1,1],6,18.5,4,True)
    elevation((11.88,-20.4),(11.88,-9.32),[1,1,1],18.5,24.9,2,True)
    elevation((-5.32,-9.32),(-5.32,-20.4),[1,1,1],6,24.9,6)
    elevation((-5.32,-20.4),(11.88,-20.4),bays(4),6,24.9,6,True)
    elevation((11.88,-20.4),(14.88,-20.4),[1],6,18.5,4)

    # Glazed shop corner with two entrances and a separate residential canopy.
    for a,b,count,door in [(LOT[0],LOT[1],11,9),(LOT[1],LOT[2],8,6),
                           (LOT[2],LOT[4],11,-1)]:
        w = m.wall(a,b)
        p = w.length/count
        w.box(w.length/2,5.56,w.length,.56,.35,EDGE,.15)
        for j in range(count):
            s = (j+.5)*p
            entry = j==door
            base = .06 if entry else .38
            w.panel(s,base,p-.54,5.48-base,FRAME,.09)
            w.panel(s,base,p-.8,4.27-base,window("69828a") if entry or (count==8 and j==1) else room_window("526c76",*w.pt(s,1)),.12)
            if m.detail:
                w.box(j*p,.03,.52,.58,5.5,CAST,.09)
                w.panel(s,base,.115,4.26-base,FRAME,.16)
                w.panel(s,3.43,p-.58,.14,FRAME,.16)
                for k in range(4):
                    w.panel(s,4.5+k*.21,p-.6,.08,VENT,.15)
            if entry:
                w.box(s,3.8,p+.5,1.42,.22,FRAME,.6)
                w.box(s,3.99,p+.5,1.44,.07,EDGE,.6)

    # L-shaped screened plant around the terrace, stepped elevator head.
    screen = [(-5.82,10.4),(.7,10.4),(.7,7.14),(4.12,7.14),(4.12,4.88),
              (5.96,4.88),(5.96,-.24),(11.88,-.24),(11.88,11.72),
              (5.9,11.72),(5.9,18),(-5.82,18)]
    core = [(-5.82,4.88),(4.12,4.88),(4.12,7.14),(.7,7.14),
            (.7,10.4),(-5.82,10.4)]
    m.prism(screen,41.5,44.5,CAST,cap=ROOF)
    m.prism(core,41.5,49.6,CAST,cap=ROOF)
    for a,b in [(core[0],core[1]),(core[-1],core[0])]:
        wall = m.wall(a,b)
        wall.box(wall.length/2,49.2,wall.length,.25,.34,EDGE)
        for j in range(3):
            wall.panel(1+j*1.15,46.5,.95,1.65,VENT)
    for a,b in [(screen[7],screen[8]),(screen[10],screen[11])]:
        w = m.wall(a,b)
        for j in range(6):
            w.panel((j+.5)*w.length/6,41.63,w.length/6-.14,2.21,FRAME)
    for x,y,z in [(-3,7.6,49.6),(2,14,44.5),(8.8,3,44.5),(8.8,7,44.5),
                  (8,-17,24.9),(4,-17,24.9),(-1,-17,24.9)]:
        m.box(x,y,z,3,2.3,1.1,metal("b4b4aa"))
        for dx in (-.69,.69):
            m.column(x+dx,y,z+1.1,.54,.2,VENT,8)
    for j in range(4):
        x,y = -12.5+3.6*(j%2),8.3+5*(j//2)
        m.box(x,y,41.5,2.9,3.1,.43,EDGE,top="847e78")
        if m.detail:
            m.box(x,y,41.94,2.4,2.6,.15,"ada69d")
    # South roof garden, with a small lawn and perimeter planting.
    m.box(2,-5,41.51,5,5.6,.1,"71805a")
    for x,y in [(-3,-6),(-3,-2),(1,-8),(5,-8),(9,-8),(10,-3),(-12,6)]:
        m.box(x,y,41.5,1.7,.94,.57,"887263")
        m.box(x,y,42.07,1.62,.88,.62,"536945")
        if m.detail:
            m.column(x,y,42.6,.52,.73,"708558",7)
    for x in (6,8,10):
        m.box(x,-5,41.5,.86,2,.37,"b49a79",top=EDGE)
